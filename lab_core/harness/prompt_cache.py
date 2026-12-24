"""Prompt-cache prefix-invariance verification & live cache-miss diagnostics.

Ported from riverai-org/river-pilot (Apache-2.0):
  - `crates/core/src/prompt_cache_tests.rs` (multi-provider wire prefix invariance)
  - `crates/harness/src/coordinator.rs`     (`Prefix` cache-miss tracker & `Breakdown` token accounting)
"""
from __future__ import annotations

import copy
from dataclasses import dataclass
import hashlib
import json
from typing import Any


def canonical_bytes(obj: Any) -> bytes:
    """Deterministic UTF-8 JSON bytes so key order drift never causes false misses."""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _strip_transient_anthropic_breakpoints(item: Any) -> Any:
    """
    Anthropic sliding `cache_control` marks move onto the newest two settled user
    messages; stripping those marks reveals whether the underlying cached content
    prefix stayed byte-identical.
    """
    if isinstance(item, dict):
        return {
            k: _strip_transient_anthropic_breakpoints(v)
            for k, v in item.items()
            if k != "cache_control"
        }
    if isinstance(item, list):
        return [_strip_transient_anthropic_breakpoints(v) for v in item]
    return item


def extract_turn_sequence(provider: str, payload: dict[str, Any]) -> tuple[bytes, list[bytes]]:
    """
    Split a provider request payload into:
      1. `static_header`: model + tool declarations + system/config fields that must
         remain byte-identical across every turn of a conversation.
      2. `items`: ordered serialized message/content items where turn N must start
         with the exact byte sequence of turn N-1's items.
    """
    if provider == "google":
        header = {
            "tools": payload.get("tools"),
            "toolConfig": payload.get("toolConfig"),
            "systemInstruction": payload.get("systemInstruction"),
        }
        items = [canonical_bytes(item) for item in payload.get("contents", [])]
        return canonical_bytes(header), items

    if provider == "anthropic":
        header = {
            "model": payload.get("model"),
            "system": _strip_transient_anthropic_breakpoints(payload.get("system")),
            "tools": payload.get("tools"),
            "tool_choice": payload.get("tool_choice"),
        }
        items = [
            canonical_bytes(_strip_transient_anthropic_breakpoints(item))
            for item in payload.get("messages", [])
        ]
        return canonical_bytes(header), items

    header = {
        "model": payload.get("model"),
        "tools": payload.get("tools"),
        "tool_choice": payload.get("tool_choice"),
        "parallel_tool_calls": payload.get("parallel_tool_calls"),
        "prompt_cache_key": payload.get("prompt_cache_key"),
    }
    raw_items = payload.get("messages") if "messages" in payload else payload.get("input", [])
    items = [canonical_bytes(item) for item in raw_items]
    return canonical_bytes(header), items


def count_anthropic_breakpoints(payload: dict[str, Any], *, required_ttl: str = "1h") -> int:
    """Count `cache_control` breakpoints carrying `required_ttl` in an Anthropic payload."""
    found = 0
    for msg in payload.get("messages", []):
        content = msg.get("content") if isinstance(msg, dict) else None
        if isinstance(content, list):
            for block in content:
                cc = block.get("cache_control") if isinstance(block, dict) else None
                if isinstance(cc, dict) and cc.get("type") == "ephemeral" and cc.get("ttl") == required_ttl:
                    found += 1
    return found


def _hash_sequence(header: bytes, items: list[bytes]) -> str:
    h = hashlib.sha256()
    h.update(header)
    h.update(b"\x00")
    for item in items:
        h.update(item)
        h.update(b"\x00")
    return h.hexdigest()[:24]


@dataclass(frozen=True)
class PrefixDiagnostics:
    first: bool
    system_changed: bool
    tools_changed: bool
    previous_items: int
    diverged_at: int | None
    request_hash: str
    prefix_hash: str | None
    cache_hit_expected: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "first": self.first,
            "system_changed": self.system_changed,
            "tools_changed": self.tools_changed,
            "previous_items": self.previous_items,
            "diverged_at": self.diverged_at,
            "request_hash": self.request_hash,
            "prefix_hash": self.prefix_hash,
            "cache_hit_expected": self.cache_hit_expected,
        }


@dataclass(frozen=True)
class TokenBreakdown:
    system: int
    tools: int
    conversation: int

    @property
    def total(self) -> int:
        return self.system + self.tools + self.conversation

    def to_dict(self) -> dict[str, int]:
        return {
            "system": self.system,
            "tools": self.tools,
            "conversation": self.conversation,
            "total": self.total,
        }


