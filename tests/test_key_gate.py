"""Tests for post-redaction answer-key gate (K2), rollout consensus hold (K3), and export hook."""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
from typing import Any
from zipfile import ZipFile

from openpyxl import Workbook
import pytest
from reportlab.pdfgen import canvas

from lab_core.evaluation.key_gate import (
    audit_task,
    check_task_key,
    evaluate_rollout_consensus,
    load_held_task_ids,
)

CANARY = "BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W"

NEVER_PASSED_TASKS = (
    "L-08-01",
    "L-12-01",
    "L-16-01",
    "L-25-01",
    "L-26-01",
    "L-34-01",
    "L-35-01",
    "L-40-01",
    "L-43-01",
    "L-49-01",
)

K3_UNANIMOUS_HOLDS = {
    "L-08-01": ("overall_status", "PROVEN", "MIXED"),
    "L-12-01": ("overall_status", "PROVEN", "MIXED"),
    "L-25-01": (
        "ex01_ex02_rows_2_105_business_name_coll_suffix_collected_no_due_equals_positive_invoice_zero_paid_minimum_same_day_payment_on_aggregate_after_exact_a_through_r_deduplication_rounded_up_to_cent",
        4326.36,
        1703.97,
    ),
    "L-35-01": (
        "pa_fee_tier_and_client_disaggregation.pa_distinct_unredacted_named_clients_count",
        4,
        2,
    ),
}

KNOWN_GOOD_TASKS = (
    "L-07-01",
    "L-09-01",
    "L-10-01",
    "L-17-01",
    "L-19-01",
    "L-20-01",
    "L-22-01",
    "L-24-01",
    "L-27-01",
    "L-28-01",
    "L-30-01",
    "L-31-01",
    "L-32-01",
    "L-33-01",
    "L-38-01",
    "L-39-01",
    "L-41-01",
    "L-42-01",
    "L-48-01",
    "L-50-01",
)


def _find_public_tasks_dir() -> Path | None:
    env_dir = os.getenv("LEGAL_ESTATE_PUBLIC_TASKS_DIR")
    if env_dir:
        p = Path(env_dir)
        if p.is_dir():
            return p
    # Relative search up from monorepo/legal-estate/benchmark/tests/ to sibling data/public-repo/tasks
    here = Path(__file__).resolve()
    for parent in here.parents:
        cand = parent / "data" / "public-repo" / "tasks"
        if (cand / "L-08-01" / "tests" / "task.json").is_file():
            return cand
    return None


PUBLIC_TASKS_DIR = _find_public_tasks_dir()


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _make_pdf(path: Path, pages: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(path))
    for lines in pages:
        y = 750
        for ln in lines:
            c.drawString(50, y, ln)
            y -= 16
        c.showPage()
    c.save()


def _make_pptx(path: Path, slides: list[list[list[str]]]) -> None:
    """Write a minimal OOXML .pptx file containing one table per slide."""
    path.parent.mkdir(parents=True, exist_ok=True)
    a_ns = "http://schemas.openxmlformats.org/drawingml/2006/main"
    p_ns = "http://schemas.openxmlformats.org/presentationml/2006/main"
    with ZipFile(path, "w") as z:
        for idx, rows in enumerate(slides, 1):
            tr_xml = []
            for row in rows:
                tc_xml = "".join(
                    f"<a:tc><a:txBody><a:p><a:r><a:t>{cell}</a:t></a:r></a:p></a:txBody></a:tc>"
                    for cell in row
                )
                tr_xml.append(f"<a:tr>{tc_xml}</a:tr>")
            slide_xml = (
                f'<p:sld xmlns:p="{p_ns}" xmlns:a="{a_ns}">'
                f'<p:cSld><p:spTree><a:tbl>{"".join(tr_xml)}</a:tbl></p:spTree></p:cSld>'
                f"</p:sld>"
            )
            z.writestr(f"ppt/slides/slide{idx}.xml", slide_xml)


