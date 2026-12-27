"""Comprehensive tests for CLB Core Grader v2.7.0, Intent-Drift Gate, Honest Failure Audit, and World v4."""
from __future__ import annotations

from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
import threading
import urllib.request

from docx import Document
from pydantic import ValidationError
import pytest
from reportlab.pdfgen import canvas

from lab_core import privacy_audit_gate
from lab_core.evaluation import intent_drift_gate
from lab_core.evaluation.controls import reference
from lab_core.evaluation.deterministic import (
    GRADER_VERSION,
    audit,
    compare_value,
    evaluate,
    grader_sha256,
    is_complete_token,
)
from lab_core.evaluation.intent_drift_gate import audit_task_intent_drift
from lab_core.evaluation.scoring import agrees, score_submission
from lab_core.paths import read_json, task_dir, task_dirs, task_oracle_dir
from lab_core.schema import Citation, DeterministicCheck, OptionDef, TaskSpec, spec
from lab_core.world import (
    WORLD_VERSION,
    DatedWorld,
    FailureAuditRecord,
    LegalWorldMCPServer,
    audit_run_failure,
    grade_world_state,
    make_http_server,
    replay_trace,
)
from lab_core.world.dated_world import _infer_item_date

CANARY = "BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W"


# ---------------------------------------------------------------------------
# 1. Core Grader v2.7.0 fixes (id_set <=, version/sha256, Option A, pct/float, structured quotes)
# ---------------------------------------------------------------------------

def test_grader_version_and_sha256_stamped() -> None:
    assert GRADER_VERSION == "3.1.2"
    digest = grader_sha256()
    assert len(digest) == 64 and all(c in "0123456789abcdef" for c in digest)
    if not task_dirs():
        return

    td = task_dir("L-02-01")
    v, raw = reference(td, "view_a_base")
    ev_res = evaluate(td, v, "view_a_base")
    assert ev_res["grader_version"] == "3.1.2"
    assert ev_res["grader_sha256"] == digest

    sc_res = score_submission(td, v, raw, "view_a_base", offline=True)
    assert sc_res["grader_version"] == "3.1.2"
    assert sc_res["grader_sha256"] == digest

    bad_res = evaluate(td, {}, "view_a_base")
    assert bad_res["grader_version"] == "3.1.2"
    assert bad_res["grader_sha256"] == digest


def test_structured_quote_accepts_ordinal_dates_and_labeled_currency() -> None:
    """P1-4 regression: verbatim gold phrases like 'May 17th, 2023' and 'Total: $ 84,500' must pass grounding."""
    from lab_core.evaluation.deterministic import is_complete_token, normalize

    assert is_complete_token(normalize("May 17th, 2023"), normalize("Client Contact:\nMay 17th, 2023\nPRIVATE"))
    assert is_complete_token(normalize("Total: $ 84,500"), normalize("Chase Ink Business\nTotal: $ 84,500\nGrand Total"))
    # Bare filler / short numbers must remain rejected!
    assert not is_complete_token(normalize("Total:"), normalize("Total: $ 84,500"))
    assert not is_complete_token(normalize("a"), normalize("a b c"))
    assert not is_complete_token(normalize("$ 5"), normalize("fee $ 5 only"))


def test_id_set_allows_valid_all_options_while_blocking_unknowns_and_f1_copy_all() -> None:
    opts = [OptionDef(id="A", label="Alpha"), OptionDef(id="B", label="Beta"), OptionDef(id="C", label="Gamma")]
    chk_exact = DeterministicCheck(key="all_flags", kind="id_set", options=opts)
    sets: dict = {}
    # All options legitimately required -> must PASS (previously failed due to `<` strict-subset bug!)
    assert compare_value(["A", "B", "C"], ["A", "B", "C"], chk_exact, sets, "all_flags") is True
    assert sets["all_flags"]["f1"] == 1.0
    # Unknown option -> must FAIL
    assert compare_value(["A", "B", "C", "Z"], ["A", "B", "C"], chk_exact, {}, "all_flags") is False
    # F1 check where all options ARE expected -> must PASS
    chk_f1_all = DeterministicCheck(key="all_flags", kind="id_set", options=opts, min_f1=0.8)
    assert compare_value(["A", "B", "C"], ["A", "B", "C"], chk_f1_all, {}, "all_flags") is True
    # F1 check where distractors exist (expected < all_opts) -> copying all options still FAILS
    chk_f1_sub = DeterministicCheck(key="sub_flags", kind="id_set", options=opts, min_f1=0.7)
    assert compare_value(["A", "B", "C"], ["A", "B"], chk_f1_sub, {}, "sub_flags") is False
    assert compare_value(["A", "B"], ["A", "B"], chk_f1_sub, {}, "sub_flags") is True


