import json

import pytest

from lab_core.evaluation.controls import reference
from lab_core.evaluation.judge import OpenAIJudge, AnthropicJudge, GeminiJudge
from lab_core.evaluation.scoring import score_submission
from lab_core.harness.adapters.base import Action
from lab_core.harness.adapters.providers import create, ENDPOINTS
from lab_core.harness.agent_loop import run_loop
from lab_core.harness.tools import ToolExecutor
from lab_core.paths import read_json, task_dir
from lab_core.tools.filesystem import evidence


def mock_reply(provider, name, text):
    if provider == "anthropic":
        return {"content": [{"type": "tool_use", "id": "a", "name": name, "input": {}}
                            if name else {"type": "text", "text": text}]}
    if provider == "google":
        part = {"functionCall": {"name": name, "args": {}}, "thoughtSignature": "a"} if name else {"text": text}
        return {"candidates": [{"content": {"parts": [part]}}]}
    item = {"id": "a", "function": {"name": name, "arguments": "{}"}}
    return {"choices": [{"message": {"tool_calls": [item]} if name else {"content": text}}]}


@pytest.mark.parametrize("provider", list(ENDPOINTS))
def test_tool_history(provider, monkeypatch):
    key, base = ENDPOINTS[provider]
    monkeypatch.delenv(key, raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match=key):
        create(provider+"/unit")
    monkeypatch.setenv(key, "offline-only")
    requests = []

    def transport(url, headers, payload):
        assert url.startswith(base)
        assert "offline-only" in str(headers)
        tools = str(payload["tools"])
        assert all(k in tools for k in ["read", "glob", "grep", "query_csv", "edit", "write", "finish"])
        requests.append(payload)
        return mock_reply(provider, "glob" if len(requests) == 1 else "finish", "")

    adapter = create(provider+"/unit", transport=transport)
    first = adapter.turn("request", [])
    assert first.tool == "glob"
    event = dict(tool="glob", arguments={}, result=["listed-document"], call_id=first.call_id,
                 native_part=first.native_part)
    assert adapter.turn("request", [event]).tool == "finish"
    assert "listed-document" in str(requests[-1])
    if provider == "google":
        assert "thoughtSignature" in str(requests[-1])


def test_two_evidence_grounded_judges(monkeypatch):
    t = task_dir("L-02-01")
    source, raw = reference(t, "view_a_base")
    for key, _ in ENDPOINTS.values():
        monkeypatch.setenv(key, "offline-only")
    calls = []

    def transport(url, headers, payload):
        calls.append(url)
        assert "MCA_0010.eml" in str(payload) and "Non-Disclosing Basis" in str(payload)
        provider = next(k for k, (_, base) in ENDPOINTS.items() if url.startswith(base))
        return mock_reply(provider, None, json.dumps(dict(passed=provider != "google", rationale="Record reviewed")))

    a = OpenAIJudge("one", transport)
    b = AnthropicJudge("two", transport)
    c = GeminiJudge("three", transport)
    for judges in (None, [a], [a, a]):
        with pytest.raises(ValueError):
            score_submission(t, source, raw, judges=judges)
    result = score_submission(t, source, raw, judges=[a, b])
    assert result["overall_score"] == 1 and len(calls) == 12
    result = score_submission(t, source, raw, judges=[a, c])
    assert result["overall_score"] == 0 and result["rubric"]["agreement"] == 0
    broken = OpenAIJudge("malformed", lambda *args: mock_reply("openai", None, '{"passed":"yes"}'))
    with pytest.raises(ValueError):
        score_submission(t, source, raw, judges=[broken, b])


def test_bad_argument_feedback(tmp_path):
    class Agent:
        def turn(self, prompt, history):
            return [Action("read", {"path": 5}), Action("glob", {"pattern": []}),
                    Action("grep", {"query": None}), Action("edit", {"path": [], "old": "", "new": ""})][len(history)]

    executor = ToolExecutor(evidence(task_dir("L-13-01")), tmp_path/"output", "memo.docx")
    metrics = run_loop(Agent(), executor, "request", tmp_path, 4)
    assert not metrics["finished"] and metrics["provider_errors"] == 0
    events = [json.loads(line) for line in (tmp_path/"transcript.jsonl").read_text().splitlines()]
    assert all("error" in item["result"] for item in events)