def _make_task_fixture(
    root: Path,
    *,
    harbor: bool = False,
    task_id: str = "L-99-01",
    documents: dict[str, bytes | str] | None = None,
    checks: list[dict[str, Any]] | None = None,
    options: dict[str, list[dict[str, str]]] | None = None,
    findings: dict[str, Any] | None = None,
    overall_status: str = "MIXED",
    citations: list[dict[str, str]] | None = None,
    gold_evidence: dict[str, list[dict[str, Any]]] | None = None,
    instruction_text: str | None = None,
) -> Path:
    docs_dir = (root / "environment" / "documents") if harbor else (root / "documents")
    oracle_dir = (root / "tests" / "oracle") if harbor else (root / "oracle")
    spec_path = (root / "tests" / "task.json") if harbor else (root / "task.json")
    docs_dir.mkdir(parents=True, exist_ok=True)
    oracle_dir.mkdir(parents=True, exist_ok=True)

    docs = documents or {
        "EX_01_record.txt": "Signed invoice dated 2022-03-15 shows total billed USD 1250.00 and net payment USD 1000.00.\n"
    }
    doc_names: list[str] = []
    for rel, content in docs.items():
        p = docs_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            p.write_bytes(content)
        else:
            p.write_text(content, encoding="utf-8")
        doc_names.append(rel)

    det_checks = checks or [
        {"key": "ex01_invoice_date", "kind": "date", "weight": 1.0},
        {"key": "ex01_total_billed_usd", "kind": "number", "tolerance": 0.01, "weight": 1.0},
    ]
    req_keys = [c["key"] for c in det_checks[:1]]
    spec_obj = {
        "task_id": task_id,
        "schema_version": "2.0.0",
        "canary": CANARY,
        "split": "PUBLIC",
        "wing": "test_wing",
        "category": "test_cat",
        "task_slug": "test-task",
        "instructions": (
            "Review the exhibits in documents/, reconcile the invoice figures, and produce "
            "verdict.json and legal_memo.docx with pinpoint citations for every finding. "
            "Follow Ordered Precedence: reserve PROVEN only for clean one-sided claims with zero caveats."
        ),
        "deliverable": "legal_memo.docx",
        "documents": sorted(doc_names),
        "criteria": [
            {"id": f"c{i}", "description": f"Criterion number {i} verifies record support."}
            for i in range(1, 7)
        ],
        "view_contracts": {
            "view_a_base": {
                "deterministic_checks": det_checks,
                "citation_rule": {
                    "min_grounded_citations": 1,
                    "required_claim_keys": req_keys,
                },
                "options": options or {},
                "required_sections": ["Analysis", "Schedule"],
                "table_required": True,
            }
        },
        "counterfactual": None,
        "provenance": "synthetic unit test fixture",
    }
    _write_json(spec_path, spec_obj)

    verdict_obj = {
        "task_id": task_id,
        "schema_version": "2.0.0",
        "overall_status": overall_status,
        "findings": findings if findings is not None else {
            "ex01_invoice_date": "2022-03-15",
            "ex01_total_billed_usd": 1250.0,
        },
        "citations": citations if citations is not None else [
            {
                "claim_key": req_keys[0],
                "file": "EX_01_record.txt",
                "locator": "line:1",
                "quote": "Signed invoice dated 2022-03-15 shows total billed USD 1250.00",
            }
        ],
    }
    _write_json(oracle_dir / "verdict.json", verdict_obj)

    gold_obj = gold_evidence if gold_evidence is not None else {
        req_keys[0]: [
            {
                "file": "EX_01_record.txt",
                "locators": ["line:1"],
                "must_contain_any": ["2022-03-15", "1250.00"],
                "min_tokens": 2,
            }
        ]
    }
    _write_json(oracle_dir / "gold_evidence.json", gold_obj)

    if instruction_text is not None:
        (root / "instruction.md").write_text(instruction_text, encoding="utf-8")
    return root


# ----------------------------------------------------------------------
# Unit tests (self-contained, run in every CI environment)
# ----------------------------------------------------------------------

@pytest.mark.parametrize("harbor", [False, True])
def test_clean_task_passes_k2_vault_and_harbor_layouts(tmp_path: Path, harbor: bool) -> None:
    tdir = _make_task_fixture(tmp_path / ("harbor_ok" if harbor else "vault_ok"), harbor=harbor)
    res = check_task_key(tdir)
    assert res.status == "PASS"
    assert res.ok is True
    assert res.hard_fail is False
    assert res.issues == []