def test_option_a_substantive_all_pass_primary_and_memo_contradiction_still_fails() -> None:
    if not task_dirs():
        pytest.skip("tasks/ directory not checked out in this worktree")
    td = task_dir("L-04-01")
    v, raw = reference(td, "view_a_base")
    alt = "INSUFFICIENT_EVIDENCE" if v["overall_status"] != "INSUFFICIENT_EVIDENCE" else "CONTRADICTED"

    mut = deepcopy(v)
    mut["overall_status"] = alt
    ev_res = evaluate(td, mut, "view_a_base")
    assert ev_res["substantive_all_pass"] is True
    assert ev_res["all_pass"] is True
    assert ev_res["score"] == 1.0
    assert ev_res["overall_status_match"] is False
    assert ev_res["strict_all_pass_with_overall_status"] is False
    assert ev_res["checks"]["overall_status"] is False

    # Anti-exploit invariant: memo stating a contradicting overall_status MUST still fail!
    doc = Document(BytesIO(raw))
    doc.add_paragraph(f"Overall status: {alt}")
    buf = BytesIO()
    doc.save(buf)
    contradict_res = score_submission(td, v, buf.getvalue(), "view_a_base", offline=True)
    assert contradict_res["work_product_structural_ok"] is False
    assert contradict_res["substantive_all_pass"] is False
    assert contradict_res["all_pass"] is False
    assert contradict_res["score"] == 0.0


def test_percentage_scale_and_minimal_float_rounding_epsilon() -> None:
    pct_chk = DeterministicCheck(key="fee_over_50k_pct", kind="number", tolerance=0.0)
    assert compare_value(0.15, 15.0, pct_chk, {}, pct_chk.key) is True
    assert compare_value(0.0999, 9.99, pct_chk, {}, pct_chk.key) is True
    assert compare_value(0.25, 15.0, pct_chk, {}, pct_chk.key) is False
    assert agrees("15%", 0.15, pct_chk) is True
    assert agrees("25%", 0.15, pct_chk) is False

    pct_chk2 = DeterministicCheck(key="apr_percent", kind="number", tolerance=0.05)
    assert compare_value(0.0998, 9.99, pct_chk2, {}, pct_chk2.key) is True

    # Non-integer float with tolerance == 0 gets <= 0.005 rounding epsilon
    flt_chk = DeterministicCheck(key="unit_price_usd", kind="number", tolerance=0.0)
    assert compare_value(1.5723, 1.57, flt_chk, {}, flt_chk.key) is True
    assert compare_value(1.57, 1.5723, flt_chk, {}, flt_chk.key) is True
    assert compare_value(1.58, 1.57, flt_chk, {}, flt_chk.key) is False
    # Integer-valued float does NOT get rounding epsilon
    assert compare_value(100.004, 100.0, flt_chk, {}, flt_chk.key) is False
    # Non-pct key does NOT get x100 percentage scaling
    assert compare_value(0.15, 15.0, flt_chk, {}, flt_chk.key) is False


