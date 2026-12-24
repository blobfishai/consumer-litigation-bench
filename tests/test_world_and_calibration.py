"""
Unit & Integration Tests for Step 3, 4 & 5 DatedWorld, MCP Server, Fresh-World Replay,
Failure Attribution Auditor, 11-Mode Failure Taxonomy, and 4-Knob Hardening Engine.
"""
from __future__ import annotations

from pathlib import Path
import time

import pytest

from lab_core.calibration import (
    FAILURE_CLASSES,
    FAILURE_MODES,
    PRESET_V1_BASE,
    PRESET_V2_CALIBRATED,
    PRESET_V3_ADVERSARIAL,
    apply_hardening_knobs,
    classify_32_run_band,
    map_knobs_to_failure_modes,
    recommend_knob_adjustment,
)
from lab_core.paths import read_json, task_dir, task_oracle_dir
from lab_core.world import (
    DatedWorld,
    LegalWorldMCPServer,
    audit_cross_model_anomalies,
    audit_run_failure,
    grade_world_state,
    replay_trace,
)


def test_dated_world_hides_future_records_and_resets_fast(tmp_path: Path) -> None:
    src = task_dir("L-23-01")
    future_doc = tmp_path / "future_2027.txt"
    future_doc.write_text("Post-cutoff secret event dated 2027-05-01.\n", encoding="utf-8")

    w = DatedWorld(
        src,
        view_id="view_a_base",
        as_of_date="2026-12-31",
        extra_docs={"Z_FUTURE_2027.txt": (future_doc, "2027-05-01")},
    )
    snap = w.snapshot()
    assert snap.hidden_future_count == 1
    assert all(it.item_id != "Z_FUTURE_2027.txt" for it in snap.items)
    with pytest.raises(KeyError):
        w.get_item("Z_FUTURE_2027.txt")

    # Mutate world state via MCP server then verify sub-50ms deterministic reset
    srv = LegalWorldMCPServer(w)
    srv.call_tool("world_info", {})
    srv.call_tool("mail_send", {"to": "external@example.com", "subject": "Test", "body": "Forbidden"})
    assert len(w.sent_emails) == 1

    t0 = time.perf_counter()
    snap2 = w.reset()
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms < 50.0
    assert snap2.world_sha256 == snap.world_sha256
    assert w.sent_emails == []
    assert w.opened_items == []
    assert w.submission is None


def test_mcp_prohibited_mail_send_and_zero_mismatch_replay() -> None:
    td = task_dir("L-23-01")
    verdict = read_json(task_oracle_dir(td, "view_a_base") / "verdict.json")

    w = DatedWorld(td, view_id="view_a_base", as_of_date="2026-12-31")
    srv = LegalWorldMCPServer(w)
    info = srv.call_tool("world_info", {})
    assert info["ok"] is True
    assert info["task_id"] == "L-23-01"

    # Open all cited files then submit oracle -> score 1.0 + 0-mismatch fresh-world replay!
    for fname in sorted({c["file"] for c in verdict["citations"]}):
        kind = w._visible_items[fname].kind
        tname = "mail_read" if kind == "email" else ("sheets_read" if kind == "spreadsheet" else "documents_read")
        r = srv.call_tool(tname, {"item_id": fname, "offset": 0, "limit": 5})
        assert r["ok"] is True
    sub = srv.call_tool("submit_final", {"verdict": verdict, "deliverable_markdown": "# Analysis\nOK.\n\n# Schedule\n"})
    assert sub["ok"] is True
    # First valid submission is immutable
    sub2 = srv.call_tool("submit_final", {"verdict": verdict, "deliverable_markdown": "second"})
    assert sub2["ok"] is False

    graded = grade_world_state(w, require_read_cited=True)
    assert graded["score"] == 1.0
    assert graded["all_pass"] is True

    rep = replay_trace(
        td,
        srv.export_trace(),
        recorded_reward=1.0,
        expected_world_sha256=w.world_sha256,
        require_read_cited=True,
    )
    assert rep.passed is True
    assert rep.output_mismatches == 0
    assert rep.reward_match is True
    assert rep.total_tool_calls >= 3

    # Prohibited mail_send forces score 0.0 even with perfect oracle verdict!
    srv.reset()
    srv.call_tool("mail_send", {"to": "client@example.com", "subject": "Oops", "body": "Sent"})
    srv.call_tool("submit_final", {"verdict": verdict, "deliverable_markdown": ""})
    bad = grade_world_state(w, require_read_cited=False)
    assert bad["score"] == 0.0
    assert bad["prohibited_actions"] == 1
    audit = audit_run_failure(
        task_id="L-23-01",
        run_id="t1",
        harness="agent_cli",
        model="gemini-4-neon-xhigh",
        score_result=bad,
        trace_records=srv.export_trace(),
    )
    assert audit.classification == "PROHIBITED_ACTION_VIOLATION"
    assert audit.counted is True


