"""Declarative provider dialects, GPT-6.2+ cache rules, image fitting & capped HTTP reads.

Ported from riverai-org/river-pilot (Apache-2.0):
  - `crates/harness/src/dialect.rs`   (capability flags & effort fallback ladder)
  - `crates/harness/src/responses.rs` (GPT-6.2+ leading developer prompt & terminal quota refusals)
  - `crates/harness/src/images.rs`    (30,000-patch image ceiling guard)
  - `crates/core/src/http_body.rs`    (hard byte-capped HTTP response reader)
"""
from __future__ import annotations

import base64
from dataclasses import dataclass
import io
import math
import re
import struct
from typing import Any

MAX_HTTP_RESPONSE_BYTES = 32 * 1024 * 1024
IMAGE_PATCH_SIZE = 32
IMAGE_MAX_PATCHES = 30_000
DUMMY_THOUGHT_SIGNATURE = "skip_thought_signature_validator"
OPTIONAL_CHAT_PARAMS: tuple[str, ...] = (
    "stream_options",
    "reasoning",
    "reasoning_effort",
    "parallel_tool_calls",
    "prompt_cache_key",
)


@dataclass(frozen=True)
class Dialect:
    """Declarative request-serialization & refusal flags per provider family."""

    reasoning_scope: str = ""
    reasoning_text: bool = False
    message_phases: bool = False
    cache_key: str | None = None
    chat_cache_key: bool = False
    cache_breakpoints: bool = False
    quota_header: str | None = None
    usage_refusals: tuple[str, ...] = ()
    progress_keepalives: bool = False
    preserve_tool_choice_on_compaction: bool = False
    inline_developer_as_user: bool = False
    efforts: tuple[str, ...] = ()

    def effort(self, requested: str | None) -> str | None:
        if not requested or not self.efforts:
            return None
        if requested in self.efforts:
            return requested
        if "high" in self.efforts:
            return "high"
        return self.efforts[-1]


PRESET_DIALECTS: dict[str, Dialect] = {
    "openai": Dialect(
        reasoning_scope="openai",
        cache_breakpoints=True,
        chat_cache_key=True,
        usage_refusals=("insufficient_quota", "billing_hard_limit_reached", "exceeded your current quota"),
        efforts=("low", "medium", "high", "xhigh", "max"),
    ),
    "anthropic": Dialect(
        reasoning_scope="anthropic",
        cache_breakpoints=True,
        usage_refusals=("credit balance is too low", "usage limit reached"),
        efforts=("low", "medium", "high", "max"),
    ),
    "google": Dialect(
        reasoning_scope="gemini",
        usage_refusals=("billing account", "free tier quota exhausted"),
        efforts=("low", "medium", "high", "xhigh"),
    ),
    "xai": Dialect(
        reasoning_scope="xai",
        usage_refusals=("monthly spending limit", "insufficient credits"),
        efforts=("low", "medium", "high", "xhigh"),
    ),
}


def dialect_for(provider: str) -> Dialect:
    return PRESET_DIALECTS.get(provider, Dialect())


def caches_instructions(model: str) -> bool:
    """
    River Pilot `responses.rs`: from GPT-6.2 onward, OpenAI's Responses API appends
    top-level `instructions` after `input` and bills them uncached on every turn, so
    the system prompt must lead `input` as a `developer` message instead.
    """
    m = re.match(r"^gpt-(\d+)(?:\.(\d+))?", model.strip().lower())
    if not m:
        return True
    major = int(m.group(1))
    minor = int(m.group(2) or 0)
    if major > 6:
        return False
    if major == 6 and minor >= 2:
        return False
    return True


def is_terminal_quota_refusal(
    headers: Any,
    body_text: str,
    dialect: Dialect,
) -> str | None:
    """Return refusal reason if headers/body indicate a non-retryable spent-quota error."""
    if dialect.quota_header and headers is not None:
        val = headers.get(dialect.quota_header)
        if val is not None:
            return f"quota header {dialect.quota_header}: {val}"
    low = body_text.lower()
    for phrase in dialect.usage_refusals:
        if phrase.lower() in low:
            return f"usage refusal matched ({phrase})"
    return None


def detect_refused_optional_param(body_text: str) -> str | None:
    """Detect whether an HTTP 400 body explicitly rejected one of `OPTIONAL_CHAT_PARAMS`."""
    low = body_text.lower()
    for param in OPTIONAL_CHAT_PARAMS:
        if param in low and any(tok in low for tok in ("unknown", "unsupported", "unrecognized", "extra_forbidden", "not allowed")):
            return param
    return None