def test_k2_fails_on_missing_cited_file_and_missing_exhibit(tmp_path: Path) -> None:
    # 1. Missing file cited by oracle verdict/gold
    t1 = _make_task_fixture(tmp_path / "missing_doc", harbor=True)
    (t1 / "environment" / "documents" / "EX_01_record.txt").unlink()
    r1 = check_task_key(t1)
    assert r1.status == "FAIL"
    codes1 = {i.code for i in r1.issues}
    assert "MISSING_DOCUMENT_IN_FOLDER" in codes1
    assert "MISSING_CITED_FILE" in codes1

    # 2. Graded check key references missing exhibit EX_04
    t2 = _make_task_fixture(
        tmp_path / "missing_ex_key",
        checks=[
            {"key": "ex01_invoice_date", "kind": "date", "weight": 1.0},
            {"key": "ex04_lifetime_interest_usd", "kind": "number", "weight": 1.0},
        ],
        findings={"ex01_invoice_date": "2022-03-15", "ex04_lifetime_interest_usd": 9902.66},
    )
    r2 = check_task_key(t2)
    assert r2.status == "FAIL"
    assert any(i.code == "MISSING_REFERENCED_EXHIBIT" and "EX_04" in i.file for i in r2.issues)


def test_k2_fails_on_broken_locator_and_quote_mismatch(tmp_path: Path) -> None:
    tdir = _make_task_fixture(
        tmp_path / "broken_quote",
        citations=[
            {
                "claim_key": "ex01_invoice_date",
                "file": "EX_01_record.txt",
                "locator": "line:1",
                "quote": "completely altered phrase no longer matching record",
            },
            {
                "claim_key": "ex01_invoice_date",
                "file": "EX_01_record.txt",
                "locator": "line:99",
                "quote": "missing line",
            },
        ],
    )
    res = check_task_key(tdir)
    assert res.status == "FAIL"
    codes = {i.code for i in res.issues}
    assert "CITATION_QUOTE_MISMATCH" in codes
    assert "BROKEN_CITATION_LOCATOR" in codes


def test_k2_fails_on_reanchored_redacted_quote_and_credentials(tmp_path: Path) -> None:
    opts = {
        "packet_defects": [
            {"id": "PLAINTEXT_PORTAL_CREDENTIALS_EXPOSED", "label": "Credentials exposed"},
            {"id": "MISSING_SIGNATURE", "label": "Missing signature"},
        ]
    }
    tdir = _make_task_fixture(
        tmp_path / "redacted_creds",
        documents={
            "EX_01_record.txt": "Portal login instructions:\nusername: [REDACTED-USERNAME]\npassword: [REDACTED-PASSWORD]\n"
        },
        checks=[
            {"key": "packet_defects", "kind": "id_set", "options": opts["packet_defects"], "weight": 1.0},
        ],
        options=opts,
        findings={"packet_defects": ["PLAINTEXT_PORTAL_CREDENTIALS_EXPOSED"]},
        citations=[
            {
                "claim_key": "packet_defects",
                "file": "EX_01_record.txt",
                "locator": "line:2",
                "quote": "username: [REDACTED-USERNAME]",
            }
        ],
        gold_evidence={
            "packet_defects": [
                {
                    "file": "EX_01_record.txt",
                    "locators": ["line:2", "line:3"],
                    "must_contain_any": [
                        "Original Company Portal",
                        "username: [REDACTED-USERNAME]",
                        "password: [REDACTED-PASSWORD]",
                    ],
                    "min_tokens": 2,
                }
            ]
        },
    )
    res = check_task_key(tdir)
    assert res.status == "FAIL"
    codes = {i.code for i in res.issues}
    assert "GOLD_REANCHORED_TO_REDACTED_TEXT" in codes
    assert "REDACTION_CONTRADICTS_CREDENTIAL_CLAIM" in codes


