"""Periodic-tail output repetition and degenerate tool-loop breaker.

Ported from riverai-org/river-pilot `crates/harness/src/repetition.rs` (Apache-2.0),
extended with an identical consecutive tool-call streak detector for SPEC-5 eval runs.
"""
from __future__ import annotations

import json
from typing import Any

COPIES = 6
MIN_RUN = 1536
MAX_PERIOD = 2048
STRIDE = 512
WINDOW = COPIES * MAX_PERIOD
CAPACITY = 16 * 1024
_ASCII_WHITESPACE = frozenset(b" \t\n\r\x0b\x0c")


def _has_prose_byte(segment: bytes) -> bool:
    for b in segment:
        if b >= 128 or (48 <= b <= 57) or (65 <= b <= 90) or (97 <= b <= 122):
            return True
    return False


class RepetitionDetector:
    """
    Detects periodic tails in model output independent of chunk boundaries and
    ASCII whitespace variations, keeping at most 16 KiB per call.
    """

    def __init__(self) -> None:
        self.tail = bytearray()
        self.detected = False

    def reset(self) -> None:
        self.tail.clear()
        self.detected = False

    def clear_tail(self) -> None:
        self.tail.clear()

    def push(self, text: str) -> bool:
        if not text:
            return False
        for raw_byte in text.encode("utf-8"):
            byte = 32 if raw_byte in _ASCII_WHITESPACE else raw_byte
            if byte == 32 and self.tail and self.tail[-1] == 32:
                continue
            if len(self.tail) == CAPACITY:
                del self.tail[: CAPACITY - WINDOW]
            self.tail.append(byte)
            n = len(self.tail)
            if n >= MIN_RUN and (n % STRIDE) == 0 and self._repeating():
                self.detected = True
                return True
        return False

    def _repeating(self) -> bool:
        n = len(self.tail)
        limit = min(MAX_PERIOD, n // COPIES)
        if limit < 1 or n < 8 + limit:
            return False
        end = bytes(self.tail[n - 8 :])
        buf = self.tail
        for period in range(1, limit + 1):
            start = n - 8 - period
            if buf[start : start + 8] != end:
                continue
            run_len = max(MIN_RUN, period * COPIES)
            if run_len > n:
                continue
            run = buf[n - run_len :]
            if run[period:] == run[:-period]:
                if _has_prose_byte(bytes(run[:period])):
                    return True
        return False


class ToolLoopDetector:
    """Breaks degenerate runs emitting the exact same tool call & arguments repeatedly."""

    def __init__(self, max_identical_streak: int = 6) -> None:
        self.max_identical_streak = max(2, int(max_identical_streak))
        self._last_sig: str | None = None
        self._streak = 0
        self.detected = False

    def observe(self, tool: str, args: dict[str, Any]) -> bool:
        sig = f"{tool}:{json.dumps(args, sort_keys=True, ensure_ascii=False, default=str)}"
        if sig == self._last_sig:
            self._streak += 1
        else:
            self._last_sig = sig
            self._streak = 1
        if self._streak >= self.max_identical_streak:
            self.detected = True
            return True
        return False