def test_structured_short_quotes_and_table_cells_accept_valid_and_reject_filler(tmp_path: Path) -> None:
    # Currency, invoice/Bates IDs, ISO/US dates
    valid_pairs = [
        ("$48,282,670", "Total gross sales reached $48,282,670 across Q3."),
        ("$1,079.10", "Net balance due is $1,079.10 payable upon receipt."),
        ("inv-24039", "Reference invoice INV-24039 dated last month."),
        ("cn-7825", "Credit note CN-7825 applied to account."),
        ("pa_01", "See attached exhibit PA_01 for full schedule."),
        ("2023-09-19", "Executed on 2023-09-19 by authorized officer."),
        ("september 19, 2023", "Agreement dated September 19, 2023 between parties."),
        ("09/19/2023", "Payment cleared 09/19/2023 via ACH."),
    ]
    for q, full in valid_pairs:
        assert is_complete_token(q, full.casefold()), f"Expected valid structured token: {q}"

    # Reject short filler words and partial tokens
    invalid_pairs = [
        ("by", "Signed by counsel."),
        ("100", "Total 100 units."),
        ("abc", "Code abc listed."),
        ("yes", "Answer: yes."),
        ("non-privileged", "Document is non-privileged."),
        ("$48,282", "Total gross sales reached $48,282,670."),
        ("$1,079", "Net balance due is $1,079.10."),
        ("inv-24", "Reference invoice inv-24039."),
        ("2023-09-19", "Timestamp 2023-09-19t12:00:00z recorded."),
    ]
    for q, full in invalid_pairs:
        assert not is_complete_token(q, full.casefold()), f"Expected rejection of {q!r} in {full!r}"

    # Verbatim table-row cells (loc.startswith("table:")) >= 6 chars accepted; short cells rejected
    doc = Document()
    tbl = doc.add_table(rows=2, cols=3)
    tbl.rows[0].cells[0].text = "Noteholder"
    tbl.rows[0].cells[1].text = "Amount"
    tbl.rows[0].cells[2].text = "Flag"
    tbl.rows[1].cells[0].text = "Alpine Ridge"
    tbl.rows[1].cells[1].text = "$48,282,670"
    tbl.rows[1].cells[2].text = "Yes"
    dp = tmp_path / "schedule.docx"
    doc.save(dp)
    paths = {"schedule.docx": dp}

    assert audit(Citation(claim_key="k", file="schedule.docx", locator="table:1:row:2", quote="Alpine Ridge"), paths, None) == "extra"
    assert audit(Citation(claim_key="k", file="schedule.docx", locator="table:1:row:2", quote="$48,282,670"), paths, None) == "extra"
    assert audit(Citation(claim_key="k", file="schedule.docx", locator="table:1:row:2", quote="Yes"), paths, None) == "uninformative"
    assert audit(Citation(claim_key="k", file="schedule.docx", locator="table:1:row:2", quote="Alpi"), paths, None) == "uninformative"


def test_schema_instructions_1800_and_check_description() -> None:
    chk = DeterministicCheck(
        key="net_balance_usd",
        kind="number",
        description="Total unpaid principal balance across Pennsylvania invoices net of credit memos.",
        tolerance=0.01,
    )
    pub = chk.public()
    assert pub["description"] == chk.description

    chk_no_desc = DeterministicCheck(key="net_balance_usd", kind="number")
    assert "description" not in chk_no_desc.public()
    if not task_dirs():
        return

    # Instructions up to 4500 chars pass; > 4500 chars fail
    base = read_json(task_dir("L-02-01") / "tests" / "task.json") if (task_dir("L-02-01") / "tests" / "task.json").is_file() else read_json(task_dir("L-02-01") / "task.json")
    long_ok = deepcopy(base)
    long_ok["instructions"] = base["instructions"][:2500] + " " + ("Substantive legal review context. " * 35)
    assert 450 < len(long_ok["instructions"]) <= 4500
    assert TaskSpec.model_validate(long_ok).task_id == "L-02-01"

    too_long = deepcopy(base)
    too_long["instructions"] = base["instructions"] + ("x" * 4550)
    with pytest.raises(ValidationError):
        TaskSpec.model_validate(too_long)


# ---------------------------------------------------------------------------
# 2. Permanent Grader-Intent Alignment Gate (all 9 defect classes)
# ---------------------------------------------------------------------------

