"""Unit tests for River Pilot eval harness reliability modules in lab_core."""
from __future__ import annotations

import io
import json
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError

import pytest

from lab_core.harness.adapters.base import Action
from lab_core.harness.adapters.providers import Client, ENDPOINTS, create
from lab_core.harness.agent_loop import run_loop
from lab_core.harness.backoff import (
    BusyScope,
    GatePaused,
    GateProceed,
    GateWait,
    MAX_BACKOFF_SEC,
    RecordPaused,
    RecordWait,
    SharedBackoff,
)
from lab_core.harness.compaction import (
    CompactionBudget,
    CompactionGuard,
    clear_old_tool_outputs,
    estimate_history_tokens,
)
from lab_core.harness.prompt_cache import assert_prefix_invariant
from lab_core.harness.repetition import COPIES, MAX_PERIOD, RepetitionDetector, ToolLoopDetector
from lab_core.harness.tools import ToolExecutor
from lab_core.tools import spans_for
from lab_core.tools.video_inspect import (
    is_supported_video_file,
    try_load_gemini_video_part,
    video_type,
)


def _mock_reply(provider: str, name: str, args: dict | None = None) -> dict:
    args = args or {}
    if provider == "anthropic":
        return {"content": [{"type": "tool_use", "id": "call_x", "name": name, "input": args}]}
    if provider == "google":
        return {
            "candidates": [
                {"content": {"parts": [{"functionCall": {"name": name, "args": args}, "thoughtSignature": "sig1"}]}}
            ]
        }
    return {
        "choices": [
            {"message": {"tool_calls": [{"id": "call_x", "function": {"name": name, "arguments": json.dumps(args)}}]}}
        ]
    }


def test_shared_backoff_exponential_retry_after_and_pause() -> None:
    now = [100.0]

    def _clock() -> float:
        return now[0]

    shared = SharedBackoff(clock=_clock, jitter_fn=lambda: 0.9, spread_fn=lambda: 0.5)
    delays: list[float] = []
    sibling_waits: list[float] = []

    for _ in range(8):
        gate = shared.before_attempt()
        assert isinstance(gate, GateProceed)
        rec = shared.record_rate_limit(
            gate.generation,
            after=1.0,
            base_delay=0.5,
            scope=BusyScope.SERVICE,
            reason="HTTP 429",
        )
        assert isinstance(rec, RecordWait)
        sib = shared.before_attempt()
        assert isinstance(sib, GateWait)
        delays.append(rec.delay)
        sibling_waits.append(sib.delay)
        now[0] += rec.delay + 0.001

    assert 1.0 < delays[0] <= 2.0
    assert delays[3] > 2.0
    assert sibling_waits[3] > 2.0
    assert 30.0 < delays[7] <= MAX_BACKOFF_SEC

    # Retry-After > MAX_BACKOFF_SEC is honoured without capping at MAX_BACKOFF_SEC
    long_gate = SharedBackoff(clock=_clock, jitter_fn=lambda: 0.8, spread_fn=lambda: 0.5)
    long_rec = long_gate.record_rate_limit(0, after=90.0, base_delay=0.5)
    assert isinstance(long_rec, RecordWait)
    assert 90.0 < long_rec.delay <= 112.5

    # Pause supersedes stale 429s and blocks siblings fail-fast
    ref_gen = long_gate.record_paused("service_paused")
    assert long_gate.is_paused()
    assert long_gate.is_refusal_current(ref_gen)
    assert isinstance(long_gate.before_attempt(), GatePaused)
    assert isinstance(long_gate.record_rate_limit(0, after=1.0), RecordPaused)


def test_provider_client_retries_429_via_shared_backoff(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "offline-only")
    now = [100.0]
    sleeps: list[float] = []
    calls = 0

    def _sleep(delay: float) -> None:
        sleeps.append(delay)
        now[0] += delay + 0.001

    def _transport(url, headers, payload):
        nonlocal calls
        calls += 1
        if calls == 1:
            hdrs = Message()
            hdrs["Retry-After"] = "2"
            raise HTTPError(url, 429, "Too Many Requests", hdrs, io.BytesIO(b""))
        return _mock_reply("openai", "finish")

    gate = SharedBackoff(clock=lambda: now[0], jitter_fn=lambda: 0.75, spread_fn=lambda: 0.25)
    client = Client("openai", "gpt-unit", transport=_transport, backoff=gate, sleep_fn=_sleep)
    action = client.request("solve task", [], tools=True)
    assert action.tool == "finish"
    assert calls == 2
    assert len(sleeps) == 1 and sleeps[0] >= 2.0
    assert not gate.is_busy()


