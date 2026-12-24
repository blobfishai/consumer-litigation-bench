"""Deterministic long-context history compaction guard for multi-turn legal evals.

Ported from riverai-org/river-pilot `crates/harness/src/compaction.rs` (Apache-2.0).
Keeps long 64-turn legal review histories within context budgets without breaking
tool_call / tool_result pairing or invalidating recent tool outputs the model has
not yet synthesized.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass
import json
from typing import Any

CLEAR_ABOVE_CHARS = 500
PROTECTED_RECENT_OUTPUTS = 2
MAX_HEAD_TOKENS = 100_000
CLEARED_TEMPLATE = (
    "[tool output cleared during compaction: {chars} chars. "
    "Re-run the call if the content is needed.]"
)


@dataclass(frozen=True)
class CompactionBudget:
    window: int
    threshold: float = 0.80
    reserved_output_tokens: int = 8_192
    keep_tokens: int = 24_000
    keep_messages: int = 4
    max_trigger_tokens: int | None = None

    def window_trigger(self) -> int:
        return max(0, int(self.window * self.threshold) - self.reserved_output_tokens)

    def trigger(self) -> int:
        wt = self.window_trigger()
        if self.max_trigger_tokens and self.max_trigger_tokens > 0:
            return min(wt, max(self.max_trigger_tokens, self.keep_tokens + 1))
        return wt

    def effective_span(self) -> int:
        wt = self.window_trigger()
        tr = self.trigger()
        if tr < wt:
            return tr + self.reserved_output_tokens
        return self.window

    def target(self) -> int:
        return self.trigger() // 2


def estimate_event_tokens(event: dict[str, Any]) -> int:
    """Estimate serialized tokens at 4 bytes/token plus 4,096 per inline image."""
    raw = json.dumps(event, ensure_ascii=False, default=str)
    base = (len(raw.encode("utf-8")) + 3) // 4
    images = raw.count('"input_image"') + raw.count('"image_url"')
    return base + images * 4_096


def estimate_history_tokens(prompt: str, history: list[dict[str, Any]]) -> int:
    prompt_toks = (len(prompt.encode("utf-8")) + 3) // 4
    return prompt_toks + sum(estimate_event_tokens(ev) for ev in history)


def clear_old_tool_outputs(
    history: list[dict[str, Any]],
    *,
    protect_recent: int = PROTECTED_RECENT_OUTPUTS,
    clear_above_chars: int = CLEAR_ABOVE_CHARS,
) -> tuple[list[dict[str, Any]], int]:
    """
    Replace oversized tool outputs older than the most recent `protect_recent`
    tool events with compact placeholders while preserving exact `call_id`,
    `tool`, and `native_part` pairing.
    """
    tool_indices = [i for i, ev in enumerate(history) if "tool" in ev]
    protected = set(tool_indices[-protect_recent:]) if protect_recent > 0 else set()
    cleared_count = 0
    out: list[dict[str, Any]] = []
    for idx, ev in enumerate(history):
        copied = copy.deepcopy(ev)
        if idx not in protected and "tool" in copied and "result" in copied:
            serialized = json.dumps(copied["result"], ensure_ascii=False, default=str)
            if len(serialized) > clear_above_chars:
                copied["result"] = {
                    "compacted": True,
                    "notice": CLEARED_TEMPLATE.format(chars=len(serialized)),
                }
                cleared_count += 1
        out.append(copied)
    return out, cleared_count


@dataclass
class CompactionGuard:
    """Stateful guard with stuck-head backoff so compaction never thrashes every turn."""

    budget: CompactionBudget
    stuck_head_tokens: int | None = None
    compactions: int = 0

    def maybe_compact(self, prompt: str, history: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if self.budget.window <= 0:
            return history
        current = estimate_history_tokens(prompt, history)
        trigger = self.budget.trigger()
        if current < trigger:
            return history
        if self.stuck_head_tokens is not None:
            growth_needed = max(1, self.budget.effective_span() // 10)
            if current < self.stuck_head_tokens + growth_needed:
                return history

        compacted, cleared = clear_old_tool_outputs(
            history, protect_recent=PROTECTED_RECENT_OUTPUTS
        )
        after = estimate_history_tokens(prompt, compacted)
        if cleared > 0:
            self.compactions += 1
        if after >= trigger:
            self.stuck_head_tokens = after
        else:
            self.stuck_head_tokens = None
        return compacted