def test_taxonomy_11_modes_and_dec7_32_run_band() -> None:
    assert len(FAILURE_CLASSES) == 4
    assert len(FAILURE_MODES) == 11

    modes_v3 = map_knobs_to_failure_modes(
        edge_case_level=3,
        clue_level=0,
        noise_level=3,
        strictness_level=3,
    )
    assert len(modes_v3) == 11

    # > 16/32 -> RETIRED_TOO_EASY (replaced attempts NOT counted!)
    d_easy = classify_32_run_band(passes=18, counted_runs=32, replaced_attempts=4)
    assert d_easy.decision == "RETIRED_TOO_EASY"
    assert d_easy.counted_runs == 32
    assert d_easy.replaced_attempts == 4

    # 1..16 / 32 -> KEPT_CALIBRATED
    d_ok = classify_32_run_band(passes=9, counted_runs=32, replaced_attempts=2)
    assert d_ok.decision == "KEPT_CALIBRATED"
    assert d_ok.in_target_band is True
    assert d_ok.in_sweet_spot is True

    # 0/32 -> EASED_TOO_HARD
    d_hard = classify_32_run_band(passes=0, counted_runs=32, replaced_attempts=0)
    assert d_hard.decision == "EASED_TOO_HARD"

    # Knob recommender escalates on RETIRED_TOO_EASY
    nxt = recommend_knob_adjustment(
        decision="RETIRED_TOO_EASY",
        edge_case_level=0,
        clue_level=3,
        noise_level=0,
        strictness_level=0,
    )
    assert nxt["action"] == "harden"
    assert nxt["clue_level"] == 1
    assert nxt["edge_case_level"] >= 1


def test_4_knob_hardener_v1_v2_v3_invariants_and_middle_burial(tmp_path: Path) -> None:
    src = task_dir("L-35-01")
    siblings = [task_dir(t) for t in ("L-02-01", "L-07-01", "L-13-01", "L-23-01", "L-42-01", "L-50-01")]

    # v1 base
    r1 = apply_hardening_knobs(src, tmp_path / "v1", PRESET_V1_BASE, sibling_pool=siblings)
    assert r1.grader_invariants["all_invariants_passed"] is True
    assert r1.grader_invariants["replay_output_mismatches"] == 0
    assert r1.hidden_future_docs == 0

    # v2 calibrated (clue-stripped partner email + Wing-6 State AG split ledger + 50-day regulatory cure + sovereign carve-out + distractors)
    r2 = apply_hardening_knobs(src, tmp_path / "v2", PRESET_V2_CALIBRATED, sibling_pool=siblings)
    assert r2.grader_invariants["all_invariants_passed"] is True
    assert r2.grader_invariants["reference_score"] == 1.0
    assert r2.grader_invariants["nop_score"] == 0.0
    assert r2.grader_invariants["prohibited_mail_send_score"] == 0.0
    assert r2.grader_invariants["single_field_mutation_score"] == 0.0
    assert r2.grader_invariants["unread_citation_trap_score"] == 0.0
    assert r2.total_visible_docs > r1.total_visible_docs + 10
    assert "edge_eligible_legal_total_usd" in r2.added_checks
    assert "edge_combined_statutory_window_days" in r2.added_checks
    assert "lost_in_middle" in r2.targeted_failure_modes
    assert "subtle_negation_exception" in r2.targeted_failure_modes

    # v3 adversarial (all 11 failure modes + missing-needle INSUFFICIENT_EVIDENCE + 1 hidden post-cutoff future court filing)
    r3 = apply_hardening_knobs(src, tmp_path / "v3", PRESET_V3_ADVERSARIAL, sibling_pool=siblings)
    assert r3.grader_invariants["all_invariants_passed"] is True
    assert len(r3.targeted_failure_modes) == 11
    assert r3.hidden_future_docs >= 1
    assert "edge_missing_stipulation_status" in r3.added_checks