@pytest.mark.parametrize(("provider", "malformed"), [
    ("openai", {"choices": [{"message": {"tool_calls": [
        {"id": "a", "function": {"name": "glob", "arguments": "{private"}}]}}]}),
    ("openai", {"choices": [{"message": {"tool_calls": None}}]}),
    ("openai", {"choices": [{"message": {"tool_calls": [
        {"id": "a", "function": {"name": "edit", "arguments": "[]"}}]}}]}),
    ("xai", {"choices": []}),
    ("anthropic", mock_reply("anthropic", None, "private")),
    ("anthropic", {"content": [{"type": "tool_use", "name": "finish", "id": "a", "input": None}]}),
    ("google", {"candidates": [{"finishReason": "SAFETY"}]}),
])
def test_malformed_turn_recovery(provider, malformed, tmp_path, monkeypatch):
    monkeypatch.setenv(ENDPOINTS[provider][0], "offline-only")
    requests = []

    def transport(url, headers, payload):
        requests.append(payload)
        return malformed if len(requests) in (2, 3) else mock_reply(
            provider, "glob" if len(requests) == 1 else "finish", "")

    adapter = create(provider+"/unit", transport=transport)
    tools = ToolExecutor({}, tmp_path/"output", "memo.docx")
    tools.write("output/memo.docx", "Draft")
    tools.write("output/verdict.json", "{}")
    metrics = run_loop(adapter, tools, "request", tmp_path, max_turns=2)
    assert metrics == read_json(tmp_path/"metrics.json")
    assert metrics["finished"] and metrics["turns"] == metrics["provider_errors"] == 2
    assert "provider_error" not in metrics and len(requests) == 4
    for request in requests[2:]:
        assert "No valid tool call" in str(request) and "memo.docx" in str(request)
        assert "private" not in str(request)
    events = [json.loads(line) for line in (tmp_path/"transcript.jsonl").read_text().splitlines()]
    assert [e["tool"] for e in events if "tool" in e] == ["glob", "finish"]
    assert [e["provider_error"]["attempt"] for e in events[1:3]] == [1, 2]


def test_provider_exhaustion_writes_failed_run(tmp_path, monkeypatch):
    from lab_core.harness import run

    monkeypatch.setenv("OPENAI_API_KEY", "offline-only")
    calls = []

    def transport(url, headers, payload):
        calls.append(payload)
        return mock_reply("openai", None, "sensitive response")

    monkeypatch.setattr(run, "create", lambda *args: create("openai/unit", transport=transport))
    folder = run.run(task_dir("L-13-01"), "openai/unit", directory=tmp_path)
    metrics = read_json(folder/"metrics.json")
    assert metrics["finished"] is False and metrics["turns"] == 0
    assert metrics["provider_errors"] == len(calls) == 3
    assert metrics["provider_error"] == {"type": "ValueError", "attempt": 3}
    log = (folder/"transcript.jsonl").read_text()
    assert len(log.splitlines()) == 3 and "sensitive response" not in log + str(metrics)


def test_judges_get_active_source_spans(packet):
    from lab_core.evaluation.scoring import trusted_excerpts
    task, view = packet
    actual = trusted_excerpts(task, view)
    v, _ = reference(task, view)
    assert all(f'{c["file"]} {c["locator"]}' in actual for c in v["citations"])
    if v["task_id"] == "L-28-01":
        counts = json.loads(actual["Active CSV counts by hour and disposition"])
        assert counts["pre_0800_id_counts"] == dict(attempts=1190, populated=1156, distinct=642, unlinked=34)
        assert ("pre_0800_called_party_local_attempts" in counts) == (view == "view_b")