def test_repetition_and_tool_loop_breakers(tmp_path: Path) -> None:
    phrase = "Periodic status verification line repeated verbatim. "
    det = RepetitionDetector()
    assert det.push("Prefix. " + phrase * 40 + "End.")

    # Long period across buffer rollover and whitespace variations
    det2 = RepetitionDetector()
    paragraph = "".join(f"{n:07d} " for n in range(256))
    assert len(paragraph) == MAX_PERIOD
    for i in range(1500):
        assert not det2.push(f"unique row {i}\n")
    for _ in range(COPIES - 1):
        assert not det2.push(paragraph)
    assert det2.push(paragraph.replace(" ", "\n  ") * 2)

    # Formatting rules & changing code are allowed
    det3 = RepetitionDetector()
    assert not det3.push("|---|---|\n" * 2000)
    assert not det3.push("Short quote. " * 8)
    for i in range(1000):
        assert not det3.push(f"    val_{i} = compute(a, {i})\n")

    # ToolLoopDetector catches identical consecutive tool calls inside run_loop
    class StuckAgent:
        def turn(self, prompt, history):
            return Action("glob", {"pattern": "documents/*"})

    tools = ToolExecutor({}, tmp_path / "output", "memo.docx")
    metrics = run_loop(StuckAgent(), tools, "prompt", tmp_path, max_turns=30, max_identical_tool_streak=4)
    assert not metrics["finished"]
    assert metrics["turns"] == 3
    assert metrics["loop_detected"] == "identical_tool_loop:glob"
    assert ToolLoopDetector(3).observe("read", {"path": "a"}) is False


def test_compaction_guard_preserves_recent_outputs_and_pairing(tmp_path: Path) -> None:
    big = "X" * 2000
    history = [
        {"tool": "read", "arguments": {"path": "documents/a.txt"}, "result": {"spans": {"line:1": big}}, "call_id": "c1"},
        {"tool": "read", "arguments": {"path": "documents/b.txt"}, "result": {"spans": {"line:1": big}}, "call_id": "c2"},
        {"tool": "read", "arguments": {"path": "documents/c.txt"}, "result": {"spans": {"line:1": big}}, "call_id": "c3"},
        {"tool": "read", "arguments": {"path": "documents/d.txt"}, "result": {"spans": {"line:1": big}}, "call_id": "c4"},
    ]
    cleared, count = clear_old_tool_outputs(history, protect_recent=2)
    assert count == 2
    assert cleared[0]["result"]["compacted"] is True and cleared[0]["call_id"] == "c1"
    assert cleared[1]["result"]["compacted"] is True and cleared[1]["call_id"] == "c2"
    # Last 2 tool outputs stay verbatim
    assert cleared[2]["result"]["spans"]["line:1"] == big
    assert cleared[3]["result"]["spans"]["line:1"] == big

    budget = CompactionBudget(window=2000, threshold=0.80, reserved_output_tokens=200, keep_tokens=400)
    guard = CompactionGuard(budget)
    before = estimate_history_tokens("sys", history)
    after_hist = guard.maybe_compact("sys", history)
    assert guard.compactions == 1
    assert estimate_history_tokens("sys", after_hist) < before


def test_video_magic_byte_sniffer_and_tools_dispatch(tmp_path: Path) -> None:
    mp4 = b"\x00\x00\x00\x18ftypisom\x00\x00\x02\x00isomiso2"
    mov = b"\x00\x00\x00\x14ftypqt  \x20\x05\x03\x00qt  "
    compat_mp4 = b"\x00\x00\x00\x1cftypXXXX\x00\x00\x00\x00mp42isom"
    webm = b"\x1a\x45\xdf\xa3\x9f\x42\x86\x81\x01\x42\x82\x84webm\x42\x87\x81\x02"
    heic = b"\x00\x00\x00\x18ftypheic\x00\x00\x00\x00mif1heic"
    avif = b"\x00\x00\x00\x18ftypavif\x00\x00\x00\x00avifmif1"

    assert video_type(mp4) == "video/mp4"
    assert video_type(mov) == "video/quicktime"
    assert video_type(compat_mp4) == "video/mp4"
    assert video_type(webm) == "video/webm"
    assert video_type(heic) is None
    assert video_type(avif) is None
    assert video_type(b"not a video") is None

    mp4_path = tmp_path / "training_clip.mp4"
    mp4_path.write_bytes(mp4)
    assert is_supported_video_file(mp4_path)
    part = try_load_gemini_video_part(mp4_path)
    assert part is not None and part["type"] == "video" and part["mime_type"] == "video/mp4"

    meta = spans_for(".mp4", mp4)
    assert meta["mime_type"] == "video/mp4"
    assert meta["bytes"] == str(len(mp4))
    with pytest.raises(ValueError, match="unsupported_or_invalid_video_magic_bytes"):
        spans_for(".mp4", heic)


