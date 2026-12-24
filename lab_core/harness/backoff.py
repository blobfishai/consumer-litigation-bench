"""Shared per-account backoff and pause coordination for parallel eval workers.

Ported from riverai-org/river-pilot `crates/harness/src/backoff.rs` (Apache-2.0).
Keeps parallel SPEC-5 evaluation threads using the same provider account from
causing a 429/503 retry storm while enforcing wave coalescing, Retry-After
honoring, probe pacing, service-paused fail-fast cooldowns, and generation-fenced
recovery.
"""
from __future__ import annotations

from dataclasses import dataclass
import random
import threading
import time
from enum import Enum
from typing import Callable

MAX_BACKOFF_SEC = 60.0
DEFAULT_PAUSE_COOLDOWN_SEC = 30.0
DEFAULT_PROBE_PACE_SEC = 0.250


class BusyScope(str, Enum):
    ACCOUNT = "account"
    SERVICE = "service"


@dataclass(frozen=True)
class GateProceed:
    generation: int


@dataclass(frozen=True)
class GateWait:
    delay: float
    since: float
    scope: BusyScope
    reason: str


@dataclass(frozen=True)
class GatePaused:
    message: str
    refusal_generation: int


Gate = GateProceed | GateWait | GatePaused


@dataclass(frozen=True)
class RecordWait:
    delay: float
    since: float


@dataclass(frozen=True)
class RecordPaused:
    message: str
    refusal_generation: int


RateLimitRecord = RecordWait | RecordPaused


def backoff_step(base_delay: float, streak: int) -> float:
    """Exponential backoff step capped at MAX_BACKOFF_SEC."""
    shift = max(0, min(int(streak) - 1, 20))
    return min(MAX_BACKOFF_SEC, max(0.001, float(base_delay)) * (2 ** shift))


def _default_jitter() -> float:
    return 0.5 + random.random() * 0.5


def _default_spread() -> float:
    return random.random()


@dataclass
class _State:
    generation: int = 0
    refusal_generation: int = 0
    recovered_generation: int = 0
    busy_until: float | None = None
    pace_until: float | None = None
    busy_since: float | None = None
    last_busy_at: float | None = None
    busy_streak: int = 0
    busy_scope: BusyScope = BusyScope.ACCOUNT
    busy_reason: str = ""
    paused_until: float | None = None
    paused_message: str | None = None
    paused_generation: int = 0

    def decay_stale_busy(self, now: float) -> None:
        if (self.busy_until is not None and self.busy_until > now) or (
            self.pace_until is not None and self.pace_until > now
        ):
            return
        refs = [t for t in (self.busy_until, self.pace_until, self.last_busy_at) if t is not None]
        if refs and (now - max(refs)) >= MAX_BACKOFF_SEC:
            self.busy_until = None
            self.pace_until = None
            self.busy_since = None
            self.last_busy_at = None
            self.busy_streak = 0
            self.busy_reason = ""