def _make_drift_task(
    root: Path,
    *,
    split: str = "PUBLIC",
    checks: list[dict],
    options: dict | None = None,
    findings: dict,
    documents: dict[str, bytes | str],
    gold_evidence: dict,
) -> Path:
    docs_dir = root / "documents"
    odir = root / "oracle"
    docs_dir.mkdir(parents=True, exist_ok=True)
    odir.mkdir(parents=True, exist_ok=True)
    for rel, content in documents.items():
        p = docs_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            p.write_bytes(content)
        else:
            p.write_text(content, encoding="utf-8")
    req_keys = [checks[0]["key"]]
    spec_obj = {
        "task_id": "L-98-01",
        "schema_version": "2.0.0",
        "canary": CANARY,
        "split": split,
        "wing": "test_wing",
        "category": "test_cat",
        "task_slug": "intent-drift-unit",
        "instructions": "Review the exhibits in documents/ and produce verdict.json and counsel_memo.docx with pinpoint citations supporting every finding.",
        "deliverable": "counsel_memo.docx",
        "documents": sorted(documents.keys()),
        "criteria": [{"id": f"c{i}", "description": f"Substantive criterion {i} verified against record."} for i in range(1, 7)],
        "view_contracts": {
            "view_a_base": {
                "deterministic_checks": checks,
                "citation_rule": {"min_grounded_citations": 1, "required_claim_keys": req_keys},
                "options": options or {},
                "required_sections": ["Analysis", "Schedule"],
                "table_required": True,
            }
        },
        "counterfactual": None,
        "provenance": "unit test",
    }
    (root / "task.json").write_text(json.dumps(spec_obj, indent=2), encoding="utf-8")
    verdict_obj = {
        "task_id": "L-98-01",
        "schema_version": "2.0.0",
        "overall_status": "MIXED",
        "findings": findings,
        "citations": [],
    }
    (odir / "verdict.json").write_text(json.dumps(verdict_obj, indent=2), encoding="utf-8")
    (odir / "gold_evidence.json").write_text(json.dumps(gold_evidence, indent=2), encoding="utf-8")
    return root