@pytest.mark.parametrize("provider", list(ENDPOINTS))
def test_prompt_cache_prefix_invariance_across_providers(provider: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(ENDPOINTS[provider][0], "offline-only")
    seen_payloads: list[dict] = []
    scripted = [
        ("glob", {"pattern": "documents/*"}),
        ("read", {"path": "documents/EX_01.txt", "offset": 0, "limit": 20}),
        ("finish", {}),
    ]

    def _transport(url, headers, payload):
        seen_payloads.append(payload)
        tool, args = scripted[len(seen_payloads) - 1]
        return _mock_reply(provider, tool, args)

    adapter = create(f"{provider}/cache-unit", transport=_transport)
    history: list[dict] = []
    for idx in range(len(scripted)):
        action = adapter.turn("Static assignment prompt without timestamps.", history.copy())
        history.append(
            {
                "tool": action.tool,
                "arguments": action.args,
                "result": {"step": idx, "ok": True},
                "call_id": action.call_id,
                "native_part": action.native_part,
            }
        )

    report = assert_prefix_invariant(provider, seen_payloads)
    assert report["invariant"] is True and report["turns"] == 3

    # Deliberate cache-busting mutation in turn 2 must fail loudly
    mutated = json.loads(json.dumps(seen_payloads))
    if provider == "google":
        mutated[2]["contents"][0]["parts"][0]["text"] += " drift"
    elif provider == "anthropic":
        mutated[2]["messages"][0]["content"][0]["text"] += " drift"
    else:
        mutated[2]["messages"][0]["content"] += " drift"
    with pytest.raises(AssertionError, match="mutated cached prefix"):
        assert_prefix_invariant(provider, mutated)


def test_pack_b_dialects_cache_breakpoints_gpt62_refused_params_and_images(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    import base64
    import struct
    from lab_core.harness.agent_loop import REPLY_SENT_NOTE, fold_silent_tail
    from lab_core.harness.dialect import (
        DUMMY_THOUGHT_SIGNATURE,
        Dialect,
        caches_instructions,
        fit_payload_images,
        image_exceeds_patch_limit,
    )
    from lab_core.harness.prompt_cache import (
        PrefixTracker,
        count_anthropic_breakpoints,
        estimate_breakdown,
    )
    from lab_core.harness.tools import bound_output

    # 1. Effort fallback & GPT-6.2+ instruction caching rule
    capped = Dialect(efforts=("low", "medium"))
    assert capped.effort("xhigh") == "medium"
    assert Dialect(efforts=("low", "high", "max")).effort("xhigh") == "high"
    assert caches_instructions("gpt-6.0") is True
    assert caches_instructions("gpt-6.2-astra") is False
    assert caches_instructions("gpt-6.3-astra") is False
    assert caches_instructions("gpt-7-astra") is False

    # 2. GPT-6.2+ sends leading developer message + prompt_cache_key; GPT-6.0 sends system
    monkeypatch.setenv("OPENAI_API_KEY", "offline-only")
    seen_openai: list[dict] = []

    def _cap_openai(url, headers, payload):
        seen_openai.append(payload)
        return _mock_reply("openai", "finish")

    Client("openai", "gpt-6.3-astra", transport=_cap_openai, thread_id="thr-1").request(
        "user msg", [], tools=True, system_prompt="Stable system prompt."
    )
    assert seen_openai[-1]["messages"][0]["role"] == "developer"
    assert seen_openai[-1]["prompt_cache_key"] == "thr-1"

    Client("openai", "gpt-6-astra", transport=_cap_openai, thread_id="thr-1").request(
        "user msg", [], tools=True, system_prompt="Stable system prompt."
    )
    assert seen_openai[-1]["messages"][0]["role"] == "system"

    # 3. Chat Completions auto-drops refused optional parameter (`prompt_cache_key`)
    drop_calls = 0
    drop_payloads: list[dict] = []

    def _refuse_cache_key(url, headers, payload):
        nonlocal drop_calls
        drop_calls += 1
        drop_payloads.append(json.loads(json.dumps(payload)))
        if "prompt_cache_key" in payload:
            raise HTTPError(
                url,
                400,
                "Bad Request",
                Message(),
                io.BytesIO(b'{"error":{"message":"Unknown parameter: prompt_cache_key"}}'),
            )
        return _mock_reply("openai", "finish")

    c_drop = Client("openai", "gpt-6.3-astra", transport=_refuse_cache_key, thread_id="thr-drop")
    assert c_drop.request("go", [], tools=True).tool == "finish"
    assert drop_calls == 2
    assert "prompt_cache_key" in drop_payloads[0] and "prompt_cache_key" not in drop_payloads[1]

    # 4. Terminal quota refusal fails fast in 1 attempt (zero backoff retries)
    term_calls = 0

    def _quota_spent(url, headers, payload):
        nonlocal term_calls
        term_calls += 1
        raise HTTPError(
            url,
            429,
            "Too Many Requests",
            Message(),
            io.BytesIO(b'{"error":{"message":"You exceeded your current quota"}}'),
        )

    c_term = Client("openai", "gpt-6.3-astra", transport=_quota_spent, backoff=SharedBackoff())
    with pytest.raises(RuntimeError, match="Terminal quota refusal"):
        c_term.request("go", [], tools=True)
    assert term_calls == 1

    # 5. Anthropic attaches 1h cache breakpoints on settled user turns
    monkeypatch.setenv("ANTHROPIC_API_KEY", "offline-only")
    seen_anth: list[dict] = []
    Client("anthropic", "claude-opus-5-5", transport=lambda u, h, p: (seen_anth.append(p) or _mock_reply("anthropic", "finish"))).request(
        "review docs", [], tools=True, system_prompt="Partner instructions"
    )
    assert count_anthropic_breakpoints(seen_anth[0], required_ttl="1h") == 1
    assert seen_anth[0]["system"][0]["cache_control"] == {"type": "ephemeral", "ttl": "1h"}

    # 6. Gemini injects skip_thought_signature_validator on foreign functionCalls
    monkeypatch.setenv("GEMINI_API_KEY", "offline-only")
    seen_gem: list[dict] = []
    Client("google", "gemini-4-neon-xhigh", transport=lambda u, h, p: (seen_gem.append(p) or _mock_reply("google", "finish"))).request(
        "review docs",
        [{"tool": "glob", "arguments": {}, "result": ["a.pdf"]}],
        tools=True,
    )
    replayed_part = seen_gem[0]["contents"][1]["parts"][0]
    assert replayed_part["thoughtSignature"] == DUMMY_THOUGHT_SIGNATURE

    # 7. Image 30,000-patch ceiling detection & safe omission on undecodable oversized PNG header
    huge_png = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR" + struct.pack(">II", 12000, 12000) + b"\x08\x02\x00\x00\x00"
    assert image_exceeds_patch_limit(huge_png) is True
    img_payload = {
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": "data:image/png;base64," + base64.b64encode(huge_png).decode("ascii")},
                    }
                ],
            }
        ]
    }
    fitted = fit_payload_images(img_payload)
    # Either resized cleanly or replaced with safe placeholder text
    part0 = fitted["messages"][0]["content"][0]
    assert part0["type"] in ("image_url", "text")

    # 8. PrefixTracker + TokenBreakdown + bound_output + ConfinedRoot + silent-tail folding
    tracker = PrefixTracker("anthropic")
    d0 = tracker.observe(seen_anth[0])
    assert d0.first is True
    bd = estimate_breakdown("anthropic", seen_anth[0])
    assert bd.system > 0 and bd.tools > 0 and bd.conversation > 0

    trunc = bound_output("A" * 5000, max_chars=500)
    assert "chars omitted" in trunc and len(trunc) < 600
    assert "does not establish task completion" in REPLY_SENT_NOTE

    hist = [{"tool": "glob", "arguments": {}, "result": []}, {"text": ""}]
    assert fold_silent_tail(hist) == 1 and len(hist) == 1

    # ConfinedRoot rejects symlinked output target AND root directory inode swaps
    out_dir = tmp_path / "out"
    tools = ToolExecutor({}, out_dir, "memo.docx")
    (tmp_path / "outside.txt").write_text("secret", encoding="utf-8")
    (out_dir / "verdict.json").symlink_to(tmp_path / "outside.txt")
    with pytest.raises(ValueError, match="prohibited|Outside workspace"):
        tools.write("output/verdict.json", "{}")
    (out_dir / "verdict.json").unlink()
    out_dir.rename(tmp_path / "out_moved")
    out_dir.mkdir()
    with pytest.raises(ValueError, match="changed identity"):
        tools.write("output/verdict.json", "{}")