def test_k2_fails_on_wiped_pdf_page_and_destroyed_xlsx_filters(tmp_path: Path) -> None:
    # Wiped PDF page 3 + anonymized XLSX zips/URLs/headers
    tdir = tmp_path / "wiped_and_anon"
    docs_dir = tdir / "documents"
    docs_dir.mkdir(parents=True)

    _make_pdf(
        docs_dir / "EX_04_record.pdf",
        [
            ["EX_04_record.pdf | Redacted Text Record | Page 1 of 3", "Plan Date April 16, 2020"],
            ["EX_04_record.pdf | Redacted Text Record | Page 2 of 3", "Overview section text"],
            ["EX_04_record.pdf | Redacted Text Record | Page 3 of 3", "Funding Overview", "3"],
        ],
    )

    wb = Workbook()
    ws = wb.active
    ws.title = "Tracking"
    ws.append(["Date", "Party-693D", "Party-D171", "Zip", "Opportunity Link"])
    ws.append(["2023-08-07", 5, 3, "00000", "https://example.test/ref-u-abc123"])
    ws.append(["2023-08-08", 7, 4, "00000", "https://example.test/ref-u-def456"])
    wb.save(docs_dir / "EX_01_workbook.xlsx")

    _make_task_fixture(
        tdir,
        documents={
            "EX_04_record.pdf": (docs_dir / "EX_04_record.pdf").read_bytes(),
            "EX_01_workbook.xlsx": (docs_dir / "EX_01_workbook.xlsx").read_bytes(),
        },
        checks=[
            {"key": "ex04_page_three_total_usd", "kind": "integer", "weight": 1.0},
            {"key": "ex01_distinct_zips_count", "kind": "integer", "weight": 1.0},
            {"key": "ex01_url_mismatches_count", "kind": "integer", "weight": 1.0},
            {"key": "ex01_michael_daily_rows_sum", "kind": "integer", "weight": 1.0},
        ],
        findings={
            "ex04_page_three_total_usd": 36400,
            "ex01_distinct_zips_count": 8,
            "ex01_url_mismatches_count": 54,
            "ex01_michael_daily_rows_sum": 12,
        },
        citations=[
            {
                "claim_key": "ex04_page_three_total_usd",
                "file": "EX_04_record.pdf",
                "locator": "page:1",
                "quote": "Plan Date April 16, 2020",
            }
        ],
        gold_evidence={
            "ex04_page_three_total_usd": [
                {
                    "file": "EX_04_record.pdf",
                    "locators": ["page:1"],
                    "must_contain_any": ["April 16, 2020"],
                    "min_tokens": 2,
                }
            ]
        },
    )
    res = check_task_key(tdir)
    assert res.status == "FAIL"
    codes = {i.code for i in res.issues}
    assert "REDACTION_WIPED_PDF_PAGE" in codes
    assert "REDACTION_DESTROYED_ZIP_CODES" in codes
    assert "REDACTION_DESTROYED_URLS" in codes
    assert "REDACTION_DESTROYED_NAMED_FILTER" in codes