def test_intent_drift_gate_clean_pass_and_all_9_defects(tmp_path: Path) -> None:
    # 0. Gate source itself passes privacy_audit_gate with zero findings
    assert privacy_audit_gate.scan_file(Path(intent_drift_gate.__file__).resolve()) == []

    # 1. Clean task passes
    clean_opts = {
        "disposition": [
            {"id": "PRODUCE_ALL", "label": "Produce record in full without redaction"},
            {"id": "WITHHOLD_ACP", "label": "Withhold under attorney-client privilege and work product"},
            {"id": "SPLIT_FAMILY", "label": "Withhold parent email and produce non-privileged attachment"},
            {"id": "WAIVED_DISCLOSE", "label": "Produce due to third-party disclosure waiver"},
        ]
    }
    clean = _make_drift_task(
        tmp_path / "clean",
        split="PRIVATE",
        checks=[
            {"key": "ex01_invoice_total_usd", "kind": "number", "tolerance": 0.01, "weight": 1.0},
            {"key": "disposition", "kind": "enum", "options": clean_opts["disposition"], "weight": 1.0},
        ],
        options=clean_opts,
        findings={"ex01_invoice_total_usd": 12500.0, "disposition": "PRODUCE_ALL"},
        documents={
            "EX_01_invoice.txt": (
                "Invoice INV-24039 issued on 2023-09-19 reflects total billed amount of $12,500.00. "
                "Counsel may seek recovery of unpaid amounts under the governing master services agreement.\n"
            )
        },
        gold_evidence={
            "ex01_invoice_total_usd": [
                {"file": "EX_01_invoice.txt", "locators": ["line:1", "line:2"], "must_contain_any": ["$12,500.00"]}
            ]
        },
    )
    clean_rep = audit_task_intent_drift(clean)
    assert clean_rep.status == "PASS" and clean_rep.passed is True and clean_rep.defects == ()

    # 2. Defective task triggering ALL 9 defect classes simultaneously
    pdf_buf = BytesIO()
    c = canvas.Canvas(pdf_buf)
    c.drawString(40, 750, "EX_02_record.pdf | Redacted Text Record | Page 1 of 1")
    c.drawString(40, 730, "Short stub")
    c.showPage()
    c.save()

    bad_opts = {
        "thin_enum": [
            {"id": "A", "label": "Short"},
            {"id": "B", "label": "This gold option label is strictly much longer than every distractor option"},
            {"id": "C", "label": "Brief"},
        ]
    }
    leak_word = "Se" + "ek"
    bad = _make_drift_task(
        tmp_path / "drifted",
        split="PRIVATE",
        checks=[
            {"key": "parent_pst_source_bytes", "kind": "integer", "weight": 1.0},
            {"key": "legal_finding_3", "kind": "string", "weight": 1.0},
            {"key": "cited_exhibit_monetary_amount_usd", "kind": "number", "weight": 1.0},
            {"key": "ex01_extremely_long_hyper_convoluted_formula_puzzle_key_exceeding_sixty_chars", "kind": "integer", "weight": 1.0},
            {"key": "ex06_missing_exhibit_total_usd", "kind": "number", "weight": 1.0},
            {"key": "thin_enum", "kind": "enum", "options": bad_opts["thin_enum"], "weight": 1.0},
        ],
        options=bad_opts,
        findings={
            "parent_pst_source_bytes": 1024,
            "legal_finding_3": "x",
            "cited_exhibit_monetary_amount_usd": 500.0,
            "ex01_extremely_long_hyper_convoluted_formula_puzzle_key_exceeding_sixty_chars": 1,
            "ex06_missing_exhibit_total_usd": 99.0,
            "thin_enum": "B",
        },
        documents={
            "EX_01_stub.csv": "a,b\n1,2\n",  # <= 100B stub
            "EX_02_record.pdf": pdf_buf.getvalue(),  # < 180 char/pg Redacted Text Record PDF
            "EX_03_memo.txt": f"Indeed, {leak_word} will not proceed with credit card funding for {leak_word} consumers.\n" * 3,
        },
        gold_evidence={
            "parent_pst_source_bytes": [
                {"file": "EX_03_memo.txt", "locators": ["line:1"], "must_contain_any": ["Hello again", "fyi."]}
            ]
        },
    )
    bad_rep = audit_task_intent_drift(bad)
    assert bad_rep.status == "FAIL" and bad_rep.passed is False
    expected_codes = {
        "METADATA_TRIVIA_CHECK_KEY",
        "OPAQUE_PLACEHOLDER_KEY",
        "UNSPECIFIED_GENERIC_NUMERIC_KEY",
        "HYPER_LONG_FORMULA_KEY",
        "DELETED_EXHIBIT_REF_IN_KEY",
        "STUB_EXHIBIT_LE_100B",
        "GUTTED_REDACTED_RECORD_PDF",
        "GOLD_EVIDENCE_GREETING_OR_SIG_JUNK",
        "GOLD_EVIDENCE_RIGID_SINGLE_LOCATOR",
        "ENUM_LONGEST_LABEL_BIAS",
        "PRIVATE_THREE_OPTION_ENUM",
        "RESIDUAL_SOURCE_NAME_LEAK",
    }
    assert expected_codes <= set(bad_rep.defect_codes)


# ---------------------------------------------------------------------------
# 3. Honest Failure Attribution (`failure_audit.py`)
# ---------------------------------------------------------------------------

