"""Video container magic-byte sniffer (MP4, QuickTime MOV, WebM) and metadata inspector.

Ported from riverai-org/river-pilot `crates/harness/src/video.rs` (Apache-2.0).
Safely validates Wing 3 training-video exhibits by container magic bytes while
explicitly excluding HEIC/HEIF/AVIF still-image containers that share ISO-BMFF `ftyp`.
"""
from __future__ import annotations

import base64
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

MAX_VIDEO_BYTES = 20 * 1024 * 1024

MP4_BRANDS: frozenset[bytes] = frozenset(
    {
        b"isom", b"iso2", b"iso4", b"iso5", b"iso6", b"mp41", b"mp42",
        b"M4V ", b"M4VH", b"M4VP", b"avc1", b"hvc1", b"hev1", b"dash",
        b"MSNV", b"3gp4", b"3gp5", b"f4v ", b"mp71", b"NDSC", b"NDSH",
        b"NDSM", b"NDSP", b"NDSS", b"NDXC", b"NDXH", b"NDXM", b"NDXP",
        b"NDXS",
    }
)

STILL_IMAGE_BRANDS: frozenset[bytes] = frozenset(
    {b"heic", b"heix", b"hevc", b"hevx", b"mif1", b"msf1", b"avif", b"avis"}
)


def video_type(data: bytes) -> str | None:
    """
    Sniff `video/mp4`, `video/quicktime`, or `video/webm` from leading magic bytes.
    Returns None for non-video containers including HEIC/HEIF/AVIF stills.
    """
    if len(data) >= 12 and data[4:8] == b"ftyp":
        brand = data[8:12]
        if brand == b"qt  ":
            return "video/quicktime"
        if brand in MP4_BRANDS:
            return "video/mp4"
        if brand in STILL_IMAGE_BRANDS:
            return None
        box_len = min(int.from_bytes(data[0:4], "big"), len(data), 64)
        if box_len >= 20:
            for offset in range(16, box_len - 3, 4):
                compat = data[offset : offset + 4]
                if compat == b"qt  ":
                    return "video/quicktime"
                if compat in MP4_BRANDS:
                    return "video/mp4"
        return None

    if len(data) >= 16 and data[0:4] == b"\x1a\x45\xdf\xa3":
        head = data[: min(len(data), 96)]
        for idx in range(4, max(4, len(head) - 6)):
            if head[idx] == 0x42 and head[idx + 1] == 0x82:
                length = head[idx + 2] & 0x7F
                start = idx + 3
                if length >= 4 and start + length <= len(head) and head[start : start + 4] == b"webm":
                    return "video/webm"

    return None


def is_supported_video_file(path: Path | str) -> bool:
    p = Path(path)
    try:
        with p.open("rb") as fh:
            head = fh.read(96)
    except OSError:
        return False
    return video_type(head) is not None


def try_load_gemini_video_part(path: Path | str) -> dict[str, Any] | None:
    """Return a native Gemini inline video part if `path` is a supported video <= 20 MiB."""
    p = Path(path)
    try:
        st = p.stat()
    except OSError:
        return None
    if not p.is_file() or st.st_size <= 0 or st.st_size > MAX_VIDEO_BYTES:
        return None
    try:
        raw = p.read_bytes()
    except OSError:
        return None
    if not raw or len(raw) > MAX_VIDEO_BYTES:
        return None
    mime = video_type(raw)
    if not mime:
        return None
    return {
        "type": "video",
        "mime_type": mime,
        "data": base64.b64encode(raw).decode("ascii"),
    }


def inspect(data: bytes) -> dict[str, str]:
    """Inspect video magic bytes, SHA-256, and optional ffprobe stream metadata."""
    mime = video_type(data)
    if not mime:
        raise ValueError("unsupported_or_invalid_video_magic_bytes")
    meta = {
        "bytes": str(len(data)),
        "sha256": hashlib.sha256(data).hexdigest(),
        "mime_type": mime,
    }
    try:
        raw = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-print_format",
                "json",
                "-show_streams",
                "-show_format",
                "-i",
                "pipe:0",
            ],
            input=data,
            stderr=subprocess.DEVNULL,
            timeout=15,
        )
        if raw.strip():
            meta["video"] = json.dumps(json.loads(raw), ensure_ascii=False)
    except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired, ValueError):
        pass
    return meta