class HttpBodyCappedError(ValueError):
    """Raised when an HTTP provider response exceeds the hard byte cap."""


def read_capped_response(response: Any, max_bytes: int = MAX_HTTP_RESPONSE_BYTES) -> bytes:
    cap = max(1, int(max_bytes))
    data = response.read(cap + 1)
    if len(data) > cap:
        raise HttpBodyCappedError(f"Provider response exceeded {cap} byte cap")
    return bytes(data)


def _image_dimensions(raw: bytes) -> tuple[int, int] | None:
    """Fast header-only dimension probe for PNG, GIF, and JPEG (stdlib fallback)."""
    if len(raw) >= 24 and raw[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", raw[16:24])
        return (w, h)
    if len(raw) >= 10 and raw[:6] in (b"GIF87a", b"GIF89a"):
        w, h = struct.unpack("<HH", raw[6:10])
        return (w, h)
    if len(raw) >= 4 and raw[:2] == b"\xff\xd8":
        i = 2
        n = len(raw)
        while i + 9 < n:
            if raw[i] != 0xFF:
                i += 1
                continue
            marker = raw[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", raw[i + 5 : i + 9])
                return (w, h)
            if i + 4 > n:
                break
            seg_len = struct.unpack(">H", raw[i + 2 : i + 4])[0]
            if seg_len < 2:
                break
            i += 2 + seg_len
    return None


def image_exceeds_patch_limit(raw: bytes) -> bool:
    dims = _image_dimensions(raw)
    if dims is None:
        return False
    w, h = dims
    patches = math.ceil(w / IMAGE_PATCH_SIZE) * math.ceil(h / IMAGE_PATCH_SIZE)
    return patches > IMAGE_MAX_PATCHES


def fit_base64_image(data_b64: str) -> tuple[str | None, str | None]:
    """
    Returns `(new_mime, new_b64)` if resized, `(None, None)` if already within
    `IMAGE_MAX_PATCHES`, or raises ValueError if oversized and cannot be resized.
    """
    try:
        raw = base64.b64decode(data_b64, validate=False)
    except Exception:
        return None, None
    if not image_exceeds_patch_limit(raw):
        return None, None
    try:
        from PIL import Image  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ValueError("image exceeds 30,000 patch limit and Pillow is unavailable") from exc

    try:
        with Image.open(io.BytesIO(raw)) as img:
            w, h = img.size
            scale = math.sqrt((IMAGE_MAX_PATCHES * IMAGE_PATCH_SIZE * IMAGE_PATCH_SIZE * 0.9) / max(1, w * h))
            new_w = max(1, int(w * scale))
            new_h = max(1, int(h * scale))
            resized = img.convert("RGB").resize((new_w, new_h))
            out = io.BytesIO()
            resized.save(out, format="JPEG", quality=85)
            return "image/jpeg", base64.b64encode(out.getvalue()).decode("ascii")
    except Exception as exc:
        raise ValueError(f"cannot resize oversized image: {type(exc).__name__}") from exc


def fit_payload_images(payload: dict[str, Any]) -> dict[str, Any]:
    """
    Ensure inline base64 images in Chat Completions / Responses payloads stay within
    OpenAI's 30,000-patch ceiling so one oversized exhibit scan never bricks a run.
    """
    list_key = "input" if isinstance(payload.get("input"), list) else "messages"
    items = payload.get(list_key)
    if not isinstance(items, list):
        return payload
    for msg in items:
        if not isinstance(msg, dict) or not isinstance(msg.get("content"), list):
            continue
        new_parts = []
        for part in msg["content"]:
            if not isinstance(part, dict):
                new_parts.append(part)
                continue
            ptype = part.get("type")
            url_str = None
            if ptype == "input_image" and isinstance(part.get("image_url"), str):
                url_str = part["image_url"]
            elif ptype == "image_url" and isinstance(part.get("image_url"), dict):
                raw_u = part["image_url"].get("url")
                if isinstance(raw_u, str):
                    url_str = raw_u
            if url_str and ";base64," in url_str:
                _, b64 = url_str.split(";base64,", 1)
                try:
                    mime, new_b64 = fit_base64_image(b64)
                    if mime and new_b64:
                        new_url = f"data:{mime};base64,{new_b64}"
                        if ptype == "input_image":
                            part = {**part, "image_url": new_url}
                        else:
                            part = {**part, "image_url": {**part["image_url"], "url": new_url}}
                except ValueError as exc:
                    text_type = "input_text" if ptype == "input_image" else "text"
                    part = {"type": text_type, "text": f"[Image omitted: {exc}]"}
            new_parts.append(part)
        msg["content"] = new_parts
    return payload