def estimate_breakdown(provider: str, payload: dict[str, Any]) -> TokenBreakdown:
    sys_obj = (
        payload.get("systemInstruction")
        if provider == "google"
        else payload.get("system")
    )
    sys_bytes = len(canonical_bytes(sys_obj)) if sys_obj else 0
    tools_bytes = len(canonical_bytes(payload.get("tools"))) if payload.get("tools") else 0
    _, items = extract_turn_sequence(provider, payload)
    conv_bytes = sum(len(x) for x in items)
    return TokenBreakdown(
        system=(sys_bytes + 3) // 4,
        tools=(tools_bytes + 3) // 4,
        conversation=(conv_bytes + 3) // 4,
    )


class PrefixTracker:
    """Tracks turn-by-turn wire prefix hashes and pinpoints exact cache-miss causes."""

    def __init__(self, provider: str) -> None:
        self.provider = provider
        self._prev_header: bytes | None = None
        self._prev_tools: bytes | None = None
        self._prev_items: list[bytes] = []
        self._prev_req_hash: str = ""
        self.history: list[PrefixDiagnostics] = []

    def observe(self, payload: dict[str, Any]) -> PrefixDiagnostics:
        header, items = extract_turn_sequence(self.provider, copy.deepcopy(payload))
        tools_bytes = canonical_bytes(payload.get("tools"))
        req_hash = _hash_sequence(header, items)

        if self._prev_header is None:
            diag = PrefixDiagnostics(
                first=True,
                system_changed=False,
                tools_changed=False,
                previous_items=0,
                diverged_at=None,
                request_hash=req_hash,
                prefix_hash=None,
                cache_hit_expected=False,
            )
        else:
            tools_changed = tools_bytes != self._prev_tools
            header_changed = header != self._prev_header
            system_changed = header_changed and not tools_changed
            diverged_at: int | None = None
            shared_len = min(len(self._prev_items), len(items))
            for idx in range(shared_len):
                if items[idx] != self._prev_items[idx]:
                    diverged_at = idx
                    break
            if diverged_at is None and len(items) < len(self._prev_items):
                diverged_at = len(items)
            prefix_hash = (
                _hash_sequence(header, items[: len(self._prev_items)])
                if len(items) >= len(self._prev_items)
                else None
            )
            hit = (
                not header_changed
                and diverged_at is None
                and prefix_hash == self._prev_req_hash
            )
            diag = PrefixDiagnostics(
                first=False,
                system_changed=system_changed,
                tools_changed=tools_changed,
                previous_items=len(self._prev_items),
                diverged_at=diverged_at,
                request_hash=req_hash,
                prefix_hash=prefix_hash,
                cache_hit_expected=hit,
            )

        self._prev_header = header
        self._prev_tools = tools_bytes
        self._prev_items = items
        self._prev_req_hash = req_hash
        self.history.append(diag)
        return diag

    def summary(self) -> dict[str, Any]:
        subsequent = [d for d in self.history if not d.first]
        hits = sum(1 for d in subsequent if d.cache_hit_expected)
        return {
            "provider": self.provider,
            "turns": len(self.history),
            "subsequent_turns": len(subsequent),
            "expected_cache_hits": hits,
            "expected_hit_rate": round(hits / len(subsequent), 3) if subsequent else 1.0,
            "misses": [d.to_dict() for d in subsequent if not d.cache_hit_expected],
        }


def assert_prefix_invariant(provider: str, payloads: list[dict[str, Any]]) -> dict[str, Any]:
    """
    Assert that every request `payloads[i]` repeats `payloads[i-1]`'s static header
    and every prior conversation item byte-for-byte, appending only new turns at the tail.
    """
    if len(payloads) < 2:
        return {"turns": len(payloads), "invariant": True}

    tracker = PrefixTracker(provider)
    for turn_idx, payload in enumerate(payloads):
        diag = tracker.observe(payload)
        if diag.first:
            continue
        if diag.system_changed or diag.tools_changed:
            raise AssertionError(
                f"[{provider}] Turn {turn_idx} mutated static prompt/tool header — breaks prompt cache"
            )
        if diag.diverged_at is not None:
            raise AssertionError(
                f"[{provider}] Turn {turn_idx} mutated cached prefix at item {diag.diverged_at}"
            )
    return {
        "turns": len(payloads),
        "final_items": len(tracker._prev_items),
        "invariant": True,
        **tracker.summary(),
    }