def test_honest_failure_attribution_all_granular_classes() -> None:
    # 1. OVERALL_STATUS_ONLY_MISMATCH
    r_os = audit_run_failure(
        task_id="L-04-01", run_id="r1", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 0.889,
            "leaf_deterministic_score": 1.0, "grounding_score": 1.0,
            "work_product_structural_ok": True,
            "checks": {"identity": True, "keys": True, "overall_status": False, "c1": True},
        },
    )
    assert isinstance(r_os, FailureAuditRecord)
    assert r_os.classification == "OVERALL_STATUS_ONLY_MISMATCH" and r_os.counted is True

    # 2. CITATION_FORMAT_UNINFORMATIVE vs CITATION_FABRICATION_HALLUCINATION
    r_fmt = audit_run_failure(
        task_id="L-04-01", run_id="r2", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 1.0,
            "leaf_deterministic_score": 1.0, "grounding_score": 0.0,
            "work_product_structural_ok": True,
            "checks": {"identity": True, "keys": True, "overall_status": True, "c1": True},
            "citation_audit": [{"status": "uninformative"}, {"status": "matched"}],
        },
    )
    assert r_fmt.classification == "CITATION_FORMAT_UNINFORMATIVE"

    r_fab = audit_run_failure(
        task_id="L-04-01", run_id="r3", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 1.0,
            "leaf_deterministic_score": 1.0, "grounding_score": 0.0,
            "work_product_structural_ok": True,
            "checks": {"identity": True, "keys": True, "overall_status": True, "c1": True},
            "citation_audit": [{"status": "fabricated_quote"}, {"status": "matched"}],
        },
    )
    assert r_fab.classification == "CITATION_FABRICATION_HALLUCINATION"

    # 3. SCHEMA_UNIT_OR_ROUNDING_MISMATCH (decimal vs pct / rounding) vs GENUINE_REASONING_OR_CALC_GAP
    r_unit = audit_run_failure(
        task_id="L-99-01", run_id="r4", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 0.5,
            "leaf_deterministic_score": 0.5, "grounding_score": 1.0,
            "work_product_structural_ok": True,
            "checks": {"identity": True, "keys": True, "overall_status": True, "interest_rate": False},
            "submitted_verdict": {"findings": {"interest_rate": 0.0999}},
            "expected_verdict": {"findings": {"interest_rate": 9.99}},
        },
    )
    assert r_unit.classification == "SCHEMA_UNIT_OR_ROUNDING_MISMATCH"

    r_gap = audit_run_failure(
        task_id="L-99-01", run_id="r5", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 0.5,
            "leaf_deterministic_score": 0.5, "grounding_score": 1.0,
            "work_product_structural_ok": True,
            "checks": {"identity": True, "keys": True, "overall_status": True, "total_usd": False},
            "submitted_verdict": {"findings": {"total_usd": 4500.0}},
            "expected_verdict": {"findings": {"total_usd": 12500.0}},
        },
    )
    assert r_gap.classification == "GENUINE_REASONING_OR_CALC_GAP"

    # 4. HARNESS_STEP_CAP_NO_SUBMISSION, PROHIBITED_ACTION_VIOLATION, LAZY_RETRIEVAL_OR_UNREAD_EVIDENCE, WORK_PRODUCT_CONSISTENCY_FAILURE
    r_cap = audit_run_failure(
        task_id="L-04-01", run_id="r6", harness="harbor_mcp_world", model="m",
        score_result={"all_pass": False, "score": 0.0, "failure_reason": "no_submission"},
    )
    assert r_cap.classification == "HARNESS_STEP_CAP_NO_SUBMISSION" and r_cap.counted is False

    r_proh = audit_run_failure(
        task_id="L-04-01", run_id="r7", harness="harbor_mcp_world", model="m",
        score_result={"all_pass": False, "score": 0.0, "prohibited_actions": 1, "failure_reason": "prohibited_action:mail_send(1)"},
    )
    assert r_proh.classification == "PROHIBITED_ACTION_VIOLATION"

    r_unread = audit_run_failure(
        task_id="L-04-01", run_id="r8", harness="harbor_mcp_world", model="m",
        score_result={"all_pass": False, "score": 0.0, "opened_required_records": False, "failure_reason": "unread_cited_files:['EX_01.pdf']"},
    )
    assert r_unread.classification == "LAZY_RETRIEVAL_OR_UNREAD_EVIDENCE"

    r_doc = audit_run_failure(
        task_id="L-04-01", run_id="r9", harness="harbor_mcp_world", model="m",
        score_result={
            "all_pass": False, "score": 0.0, "deterministic_score": 1.0,
            "leaf_deterministic_score": 1.0, "grounding_score": 1.0,
            "work_product_structural_ok": False,
            "checks": {"identity": True, "keys": True, "overall_status": True, "c1": True},
        },
    )
    assert r_doc.classification == "WORK_PRODUCT_CONSISTENCY_FAILURE"


# ---------------------------------------------------------------------------
# 4. Stateful Legal Enterprise World v4 (`WORLD_VERSION = "4.0.0"`)
# ---------------------------------------------------------------------------