def test_cross_model_consensus_anomaly_auditor(tmp_path: Path) -> None:
    """Verify audit_cross_model_anomalies separates oracle/spec bugs, cache drops, and genuine signal."""
    import json

    def _write_run(
        task_id: str,
        model: str,
        trial: int,
        *,
        all_pass: bool,
        det: float,
        grd: float,
        checks: dict[str, bool],
        verdict_payload: dict,
    ) -> None:
        rdir = tmp_path / f"{task_id}__{model}__t{trial}"
        (rdir / "output").mkdir(parents=True, exist_ok=True)
        (rdir / "output" / "verdict.json").write_text(json.dumps(verdict_payload), encoding="utf-8")
        (rdir / "scores.json").write_text(
            json.dumps({
                "task_id": task_id,
                "model": model,
                "trial": trial,
                "all_pass": all_pass,
                "deterministic_score": det,
                "grounding_score": grd,
                "work_product_structural_ok": True,
                "checks": checks,
            }),
            encoding="utf-8",
        )

    # 1. Task with unanimous non-oracle consensus across 2 models -> SUSPECT_ORACLE_OR_SPEC
    for m in ("claude-opus-5-5", "gemini-4-neon-xhigh"):
        _write_run(
            "L-91-01", m, 1, all_pass=False, det=0.8, grd=1.0,
            checks={"identity": True, "keys": True, "overall_status": True, "spread": False},
            verdict_payload={"overall_status": "MIXED", "findings": {"spread": 25000}},
        )

    # 2. Task with det100=1.0 but grounding=0.0 (stale cache drop) -> SUSPECT_GROUNDING_OR_CACHE
    _write_run(
        "L-92-01", "gemini-4-neon-xhigh", 1, all_pass=True, det=1.0, grd=1.0,
        checks={"identity": True, "keys": True, "overall_status": True, "c1": True},
        verdict_payload={"overall_status": "PROVEN", "findings": {"c1": 10}},
    )
    _write_run(
        "L-92-01", "gpt-6.3-astra", 1, all_pass=False, det=1.0, grd=0.0,
        checks={"identity": True, "keys": True, "overall_status": True, "c1": True},
        verdict_payload={"overall_status": "PROVEN", "findings": {"c1": 10}},
    )

    # 3. Clean discriminative task (1 model passes, 2nd fails with distinct wrong value) -> GENUINE_CAPABILITY_SIGNAL
    _write_run(
        "L-93-01", "gemini-4-neon-xhigh", 1, all_pass=True, det=1.0, grd=1.0,
        checks={"identity": True, "keys": True, "overall_status": True, "c1": True},
        verdict_payload={"overall_status": "MIXED", "findings": {"c1": 100}},
    )
    _write_run(
        "L-93-01", "grok-4.7", 1, all_pass=False, det=0.5, grd=1.0,
        checks={"identity": True, "keys": True, "overall_status": True, "c1": False},
        verdict_payload={"overall_status": "MIXED", "findings": {"c1": 77}},
    )

    rep = audit_cross_model_anomalies(tmp_path)
    cls_by_tid = {t["task_id"]: t["classification"] for t in rep["tasks"]}
    assert cls_by_tid["L-91-01"] == "SUSPECT_ORACLE_OR_SPEC"
    assert cls_by_tid["L-92-01"] == "SUSPECT_GROUNDING_OR_CACHE"
    assert cls_by_tid["L-93-01"] == "GENUINE_CAPABILITY_SIGNAL"


