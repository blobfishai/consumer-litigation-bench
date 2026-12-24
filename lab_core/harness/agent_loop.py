import json
from pathlib import Path
from time import monotonic
from lab_core.paths import write_json
from .compaction import CompactionBudget, CompactionGuard
from .repetition import RepetitionDetector, ToolLoopDetector

MAX_PROVIDER_RETRIES = 2

# River Pilot `coordinator.rs` anti-early-stop directive for multi-step turns.
REPLY_SENT_NOTE = (
    "An earlier response included an answer, but that does not establish task completion. "
    "Inspect newly delivered results and continue any unfinished authorized work. "
    "Finish required validation and deliverables before calling finish."
)


def is_silent_event(event: dict) -> bool:
    """True when an event produced zero tool calls and zero substantive output (`fold_if_silent`)."""
    return (
        "tool" not in event
        and "provider_error" not in event
        and "loop_detected" not in event
        and not str(event.get("text") or "").strip()
    )


def fold_silent_tail(history: list[dict], count: int = 1) -> int:
    """Drop up to `count` trailing silent tick items so persistent loops don't bloat context."""
    folded = 0
    while folded < count and history and is_silent_event(history[-1]):
        history.pop()
        folded += 1
    return folded


def log_value(value):
    if isinstance(value, bytes):
        return {"binary_bytes": len(value)}
    return str(value)


def assignment(cfg, view):
    return (Path(__file__).with_name("system_prompt.md").read_text() + "\n" + cfg.instructions
            + "\n" + json.dumps(cfg.public_contract(view), ensure_ascii=False))


def run_loop(
    adapter,
    tools,
    prompt,
    folder,
    max_turns=64,
    *,
    repetition_guard: bool = True,
    max_identical_tool_streak: int = 6,
    compaction_budget: CompactionBudget | None = None,
):
    history = []
    provider_errors = turns = 0
    failure = None
    loop_reason = None
    rep_detector = RepetitionDetector() if repetition_guard else None
    tool_loop = ToolLoopDetector(max_identical_tool_streak) if repetition_guard else None
    compactor = CompactionGuard(compaction_budget) if compaction_budget is not None else None
    start = monotonic()
    (folder/"assignment.txt").write_text(prompt)
    with (folder/"transcript.jsonl").open("w") as log:
        def record(event):
            history.append(event)
            log.write(json.dumps(event, ensure_ascii=False, default=log_value)+"\n")

        for _ in range(max_turns):
            turn_history = compactor.maybe_compact(prompt, history) if compactor is not None else history.copy()
            for attempt in range(1, MAX_PROVIDER_RETRIES + 2):
                try:
                    call = adapter.turn(prompt, turn_history)
                    if not isinstance(call.tool, str) or not call.tool.strip() or not isinstance(call.args, dict):
                        raise ValueError("Invalid tool call")
                    break
                except (ValueError, TypeError, LookupError, AttributeError, OSError, RuntimeError) as error:
                    # Raw replies and exception text can contain evidence or credentials.
                    provider_errors += 1
                    detail = dict(type=type(error).__name__, attempt=attempt)
                    record(dict(provider_error=detail, result=dict(
                        error="provider_error",
                        message="No valid tool call received. Return one tool call with a JSON object for arguments.")))
                    turn_history = compactor.maybe_compact(prompt, history) if compactor is not None else history.copy()
            else:
                failure = detail
                break
            if tool_loop is not None and tool_loop.observe(call.tool, call.args):
                loop_reason = f"identical_tool_loop:{call.tool}"
                record(dict(loop_detected=loop_reason, tool=call.tool, arguments=call.args, result=dict(
                    error="loop_detected", message="Stopped repeated identical tool call streak.")))
                break
            if rep_detector is not None:
                text_payload = call.args.get("content") if isinstance(call.args.get("content"), str) else ""
                if text_payload and rep_detector.push(text_payload):
                    loop_reason = f"periodic_text_repetition:{call.tool}"
                    record(dict(loop_detected=loop_reason, tool=call.tool, result=dict(
                        error="loop_detected", message="Stopped periodic repetitive output tail.")))
                    break
            turns += 1
            try:
                reply = tools.execute(call.tool, **call.args)
            except (KeyError, ValueError, TypeError, AttributeError, OSError) as error:
                reply = {"error": type(error).__name__, "message": "Check tool parameters and active files."}
            record(dict(tool=call.tool, arguments=call.args, result=reply,
                        call_id=getattr(call, "call_id", None), native_part=getattr(call, "native_part", None)))
            if tools.finished:
                break
    metrics = dict(turns=turns, finished=tools.finished, provider_errors=provider_errors,
                   elapsed_seconds=round(monotonic()-start,3))
    if failure:
        metrics["provider_error"] = failure
    if loop_reason:
        metrics["loop_detected"] = loop_reason
    if compactor is not None and compactor.compactions > 0:
        metrics["compactions"] = compactor.compactions
    write_json(folder/"metrics.json", metrics)
    return metrics