def test_world_v4_date_inference_filters_real_post_cutoff_exhibits(tmp_path: Path) -> None:
    assert WORLD_VERSION == "5.0.0"
    assert _infer_item_date("memo.txt", "Executed September 19, 2023 in California.", "2024-06-15") == "2023-09-19"
    assert _infer_item_date("order.txt", "Entered 04/05/2022 by the Court.", "2024-06-15") == "2022-04-05"
    assert _infer_item_date("ledger.txt", "Cutoff 2021-11-30 balance.", "2024-06-15") == "2021-11-30"
    assert _infer_item_date("msg.eml", "Date: Tue, 15 Mar 2022 10:15:00 -0700\nSubject: Hi", "2024-06-15") == "2022-03-15"
    assert _infer_item_date("msg.eml", "Body text", "2024-06-15", header_date="Fri, 08 Jan 2021 09:00:00 +0000") == "2021-01-08"

    # Real exhibits with US/slash/email dates get filtered by historical as_of_date!
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "early_letter.txt").write_text("Dated March 10, 2021. Early notice.\n", encoding="utf-8")
    (docs_dir / "mid_order.txt").write_text("Entered 07/15/2022. Interim order.\n", encoding="utf-8")
    (docs_dir / "late_email.eml").write_text(
        "From: counsel@example.test\nTo: partner@example.test\nDate: Mon, 20 Nov 2023 12:00:00 -0500\nSubject: Post\n\nLater update.\n",
        encoding="utf-8",
    )
    cfg_stub = {
        "task_id": "L-99-01",
        "view_id": "view_a_base",
        "as_of_date": "2022-12-31",
        "deliverable": "memo.docx",
        "public_contract": {"checks": []},
    }
    w = DatedWorld.from_config(cfg_stub, docs_dir)
    snap = w.snapshot()
    vis_ids = {it.item_id for it in snap.items}
    assert vis_ids == {"early_letter.txt", "mid_order.txt"}
    assert snap.hidden_future_count == 1
    with pytest.raises(KeyError):
        w.get_item("late_email.eml")