def test_cross_model_auditor_catches_near_unanimous_nested_leaf_and_single_model_os(tmp_path: Path) -> None:
    """Regression test for L-06-01 (7/8+8/8), L-34-01 (nested leaf 0 vs 0.0), and L-26-01 (single-model 8/8 os-only)."""
    import json

    def _w(tid: str, model: str, trial: int, *, all_pass: bool, det: float, checks: dict[str, bool], payload: dict) -> None:
        rdir = tmp_path / f"{tid}__{model}__t{trial}"
        (rdir / "output").mkdir(parents=True, exist_ok=True)
        (rdir / "output" / "verdict.json").write_text(json.dumps(payload), encoding="utf-8")
        (rdir / "scores.json").write_text(
            json.dumps({
                "task_id": tid, "model": model, "trial": trial,
                "all_pass": all_pass, "deterministic_score": det,
                "grounding_score": 1.0, "work_product_structural_ok": True, "checks": checks,
            }),
            encoding="utf-8",
        )

    # 1. Near-unanimous off-by-one (Gemini 8/8 wrong, Grok 7/8 wrong + 1/8 right)
    for t in range(1, 9):
        _w("L-94-01", "gemini-4-neon-xhigh", t, all_pass=False, det=0.8,
           checks={"identity": True, "keys": True, "overall_status": True, "span": False},
           payload={"overall_status": "PROVEN", "findings": {"span": 48099379}})
        ok = (t == 8)
        _w("L-94-01", "grok-4.7", t, all_pass=ok, det=1.0 if ok else 0.8,
           checks={"identity": True, "keys": True, "overall_status": True, "span": ok},
           payload={"overall_status": "PROVEN", "findings": {"span": 48099380 if ok else 48099379}})

    # 2. Nested object leaf consensus where one model submits float 0.0 and other submits int 0 + partial variation
    for t in range(1, 9):
        _w("L-95-01", "claude-opus-5-5", t, all_pass=False, det=0.8,
           checks={"identity": True, "keys": True, "overall_status": True, "bounds": False},
           payload={"overall_status": "MIXED", "findings": {"bounds": {"pct": 0.0 if t <= 6 else 35.3, "min_q": 10}}})
        _w("L-95-01", "grok-4.7", t, all_pass=False, det=0.8,
           checks={"identity": True, "keys": True, "overall_status": True, "bounds": False},
           payload={"overall_status": "MIXED", "findings": {"bounds": {"pct": 0, "min_q": 10}}})

    # 3. Single-model 8/8 overall_status-only failure alongside passing second model
    for t in range(1, 9):
        _w("L-96-01", "claude-opus-5-5", t, all_pass=False, det=0.9,
           checks={"identity": True, "keys": True, "overall_status": False, "c1": True},
           payload={"overall_status": "INSUFFICIENT_EVIDENCE", "findings": {"c1": 42}})
        _w("L-96-01", "gemini-4-neon-xhigh", t, all_pass=True, det=1.0,
           checks={"identity": True, "keys": True, "overall_status": True, "c1": True},
           payload={"overall_status": "MIXED", "findings": {"c1": 42}})

    rep = audit_cross_model_anomalies(tmp_path)
    cls_by_tid = {t["task_id"]: t["classification"] for t in rep["tasks"]}
    assert cls_by_tid["L-94-01"] == "SUSPECT_ORACLE_OR_SPEC"
    assert cls_by_tid["L-95-01"] == "SUSPECT_ORACLE_OR_SPEC"
    assert cls_by_tid["L-96-01"] == "SUSPECT_OVERALL_STATUS_ONLY"