class SharedBackoff:
    """Coordinates rate-limit backoff and pause suppression across concurrent workers."""

    def __init__(
        self,
        *,
        pause_cooldown: float = DEFAULT_PAUSE_COOLDOWN_SEC,
        probe_pace: float = DEFAULT_PROBE_PACE_SEC,
        clock: Callable[[], float] = time.monotonic,
        wall_clock: Callable[[], float] = time.time,
        jitter_fn: Callable[[], float] = _default_jitter,
        spread_fn: Callable[[], float] = _default_spread,
    ) -> None:
        self._lock = threading.Lock()
        self._paused_cond = threading.Condition(self._lock)
        self._state = _State()
        self._pause_cooldown = max(0.0, float(pause_cooldown))
        self._probe_pace = max(0.0, float(probe_pace))
        self._clock = clock
        self._wall_clock = wall_clock
        self._jitter = jitter_fn
        self._spread = spread_fn

    def before_attempt(self) -> Gate:
        now = self._clock()
        with self._lock:
            st = self._state
            if st.paused_until is not None:
                if st.paused_until > now:
                    return GatePaused(
                        message=st.paused_message or "",
                        refusal_generation=st.paused_generation,
                    )
                st.paused_until = None
                st.paused_message = None
                st.paused_generation = 0

            st.decay_stale_busy(now)

            if st.busy_until is not None:
                if st.busy_until > now:
                    remaining = st.busy_until - now
                    stagger_span = min(2.0, max(self._probe_pace, remaining / 4.0))
                    stagger = stagger_span * self._spread()
                    since = st.busy_since if st.busy_since is not None else self._wall_clock()
                    return GateWait(
                        delay=remaining + stagger,
                        since=since,
                        scope=st.busy_scope,
                        reason=st.busy_reason,
                    )
                st.busy_until = None

            if st.pace_until is not None:
                if st.pace_until > now:
                    remaining = st.pace_until - now
                    stagger = self._probe_pace * self._spread()
                    since = st.busy_since if st.busy_since is not None else self._wall_clock()
                    return GateWait(
                        delay=remaining + stagger,
                        since=since,
                        scope=st.busy_scope,
                        reason=st.busy_reason,
                    )
                st.pace_until = None

            if st.busy_since is not None and self._probe_pace > 0.0:
                st.pace_until = now + self._probe_pace
            return GateProceed(generation=st.generation)

    def record_rate_limit(
        self,
        attempt_generation: int,
        *,
        after: float | None = None,
        base_delay: float = 0.5,
        scope: BusyScope = BusyScope.ACCOUNT,
        reason: str = "HTTP 429",
    ) -> RateLimitRecord:
        now = self._clock()
        with self._lock:
            st = self._state
            if st.paused_until is not None:
                if st.paused_until > now:
                    return RecordPaused(
                        message=st.paused_message or "",
                        refusal_generation=st.paused_generation,
                    )
                st.paused_until = None
                st.paused_message = None
                st.paused_generation = 0

            st.decay_stale_busy(now)

            same_wave = (
                st.generation != attempt_generation
                and st.busy_until is not None
                and st.busy_until > now
            )
            if not same_wave:
                st.generation += 1
                st.busy_streak += 1

            if st.busy_since is None:
                st.busy_since = self._wall_clock()
            since = st.busy_since
            st.last_busy_at = now

            streak = max(1, st.busy_streak)
            exp_step = backoff_step(base_delay, streak)
            exp_floor = exp_step * 0.5
            if after is not None:
                after_val = max(0.0, float(after))
                floor = max(exp_floor, after_val, self._probe_pace)
            else:
                after_val = None
                floor = exp_floor

            target = now + floor
            st.busy_until = target if st.busy_until is None else max(st.busy_until, target)
            st.pace_until = None
            st.busy_scope = scope
            st.busy_reason = reason

            shared_remaining = max(0.0, st.busy_until - now)
            exp_wait = max(shared_remaining, exp_step * self._jitter())
            if after_val is not None:
                base = max(shared_remaining, after_val)
                spread_cap = max(min(self._probe_pace, 1.0), base / 4.0)
                jitter_span = 1.0 if base <= 0.0 else max(spread_cap, min(1.0, base))
                wait = max(exp_wait, base + jitter_span * self._spread())
            else:
                wait = exp_wait
            return RecordWait(delay=wait, since=since)

    def record_paused(self, message: str) -> int:
        now = self._clock()
        with self._paused_cond:
            st = self._state
            st.generation += 1
            st.refusal_generation += 1
            st.busy_until = None
            st.pace_until = None
            st.busy_since = None
            st.last_busy_at = None
            st.busy_streak = 0
            st.busy_reason = ""
            st.paused_until = now + self._pause_cooldown
            st.paused_message = message
            st.paused_generation = st.refusal_generation
            gen = st.refusal_generation
            self._paused_cond.notify_all()
            return gen

    def record_refusal(self) -> int:
        with self._lock:
            st = self._state
            st.generation += 1
            st.refusal_generation += 1
            return st.refusal_generation

    def record_success(self, attempt_generation: int) -> None:
        with self._lock:
            st = self._state
            if st.generation != attempt_generation:
                return
            st.recovered_generation = st.refusal_generation
            st.busy_until = None
            st.pace_until = None
            st.busy_since = None
            st.last_busy_at = None
            st.busy_streak = 0
            st.busy_reason = ""
            st.paused_until = None
            st.paused_message = None
            st.paused_generation = 0

    def has_unrecovered_refusal(self) -> bool:
        with self._lock:
            return self._state.refusal_generation > self._state.recovered_generation

    def is_refusal_current(self, refusal_generation: int) -> bool:
        with self._lock:
            st = self._state
            return (
                refusal_generation > 0
                and st.refusal_generation == refusal_generation
                and st.refusal_generation > st.recovered_generation
            )

    def is_busy(self) -> bool:
        now = self._clock()
        with self._lock:
            st = self._state
            return (st.busy_until is not None and st.busy_until > now) or (
                st.pace_until is not None and st.pace_until > now
            )

    def is_paused(self) -> bool:
        now = self._clock()
        with self._lock:
            return self._state.paused_until is not None and self._state.paused_until > now

    def sleep_or_paused(self, wait_sec: float) -> None:
        """Sleep for `wait_sec`, waking immediately if `record_paused` fires."""
        deadline = self._clock() + max(0.0, float(wait_sec))
        with self._paused_cond:
            while True:
                now = self._clock()
                if self._state.paused_until is not None and self._state.paused_until > now:
                    return
                remaining = deadline - now
                if remaining <= 0.0:
                    return
                self._paused_cond.wait(timeout=remaining)


class BackoffRegistry:
    """Shares one SharedBackoff instance per provider/account key across eval threads."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._gates: dict[str, SharedBackoff] = {}

    def get(self, key: str) -> SharedBackoff:
        with self._lock:
            gate = self._gates.get(key)
            if gate is None:
                gate = SharedBackoff()
                self._gates[key] = gate
            return gate


SHARED_BACKOFFS = BackoffRegistry()