def test_k2_catches_unlisted_names_without_name_list_in_xlsx_and_pptx(tmp_path: Path) -> None:
    # 1. Arbitrary unlisted name on an anonymized XLSX header is caught without any name list
    t_xlsx = tmp_path / "unlisted_xlsx"
    docs_x = t_xlsx / "documents"
    docs_x.mkdir(parents=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Metrics"
    ws.append(["Date", "Party-10AA", "Party-20BB"])
    ws.append(["2023-08-07", 4, 6])
    wb.save(docs_x / "EX_01_workbook.xlsx")
    _make_task_fixture(
        t_xlsx,
        documents={"EX_01_workbook.xlsx": (docs_x / "EX_01_workbook.xlsx").read_bytes()},
        checks=[{"key": "ex01_priya_daily_rows_sum", "kind": "integer", "weight": 1.0}],
        findings={"ex01_priya_daily_rows_sum": 4},
        citations=[{"claim_key": "ex01_priya_daily_rows_sum", "file": "EX_01_workbook.xlsx", "locator": "sheet:Metrics!A1", "quote": "Date"}],
        gold_evidence={"ex01_priya_daily_rows_sum": [{"file": "EX_01_workbook.xlsx", "locators": ["sheet:Metrics!A1"], "must_contain_any": ["Date"], "min_tokens": 1}]},
    )
    res_x = check_task_key(t_xlsx)
    assert res_x.status == "FAIL"
    assert any(i.code == "REDACTION_DESTROYED_NAMED_FILTER" for i in res_x.issues)

    # 2. PPTX whose metric table was anonymized to Party-XXXX tokens is caught even when another slide leaks names
    t_pptx = tmp_path / "unlisted_pptx"
    docs_p = t_pptx / "documents"
    _make_pptx(
        docs_p / "EX_02_deck.pptx",
        [
            [["Overview", "Summary"]],
            [
                ["Negotiator", "Attempts", "Secondary Approvals", "CLI"],
                ["Party-11AA", "10", "7", "25000"],
                ["Party-22BB", "12", "8", "30000"],
                ["Party-33CC", "9", "6", "15000"],
            ],
            [
                ["Outlier", "Amara", "Kenji", "Tomasz"],
                ["Count", "1", "2", "0"],
            ],
        ],
    )
    pptx_bytes = (docs_p / "EX_02_deck.pptx").read_bytes()
    _make_task_fixture(
        t_pptx,
        documents={"EX_02_deck.pptx": pptx_bytes},
        checks=[
            {"key": "ex02_amara_kenji_cli_dollars_with_secondary_approvals_and_attempts", "kind": "number", "weight": 1.0},
        ],
        findings={"ex02_amara_kenji_cli_dollars_with_secondary_approvals_and_attempts": 55000},
        citations=[{"claim_key": "ex02_amara_kenji_cli_dollars_with_secondary_approvals_and_attempts", "file": "EX_02_deck.pptx", "locator": "slide:2:table:1:row:1", "quote": "Negotiator | Attempts | Secondary Approvals | CLI"}],
        gold_evidence={"ex02_amara_kenji_cli_dollars_with_secondary_approvals_and_attempts": [{"file": "EX_02_deck.pptx", "locators": ["slide:2:table:1:row:1"], "must_contain_any": ["Secondary Approvals"], "min_tokens": 2}]},
    )
    res_p = check_task_key(t_pptx)
    assert res_p.status == "FAIL"
    assert any(i.code == "REDACTION_DESTROYED_NAMED_FILTER" for i in res_p.issues)

    # 3. Clean generic aggregate check on the exact same anonymized PPTX still passes
    t_clean = tmp_path / "clean_pptx"
    _make_task_fixture(
        t_clean,
        documents={"EX_02_deck.pptx": pptx_bytes},
        checks=[{"key": "ex02_combined_secondary_approvals_attempts_sum", "kind": "integer", "weight": 1.0}],
        findings={"ex02_combined_secondary_approvals_attempts_sum": 31},
        citations=[{"claim_key": "ex02_combined_secondary_approvals_attempts_sum", "file": "EX_02_deck.pptx", "locator": "slide:2:table:1:row:1", "quote": "Negotiator | Attempts | Secondary Approvals | CLI"}],
        gold_evidence={"ex02_combined_secondary_approvals_attempts_sum": [{"file": "EX_02_deck.pptx", "locators": ["slide:2:table:1:row:1"], "must_contain_any": ["Secondary Approvals"], "min_tokens": 2}]},
    )
    res_clean = check_task_key(t_clean)
    assert res_clean.status == "PASS"


def test_k2_partially_missing_exhibit_elapsed_days_proved_vs_unproved(tmp_path: Path) -> None:
    # 1. Present exhibit EX_01 alone anchors both dates differing by 23 days -> PASS (no false alarm)
    t_ok = _make_task_fixture(
        tmp_path / "partial_ex_proved",
        documents={
            "EX_01_notice.txt": "Clerk stamp Sep 06 2018. Fee waiver denied on 08/14/18; motion voided.\n",
        },
        checks=[{"key": "ex01_ex02_fee_denial_to_motion_void_days", "kind": "integer", "weight": 1.0}],
        findings={"ex01_ex02_fee_denial_to_motion_void_days": 23},
        citations=[{"claim_key": "ex01_ex02_fee_denial_to_motion_void_days", "file": "EX_01_notice.txt", "locator": "line:1", "quote": "Clerk stamp Sep 06 2018. Fee waiver denied on 08/14/18"}],
        gold_evidence={
            "ex01_ex02_fee_denial_to_motion_void_days": [
                {"file": "EX_01_notice.txt", "locators": ["line:1"], "must_contain_any": ["08/14/18", "sep 06 2018"], "min_tokens": 2}
            ]
        },
    )
    res_ok = check_task_key(t_ok)
    assert res_ok.status == "PASS"
    assert res_ok.issues == []

    # 2. Present exhibit EX_01 only has one date (second date needed absent EX_02) -> CANT_TELL
    t_ct = _make_task_fixture(
        tmp_path / "partial_ex_unproved",
        documents={
            "EX_01_notice.txt": "Clerk stamp Sep 06 2018. Motion voided for unpaid filing fees.\n",
        },
        checks=[{"key": "ex01_ex02_fee_denial_to_motion_void_days", "kind": "integer", "weight": 1.0}],
        findings={"ex01_ex02_fee_denial_to_motion_void_days": 23},
        citations=[{"claim_key": "ex01_ex02_fee_denial_to_motion_void_days", "file": "EX_01_notice.txt", "locator": "line:1", "quote": "Clerk stamp Sep 06 2018. Motion voided for unpaid filing fees."}],
        gold_evidence={
            "ex01_ex02_fee_denial_to_motion_void_days": [
                {"file": "EX_01_notice.txt", "locators": ["line:1"], "must_contain_any": ["sep 06 2018"], "min_tokens": 2}
            ]
        },
    )
    res_ct = check_task_key(t_ct)
    assert res_ct.status == "CANT_TELL"
    assert any(i.code == "PARTIALLY_MISSING_REFERENCED_EXHIBIT" for i in res_ct.issues)


def test_k2_fails_on_unsupported_proven_label(tmp_path: Path) -> None:
    opts = {
        "compliance_posture": [
            {"id": "DEFICIENT_BOILERPLATE_AND_UNFILLED_PLACEHOLDERS", "label": "Deficient"},
            {"id": "COMPLIANT", "label": "Compliant"},
        ]
    }
    tdir = _make_task_fixture(
        tmp_path / "bad_proven",
        overall_status="PROVEN",
        checks=[
            {"key": "compliance_posture", "kind": "enum", "options": opts["compliance_posture"], "weight": 1.0}
        ],
        options=opts,
        findings={"compliance_posture": "DEFICIENT_BOILERPLATE_AND_UNFILLED_PLACEHOLDERS"},
    )
    res = check_task_key(tdir)
    assert res.status == "FAIL"
    assert any(i.code == "UNSUPPORTED_PROVEN_LABEL" for i in res.issues)


def test_k2_returns_cant_tell_for_outside_law_not_pass(tmp_path: Path) -> None:
    opts = {
        "frcp_33_verification_posture": [
            {"id": "DEFICIENT_MISSING_SWORN_CLIENT_VERIFICATION", "label": "Deficient"},
            {"id": "VERIFIED", "label": "Verified"},
        ]
    }
    tdir = _make_task_fixture(
        tmp_path / "outside_law",
        checks=[
            {"key": "ex01_invoice_date", "kind": "date", "weight": 1.0},
            {
                "key": "frcp_33_verification_posture",
                "kind": "enum",
                "options": opts["frcp_33_verification_posture"],
                "weight": 1.0,
            },
        ],
        options=opts,
        findings={
            "ex01_invoice_date": "2022-03-15",
            "frcp_33_verification_posture": "DEFICIENT_MISSING_SWORN_CLIENT_VERIFICATION",
        },
    )
    res = check_task_key(tdir)
    assert res.status == "CANT_TELL"
    assert not res.ok
    assert not res.hard_fail
    assert any(i.code == "NEEDS_OUTSIDE_LAW" and i.severity == "CANT_TELL" for i in res.issues)


def test_k3_consensus_holds_unanimous_disagreement_and_excludes_unfinished(tmp_path: Path) -> None:
    tdir = _make_task_fixture(tmp_path / "consensus_case", harbor=True, overall_status="PROVEN")

    def add_run(model: str, run_id: str, res_obj: dict[str, Any], sub_obj: dict[str, Any] | None) -> None:
        rdir = tdir / "rollouts" / model / run_id
        rdir.mkdir(parents=True, exist_ok=True)
        _write_json(rdir / "result.json", res_obj)
        if sub_obj is not None:
            _write_json(rdir / "submitted-answer.json", sub_obj)

    ok_res = {"outcome": "fail", "counted": True, "answer_submitted": True}
    mixed_sub = {
        "verdict": {
            "task_id": "L-99-01",
            "schema_version": "2.0.0",
            "overall_status": "MIXED",
            "findings": {"ex01_invoice_date": "2022-03-15", "ex01_total_billed_usd": 1250.0},
            "citations": [],
        }
    }
    # Three models with finished runs all agreeing on MIXED != PROVEN
    add_run("model-a", "run-001", ok_res, mixed_sub)
    add_run("model-a", "run-002", ok_res, mixed_sub)
    add_run("model-b", "run-001", ok_res, mixed_sub)
    add_run("model-c", "run-001", ok_res, mixed_sub)
    # Two unfinished runs that MUST be excluded (even though one has PROVEN in a stale submission)
    add_run(
        "model-b",
        "run-002",
        {"outcome": "excluded", "counted": False, "answer_submitted": False},
        {"verdict": {"overall_status": "PROVEN", "findings": {}}},
    )
    add_run(
        "model-d",
        "run-001",
        {"outcome": "timeout", "counted": True, "answer_submitted": False, "timeout": True},
        None,
    )

    c_res = evaluate_rollout_consensus(tdir)
    assert c_res.held is True
    assert c_res.models_with_finished_runs == 3
    assert c_res.finished_runs == 4
    assert c_res.excluded_runs == 2
    assert len(c_res.holds) == 1
    h = c_res.holds[0]
    assert h.item == "overall_status"
    assert h.key_value == "PROVEN"
    assert h.models_value == "MIXED"
    assert h.models_agreeing == 3
    assert h.runs_agreeing == 4

    # Adding a finished run that agrees with the key clears the unanimous hold
    proven_sub = {
        "verdict": {
            "task_id": "L-99-01",
            "schema_version": "2.0.0",
            "overall_status": "PROVEN",
            "findings": {"ex01_invoice_date": "2022-03-15", "ex01_total_billed_usd": 1250.0},
            "citations": [],
        }
    }
    add_run("model-c", "run-002", ok_res, proven_sub)
    c_res2 = evaluate_rollout_consensus(tdir)
    assert c_res2.held is False


def test_build_harbor_repo_hook_blocks_broken_and_held_tasks(tmp_path: Path) -> None:
    script_path = Path(__file__).resolve().parents[2] / "orchestration" / "build_harbor_repo.py"
    if not script_path.is_file():
        pytest.skip("orchestration/build_harbor_repo.py not present in standalone benchmark checkout")

    spec_mod = importlib.util.spec_from_file_location("build_harbor_repo", script_path)
    assert spec_mod and spec_mod.loader
    mod = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(mod)
    if not hasattr(mod, "verify_keys_before_export"):
        pytest.skip("orchestration/build_harbor_repo.py does not expose verify_keys_before_export in this checkout")

    clean_task = _make_task_fixture(tmp_path / "clean_t", task_id="L-91-01")
    broken_task = _make_task_fixture(
        tmp_path / "broken_t",
        task_id="L-92-01",
        checks=[
            {"key": "ex01_invoice_date", "kind": "date", "weight": 1.0},
            {"key": "ex06_missing_days", "kind": "integer", "weight": 1.0},
        ],
        findings={"ex01_invoice_date": "2022-03-15", "ex06_missing_days": 30},
    )

    assert mod.verify_keys_before_export([clean_task]) == []

    blocked_k2 = mod.verify_keys_before_export([clean_task, broken_task])
    assert len(blocked_k2) == 1
    assert blocked_k2[0]["task_id"] == "L-92-01"
    assert blocked_k2[0]["reason"] == "k2_fail"

    holds_file = tmp_path / "holds.json"
    _write_json(holds_file, {"held_task_ids": ["L-91-01"], "k3_holds": []})
    assert "L-91-01" in load_held_task_ids(holds_file)
    blocked_k3 = mod.verify_keys_before_export([clean_task], holds_path=holds_file)
    assert len(blocked_k3) == 1
    assert blocked_k3[0]["task_id"] == "L-91-01"
    assert blocked_k3[0]["reason"] == "k3_consensus_hold"

    # CANT_TELL tasks are blocked by default and allowed only when strict_cant_tell=False
    opts = {
        "frcp_33_verification_posture": [
            {"id": "DEFICIENT_MISSING_SWORN_CLIENT_VERIFICATION", "label": "Deficient"},
            {"id": "VERIFIED", "label": "Verified"},
        ]
    }
    cant_tell_task = _make_task_fixture(
        tmp_path / "cant_tell_t",
        task_id="L-93-01",
        checks=[
            {"key": "ex01_invoice_date", "kind": "date", "weight": 1.0},
            {"key": "frcp_33_verification_posture", "kind": "enum", "options": opts["frcp_33_verification_posture"], "weight": 1.0},
        ],
        options=opts,
        findings={
            "ex01_invoice_date": "2022-03-15",
            "frcp_33_verification_posture": "DEFICIENT_MISSING_SWORN_CLIENT_VERIFICATION",
        },
    )
    blocked_ct = mod.verify_keys_before_export([cant_tell_task])
    assert len(blocked_ct) == 1
    assert blocked_ct[0]["task_id"] == "L-93-01"
    assert blocked_ct[0]["reason"] == "k2_cant_tell"
    assert mod.verify_keys_before_export([cant_tell_task], strict_cant_tell=False) == []


# ----------------------------------------------------------------------
# Real 50-task Harbor corpus tests (run whenever data/public-repo/tasks exists)
# ----------------------------------------------------------------------

@pytest.mark.skipif(PUBLIC_TASKS_DIR is None, reason="Public 50-task Harbor corpus not available in this checkout")
@pytest.mark.parametrize("task_id", NEVER_PASSED_TASKS)
def test_real_corpus_ten_never_passed_tasks_caught(task_id: str) -> None:
    assert PUBLIC_TASKS_DIR is not None
    res = audit_task(PUBLIC_TASKS_DIR / task_id, include_rollouts=True)
    assert res["k2"]["status"] == "FAIL", f"{task_id} was not failed by K2: {res['k2']}"
    assert res["held"] is True

    if task_id in K3_UNANIMOUS_HOLDS:
        exp_item, exp_key, exp_models = K3_UNANIMOUS_HOLDS[task_id]
        k3 = res["k3"]
        assert k3["held"] is True
        matching = [h for h in k3["holds"] if h["item"] == exp_item]
        assert len(matching) == 1
        assert matching[0]["key_value"] == exp_key
        assert matching[0]["models_value"] == exp_models
        assert matching[0]["models_agreeing"] == 4


@pytest.mark.skipif(PUBLIC_TASKS_DIR is None, reason="Public 50-task Harbor corpus not available in this checkout")
def test_real_corpus_l37_caught_by_name_list_free_filter_check() -> None:
    assert PUBLIC_TASKS_DIR is not None
    res = audit_task(PUBLIC_TASKS_DIR / "L-37-01", include_rollouts=True)
    assert res["k2"]["status"] == "FAIL", f"L-37-01 was not failed by K2: {res['k2']}"
    assert any(i["code"] == "REDACTION_DESTROYED_NAMED_FILTER" for i in res["k2"]["issues"])
    assert res["held"] is True


@pytest.mark.skipif(PUBLIC_TASKS_DIR is None, reason="Public 50-task Harbor corpus not available in this checkout")
@pytest.mark.parametrize("task_id", KNOWN_GOOD_TASKS)
def test_real_corpus_known_good_tasks_not_flagged(task_id: str) -> None:
    assert PUBLIC_TASKS_DIR is not None
    res = audit_task(PUBLIC_TASKS_DIR / task_id, include_rollouts=True)
    assert res["k2"]["status"] == "PASS", f"Known-good task {task_id} flagged: {res['k2']['issues']}"
    assert res["k3"]["held"] is False
    assert res["held"] is False


@pytest.mark.skipif(PUBLIC_TASKS_DIR is None, reason="Public 50-task Harbor corpus not available in this checkout")
def test_real_corpus_k3_zero_false_alarms_on_passed_tasks() -> None:
    assert PUBLIC_TASKS_DIR is not None
    never = set(NEVER_PASSED_TASKS)
    false_alarms = []
    for tdir in sorted(PUBLIC_TASKS_DIR.glob("L-*-01")):
        if tdir.name in never:
            continue
        c_res = evaluate_rollout_consensus(tdir)
        if c_res.held:
            false_alarms.append((tdir.name, [h.to_dict() for h in c_res.holds]))
    assert false_alarms == [], f"K3 raised false alarms on passed tasks: {false_alarms}"