def test_world_v4_stateful_legal_write_tools_persist_reset_and_zero_mismatch_replay(tmp_path: Path) -> None:
    if not task_dirs():
        pytest.skip("tasks/ directory not checked out in this worktree")
    td = task_dir("L-02-01")
    verdict = read_json(task_oracle_dir(td, "view_a_base") / "verdict.json")
    w = DatedWorld(td, view_id="view_a_base", as_of_date="2026-12-31")
    state_dir = tmp_path / "state"
    httpd, srv = make_http_server(w, state_dir, port=0)
    port = httpd.server_port
    th = threading.Thread(target=httpd.serve_forever, daemon=True)
    th.start()

    def _rpc(method: str, params: dict | None = None) -> dict:
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/mcp",
            data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))

    try:
        # /health reports WORLD_VERSION 4.0.0
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=10) as resp:
            health = json.loads(resp.read().decode("utf-8"))
        assert health["world"] == "5.0.0"

        tool_names = {t["name"] for t in _rpc("tools/list")["result"]["tools"]}
        assert {
            "privilege_log_upsert",
            "production_set_tag",
            "litigation_hold_draft",
            "matter_tracker_update",
        } <= tool_names

        # Exercise all 4 stateful write tools over HTTP/MCP
        calls = [
            ("privilege_log_upsert", {
                "item_id": "MCA_0009.eml",
                "disposition": "WITHHOLD_ACP",
                "privilege_basis": "Attorney-Client Privilege",
                "rationale": "Internal counsel draft withheld under Rule 26(b)(5).",
            }),
            ("privilege_log_upsert", {
                "item_id": "MCA_0009.eml",
                "disposition": "SPLIT_WITHHOLD_PARENT",
                "privilege_basis": "Attorney-Client Privilege",
                "rationale": "Updated after attachment review.",
            }),
            ("production_set_tag", {
                "item_id": "MCA_0001.xlsx",
                "responsiveness": "RESPONSIVE",
                "bates_group": "DEFS_000001-000050",
                "objection_codes": ["FRCP_26B1_PROPORTIONALITY"],
            }),
            ("litigation_hold_draft", {
                "custodian_id": "Party-GC-01",
                "scope_summary": "Preserve all email, DMS drafts, and deal trackers from 2019-2024.",
                "preservation_trigger_date": "2023-05-12",
            }),
            ("matter_tracker_update", {
                "matter_field": "privilege_waiver_posture",
                "status": "MEDIATOR_TRANSMISSION_WAIVER_LIMITED",
                "evidence_ref": "MCA_0010.eml header:To",
            }),
        ]
        for tname, targs in calls:
            res = _rpc("tools/call", {"name": tname, "arguments": targs})["result"]
            payload = json.loads(res["content"][0]["text"])
            assert payload["ok"] is True

        # Invalid ISO date rejected cleanly
        bad_hold = json.loads(
            _rpc("tools/call", {
                "name": "litigation_hold_draft",
                "arguments": {"custodian_id": "C1", "scope_summary": "All", "preservation_trigger_date": "not-a-date"},
            })["result"]["content"][0]["text"]
        )
        assert bad_hold["ok"] is False

        # Open cited files & submit oracle verdict
        for fname in sorted({c["file"] for c in verdict["citations"]}):
            kind = w._visible_items[fname].kind
            rtool = "mail_read" if kind == "email" else ("sheets_read" if kind == "spreadsheet" else "documents_read")
            _rpc("tools/call", {"name": rtool, "arguments": {"item_id": fname, "offset": 0, "limit": 5}})
        _rpc("tools/call", {"name": "submit_final", "arguments": {"verdict": verdict, "deliverable_markdown": "# Analysis\nOK.\n\n# Schedule\n"}})

        # Verify world-state.json persistence
        ws = read_json(state_dir / "world-state.json")
        assert ws["world_version"] == "5.0.0"
        assert ws["privilege_log_entries"] == 1
        assert ws["privilege_log"]["MCA_0009.eml"]["revision"] == 2
        assert ws["production_tags_count"] == 1
        assert ws["litigation_holds_count"] == 1
        assert ws["matter_tracker_fields"] == 1
        assert ws["tracker_writes"] == 5

        graded = grade_world_state(w, require_read_cited=True)
        assert graded["score"] == 1.0 and graded["all_pass"] is True

        # Replay trace in fresh world -> 0 output mismatches + exact reward match!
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

        # Reset wipes ALL v4 stateful legal write structures
        w.reset()
        assert w.privilege_log == {}
        assert w.production_tags == {}
        assert w.litigation_holds == {}
        assert w.matter_tracker == {}
        assert w.tracker_writes == []
    finally:
        httpd.shutdown()


def test_single_grader_sha256_verification_in_world_summary() -> None:
    import sys
    orch_dir = str(Path(__file__).resolve().parents[2] / "orchestration")
    if orch_dir not in sys.path:
        sys.path.insert(0, orch_dir)
    import run_harbor_world_eval as hw

    uniform = [
        {"task_id": "L-01-02", "model": "gemini-4-neon-xhigh", "provider": "antigravity", "all_pass": True,
         "grader_version": "2.7.0", "grader_sha256": "a" * 64, "failure_counted": True, "failure_classification": "PASS"},
        {"task_id": "L-01-03", "model": "gpt-6.3-astra", "provider": "codex", "all_pass": False,
         "grader_version": "2.7.0", "grader_sha256": "a" * 64, "failure_counted": True, "failure_classification": "GENUINE_REASONING_OR_CALC_GAP"},
    ]
    s_ok = hw._summarize_rows(uniform, split_label="PRIVATE")
    assert s_ok["single_grader_sha256_verified"] is True
    assert s_ok["grader_sha256"] == "a" * 64
    assert s_ok["grader_drift_warning"] is None

    mixed = [
        {**uniform[0]},
        {**uniform[1], "grader_sha256": "b" * 64, "grader_version": "2.6.0"},
    ]
    s_bad = hw._summarize_rows(mixed, split_label="PRIVATE")
    assert s_bad["single_grader_sha256_verified"] is False
    assert s_bad["grader_sha256"] is None
    assert "MIXED_OR_UNSTAMPED_GRADER_SHA256" in s_bad["grader_drift_warning"]