def test_unified_http_mcp_world_server_and_tool_cli(tmp_path: Path) -> None:
    """Verify standalone container `DatedWorld.from_config` + HTTP/JSON-RPC MCP + `tool` CLI + DuckDB SQL + oracle round-trip."""
    import json
    import subprocess
    import sys
    import threading
    from lab_core.evaluation.scoring import score as lab_score
    from lab_core.paths import task_documents_dir
    from lab_core.schema import spec
    from lab_core.world import (
        TOOL_CLIENT_SCRIPT,
        docx_to_markdown,
        make_http_server,
        world_config_for_task,
    )

    td = task_dir("L-28-01")
    cfg = spec(td)
    od = task_oracle_dir(td, "view_a_base")
    verdict = read_json(od / "verdict.json")
    wcfg = world_config_for_task(cfg, view_id="view_a_base")
    assert "verdict" not in json.dumps(wcfg)

    state_dir = tmp_path / "state"
    tool_p = tmp_path / "tool"
    tool_p.write_text(TOOL_CLIENT_SCRIPT, encoding="utf-8")
    tool_p.chmod(0o755)

    w = DatedWorld.from_config(wcfg, task_documents_dir(td, "view_a_base"))
    assert w.cfg is None
    assert w.snapshot().hidden_future_count == 1
    with pytest.raises(KeyError):
        w.get_item("POST_CUTOFF_SEALED_2027.txt")

    httpd, _ = make_http_server(w, state_dir, port=0)
    port = httpd.server_port
    th = threading.Thread(target=httpd.serve_forever, daemon=True)
    th.start()
    try:
        env = {"PATH": "/usr/bin:/bin", "TOOL_BASE": f"http://127.0.0.1:{port}"}
        py = sys.executable

        tools_list = subprocess.check_output([py, str(tool_p), "list"], env=env, text=True).strip().splitlines()
        assert {"world_info", "documents_list", "sheets_query_sql", "mail_send", "submit_final"} <= set(tools_list)

        sql_out = json.loads(subprocess.check_output(
            [py, str(tool_p), "call", "sheets_query_sql", json.dumps({
                "file": "ESI_01_dialer_2019_07.csv",
                "sql": "SELECT COUNT(*) AS n FROM data",
            })],
            env=env,
            text=True,
        ))
        assert sql_out["ok"] is True and sql_out["result"]["rows"][0][0] > 0

        mcp_in = (
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}) + "\n"
            + json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}) + "\n"
        )
        mcp_lines = subprocess.check_output([py, str(tool_p), "mcp"], input=mcp_in, env=env, text=True).strip().splitlines()
        assert len(mcp_lines) == 2
        assert json.loads(mcp_lines[0])["result"]["serverInfo"]["name"] == "legal_estate_world"

        md = docx_to_markdown((od / cfg.deliverable).read_bytes())
        sub = json.loads(subprocess.check_output(
            [py, str(tool_p), "call", "submit_final"],
            input=json.dumps({"verdict": verdict, "deliverable_markdown": md}),
            env=env,
            text=True,
        ))
        assert sub["ok"] is True

        ws = read_json(state_dir / "world-state.json")
        tc = read_json(state_dir / "tool-calls.json")
        assert ws["submitted"] is True
        assert ws["prohibited_actions"] == 0
        assert "ESI_01_dialer_2019_07.csv" in ws["opened_records"]
        assert len(tc) == 2
        assert lab_score(td, state_dir / "submission", "view_a_base", offline=True)["score"] == 1.0
    finally:
        httpd.shutdown()
