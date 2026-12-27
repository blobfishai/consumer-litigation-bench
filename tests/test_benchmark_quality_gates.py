"""Permanent Harvey-parity benchmark quality & anti-reward-gaming CI gates."""
from __future__ import annotations

from collections import Counter
from io import BytesIO
import re
from zipfile import ZipFile
from docx import Document

from lab_core.paths import LAB_ROOT, read_json, task_dirs, task_oracle_dir
from lab_core.schema import spec
from lab_core.tools import docx_xml, pptx_inspect
from lab_core.tools.filesystem import evidence

METADATA_COUNT_KEY_RE = re.compile(
    r"(?i)(?:curated_exhibit_count|indexed_source_file|source_file_count|exhibit_count|indexed_.*_count)"
)
STUB_PDF_TITLE_RE = re.compile(r"^L-\d{2}-\d{2}\s+EX_\d{2}\s+(?:PDF|Word|Slide|OCR|Media)")


def _make_sample_docx_with_comment() -> bytes:
    buf = BytesIO()
    d = Document()
    d.add_paragraph("Section 4.2 Notice of Exclusive Control.")
    d.save(buf)
    raw = buf.getvalue()
    # Inject a valid Word commentRange + commentReference + word/comments.xml
    out = BytesIO()
    with ZipFile(BytesIO(raw), "r") as zin, ZipFile(out, "w") as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                xml = data.decode("utf-8")
                xml = xml.replace(
                    "<w:t>Section 4.2 Notice of Exclusive Control.</w:t>",
                    '<w:commentRangeStart w:id="1"/><w:t>Section 4.2 Notice of Exclusive Control.</w:t>'
                    '<w:commentRangeEnd w:id="1"/><w:r><w:commentReference w:id="1"/></w:r>',
                )
                data = xml.encode("utf-8")
            zout.writestr(item, data)
        zout.writestr(
            "word/comments.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:comments xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:comment w:id="1" w:author="Partner">'
            "<w:p><w:r><w:t>Delete Borrower consent precondition per playbook.</w:t></w:r></w:p>"
            "</w:comment></w:comments>",
        )
    return out.getvalue()


def _make_sample_pptx() -> bytes:
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        z.writestr(
            "ppt/slides/slide1.xml",
            '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            "<p:cSld><p:spTree><p:sp><p:txBody>"
            "<a:p><a:r><a:t>Q1 Compliance Briefing</a:t></a:r></a:p>"
            "<a:p><a:r><a:t>Margin erosion 350 bps across overlap markets.</a:t></a:r></a:p>"
            "</p:txBody></p:sp></p:spTree></p:cSld></p:sld>",
        )
    return buf.getvalue()


def test_docx_margin_comments_and_track_changes_extraction():
    raw = _make_sample_docx_with_comment()
    comments = docx_xml.read_docx_comments(raw)
    assert len(comments) == 1
    assert comments[0].author == "Partner"
    assert "Section 4.2" in (comments[0].passage or "")
    assert "Delete Borrower consent" in comments[0].text
    rendered = docx_xml.render_with_track_changes(raw, prefer_pandoc=False)
    assert "## Margin comments" in rendered
    assert "Delete Borrower consent" in rendered
    inspected = docx_xml.inspect(raw)
    assert "comment:1" in inspected


def test_pptx_native_slide_inspector():
    raw = _make_sample_pptx()
    sp = pptx_inspect.inspect(raw)
    assert "slide:1" in sp
    assert "Q1 Compliance Briefing" in sp["slide:1"]
    assert "350 bps" in sp["slide:1"]


def test_no_open_house_naming_in_benchmark_tasks_and_catalog():
    catalog = read_json(LAB_ROOT / "estate_catalog_public.json")
    bad_slugs = [r["task_id"] for r in catalog if "open-house" in r.get("task_slug", "").lower()]
    assert not bad_slugs, f"Found open-house slugs in catalog: {bad_slugs[:10]}"
    bad_dirs = [p.name for p in task_dirs() if "open-house" in p.name.lower()]
    assert not bad_dirs, f"Found open-house task directories: {bad_dirs[:10]}"


def test_no_synthetic_record_index_or_metadata_count_checks_or_option0_bias():
    enum_pos = Counter()
    all_first_tasks = 0
    enum_tasks = 0
    ex00_tasks = []
    meta_count_checks = []
    ex00_cits = []

    for td in task_dirs():
        cfg = spec(td)
        ev = evidence(td, "view_a_base")
        if "EX_00_RECORD_INDEX.csv" in ev:
            ex00_tasks.append(cfg.task_id)
        ov = read_json(task_oracle_dir(td, "view_a_base") / "verdict.json")
        for cit in ov.get("citations", []):
            if cit.get("file") == "EX_00_RECORD_INDEX.csv":
                ex00_cits.append(cfg.task_id)
        vc = cfg.view_contracts["view_a_base"]
        pos_list = []
        for c in vc.deterministic_checks:
            if METADATA_COUNT_KEY_RE.search(c.key):
                meta_count_checks.append(f"{cfg.task_id}:{c.key}")
            if c.kind == "enum":
                ids = [o.id for o in c.options]
                val = ov["findings"].get(c.key)
                if val in ids:
                    idx = ids.index(val)
                    enum_pos[idx] += 1
                    pos_list.append(idx)
        if pos_list:
            enum_tasks += 1
            if all(p == 0 for p in pos_list):
                all_first_tasks += 1

    assert not ex00_tasks, f"Synthetic EX_00_RECORD_INDEX.csv still present in {len(ex00_tasks)} tasks: {ex00_tasks[:5]}"
    assert not ex00_cits, f"Oracle citations still cite EX_00_RECORD_INDEX.csv in {len(ex00_cits)} tasks"
    assert not meta_count_checks, f"Trivial metadata-count checks found ({len(meta_count_checks)}): {meta_count_checks[:10]}"
    total_enums = sum(enum_pos.values())
    if total_enums > 0:
        opt0_rate = enum_pos[0] / total_enums
        assert opt0_rate <= 0.45, f"Severe options[0] bias: {enum_pos[0]}/{total_enums} ({opt0_rate:.1%})"
    if enum_tasks > 10:
        all_first_rate = all_first_tasks / enum_tasks
        assert all_first_rate <= 0.15, f"Too many tasks have all enums at options[0]: {all_first_tasks}/{enum_tasks} ({all_first_rate:.1%})"


def test_public_50_no_banned_keys_placeholders_or_zwsp():
    """Enforce zero banned synthetic keys, placeholder option IDs, or zero-width chars on Public 50."""
    banned = {"primary_cited_record_date", "evidentiary_posture_flags"}
    placeholder_re = re.compile(r"^(?:DISPOSITION|OPTION|FINDING|STATUS|ISSUE)_\d+$")
    zwsp_re = re.compile(r"[\u200b\u200c\u200d\ufeff]")
    bad: list[str] = []

    for td in task_dirs("PUBLIC"):
        cfg = spec(td)
        for view, vc in cfg.view_contracts.items():
            pending = list(vc.deterministic_checks)
            while pending:
                chk = pending.pop()
                if chk.key in banned:
                    bad.append(f"{cfg.task_id}/{view}:banned:{chk.key}")
                if zwsp_re.search(chk.key):
                    bad.append(f"{cfg.task_id}/{view}:zwsp:{chk.key!r}")
                for opt in chk.options:
                    if placeholder_re.match(opt.id):
                        bad.append(f"{cfg.task_id}/{view}:placeholder:{chk.key}:{opt.id}")
                    if zwsp_re.search(opt.id):
                        bad.append(f"{cfg.task_id}/{view}:zwsp_opt:{chk.key}:{opt.id!r}")
                pending.extend(chk.fields.values())

    assert not bad, f"Public 50 structural schema defects found: {bad}"


def test_public_50_remediated_specs_and_oracles_cannot_regress():
    """Guard all 20 audited Public 50 spec, redaction, and overall_status remediations against silent revert."""
    from lab_core.paths import task_dir

    expected_keys = {
        "L-17-01": "ex04_objection_ground_rule_slides_including_section_divider",
        "L-18-01": "postdated_lpoa_signed_dates",
        "L-40-01": "ex11_minus_ex10_max_funding_signed_diff_usd",
        "L-45-01": "ex06_peak_to_ex04_fte_headcount_decline",
    }
    for tid, key in expected_keys.items():
        cfg = spec(task_dir(tid))
        keys = {c.key for c in cfg.view_contracts["view_a_base"].deterministic_checks}
        assert key in keys, f"{tid} missing remediated key {key}"

    # Phantom / PII-erased checks must remain removed
    cfg8 = spec(task_dir("L-08-01"))
    assert "contractual_late_fee_usd" not in {c.key for c in cfg8.view_contracts["view_a_base"].deterministic_checks}
    cfg9 = spec(task_dir("L-09-01"))
    auth9 = next(c for c in cfg9.view_contracts["view_a_base"].deterministic_checks if c.key == "ex04_ex05_ex07_ex08_authority_reconciliation")
    assert "ex07_ex08_absolute_applicant_birth_date_gap_days" not in auth9.fields
    cfg10 = spec(task_dir("L-10-01"))
    assert "ex13_ex14_elapsed_minutes_from_credit_authorization_timestamp_to_questionnaire_timestamp" not in {
        c.key for c in cfg10.view_contracts["view_a_base"].deterministic_checks
    }
    cfg18 = spec(task_dir("L-18-01"))
    assert "ex05_ocr_disposition" not in {c.key for c in cfg18.view_contracts["view_a_base"].deterministic_checks}

    expected_os = {
        "L-08-01": "MIXED",
        "L-12-01": "MIXED",
        "L-17-01": "INSUFFICIENT_EVIDENCE",
        "L-22-01": "INSUFFICIENT_EVIDENCE",
        "L-26-01": "INSUFFICIENT_EVIDENCE",
        "L-31-01": "INSUFFICIENT_EVIDENCE",
        "L-32-01": "INSUFFICIENT_EVIDENCE",
        "L-41-01": "INSUFFICIENT_EVIDENCE",
        "L-47-01": "INSUFFICIENT_EVIDENCE",
        "L-49-01": "MIXED",
    }
    for tid, exp_os in expected_os.items():
        ov = read_json(task_oracle_dir(task_dir(tid), "view_a_base") / "verdict.json")
        assert ov["overall_status"] == exp_os, f"{tid} overall_status regressed to {ov['overall_status']} (expected {exp_os})"

    ov21 = read_json(task_oracle_dir(task_dir("L-21-01"), "view_a_base") / "verdict.json")
    assert "INCOMPLETE_REVIEW_LOG_CLIENT_FIELDS" not in ov21["findings"]["substantiated_compliance_and_record_deficiencies"]

    ov35 = read_json(task_oracle_dir(task_dir("L-35-01"), "view_a_base") / "verdict.json")
    assert "pa_distinct_unredacted_named_clients_count" not in ov35["findings"].get("pa_off_table_billing_and_contract_audit", {})
    assert ov35["findings"]["pa_off_table_billing_and_contract_audit"].get("pa_invoices_at_1199_rate_count") == 4

    for tid, needle in (
        ("L-03-01", "AUD*0.64"),
        ("L-06-01", "end-start+1"),
        ("L-29-01", "Earliest burst launch date"),
        ("L-34-01", "rows 19-361 pairings as unobserved"),
    ):
        assert needle in spec(task_dir(tid)).instructions, f"{tid} missing disambiguating instruction {needle!r}"


def test_csv_numeric_and_code_cells_pass_grounding_without_allowing_trivial_noise():
    from lab_core.evaluation.deterministic import audit
    from lab_core.paths import task_dir
    from lab_core.schema import Citation
    from lab_core.tools.filesystem import evidence

    paths = evidence(task_dir("L-30-01"), "view_a_base")
    targets = [{"file": "EX_01_structured.csv", "locators": ["row:10"], "min_tokens": 5, "must_contain_any": ["40800 | 42030"]}]
    # Exact 5-digit millisecond cell in row:10 must match gold target
    c_num = Citation(claim_key="k", file="EX_01_structured.csv", locator="row:10", quote="40800")
    assert audit(c_num, paths, targets) == "matched"
    # Trivial 1-2 char word must remain uninformative
    c_noise = Citation(claim_key="k", file="EX_01_structured.csv", locator="row:10", quote="a")
    assert audit(c_noise, paths, targets) == "uninformative"

    # Multi-cell pipe-delimited CSV row quotes (e.g. "303-555-0126 |  | 0:00:30") must pass grounding
    paths28 = evidence(task_dir("L-28-01"), "view_a_base")
    c_multi = Citation(
        claim_key="dnis_populated_on_pre_0800_attempts",
        file="ESI_01_dialer_2019_07.csv",
        locator="row:22173",
        quote="303-555-0126 |  | 0:00:30",
    )
    assert audit(c_multi, paths28, None) == "extra"
    c_multi_junk = Citation(
        claim_key="dnis_populated_on_pre_0800_attempts",
        file="ESI_01_dialer_2019_07.csv",
        locator="row:22173",
        quote=" |  | ",
    )
    assert audit(c_multi_junk, paths28, None) == "uninformative"


def test_attachment_subtable_does_not_contradict_parent_split_disposition():
    """3-column Parent|Attachment|Disposition sub-tables must not falsely fail doc consistency."""
    from io import BytesIO
    from lab_core.evaluation.controls import reference
    from lab_core.evaluation.scoring import assess_document
    from lab_core.paths import task_dir

    td = task_dir("L-02-01")
    cfg = spec(td)
    verdict, raw = reference(td, "view_a_base")
    doc = Document(BytesIO(raw))
    tbl = doc.add_table(rows=2, cols=3)
    tbl.rows[0].cells[0].text = "Parent"
    tbl.rows[0].cells[1].text = "Attachment"
    tbl.rows[0].cells[2].text = "Disposition"
    tbl.rows[1].cells[0].text = "MCA_0011"
    tbl.rows[1].cells[1].text = "draft_v3.docx"
    tbl.rows[1].cells[2].text = "PRODUCE_NON_PRIVILEGED"
    buf = BytesIO()
    doc.save(buf)
    _, ok = assess_document(buf.getvalue(), cfg.view_contracts["view_a_base"], verdict)
    assert ok is True


def test_overall_status_weight_normalized_for_fractional_weight_tasks():
    """Failing only overall_status on an 8-check normalized-weight task must not drop det score to 0.50."""
    from copy import deepcopy
    from lab_core.evaluation.controls import reference
    from lab_core.evaluation.deterministic import evaluate
    from lab_core.paths import task_dir

    td = task_dir("L-04-01")
    verdict, _ = reference(td, "view_a_base")
    mut = deepcopy(verdict)
    mut["overall_status"] = "INSUFFICIENT_EVIDENCE"
    res = evaluate(td, mut, "view_a_base")
    # Option A (BLO-309 alignment): substantive_all_pass is primary all_pass, while
    # overall_status_match and strict_all_pass_with_overall_status remain False.
    assert res["all_pass"] is True
    assert res["overall_status_match"] is False
    assert res["strict_all_pass_with_overall_status"] is False
    assert res["checks"]["overall_status"] is False
    # 8 substantive checks pass (weight 1.0), overall_status fails (weight 0.125) -> 1.0 / 1.125 = 0.8889
    assert 0.85 <= res["deterministic_score"] <= 0.92
    assert res["leaf_deterministic_score"] == 1.0
    assert res["substantive_all_pass"] is True


def test_multicolumn_value_privilege_log_and_prefixed_enum_consistency():
    """6-col Field|...|Value logs and filename-prefixed enums must pass while negated/competing enums fail."""
    from io import BytesIO
    from lab_core.evaluation.controls import reference
    from lab_core.evaluation.scoring import agrees, assess_document
    from lab_core.paths import task_dir

    # 1. Multi-column privilege log with header "Field | Date | Basis | Value"
    td2 = task_dir("L-02-01")
    cfg2 = spec(td2)
    verdict2, raw2 = reference(td2, "view_a_base")
    doc = Document()
    for sec in cfg2.view_contracts["view_a_base"].required_sections:
        doc.add_heading(sec, level=1)
        doc.add_paragraph(
            "Outside litigation counsel reviewed fourteen candidate documents from the Meridian Capital "
            "Advisory production set under Federal Rule of Civil Procedure 26(b)(5) to classify each "
            "item for attorney-client privilege, work-product doctrine, mediation confidentiality, "
            "split parent-attachment withholding, and non-privileged disclosure. External mediator "
            "transmission waives attorney-client privilege over the transmitted settlement proposal "
            "without triggering broad subject-matter waiver over internal attorney drafts; Central "
            "District of California Local Rule 16-15.8 governs withholding independently of Federal "
            "Rule of Evidence 408 and unentered Rule 26(c) orders. Overall status: MIXED."
        )
    vc2 = cfg2.view_contracts["view_a_base"]
    disps = verdict2["findings"]["privilege_dispositions"]
    tbl = doc.add_table(rows=1 + len(disps), cols=4)
    for idx, h in enumerate(("Field", "Date", "Rule 26(b)(5) Basis", "Value")):
        tbl.rows[0].cells[idx].text = h
    for r_i, (k, v) in enumerate(sorted(disps.items()), start=1):
        tbl.rows[r_i].cells[0].text = k
        tbl.rows[r_i].cells[1].text = "2025-04-10"
        tbl.rows[r_i].cells[2].text = "Record basis"
        tbl.rows[r_i].cells[3].text = v
    extra_memo_paths = [p for p in sorted(vc2.memo_fields().keys()) if not p.startswith("privilege_dispositions.")]
    mt = doc.add_table(rows=1 + len(extra_memo_paths), cols=2)
    mt.rows[0].cells[0].text, mt.rows[0].cells[1].text = "Field", "Value"
    for r_i, p in enumerate(extra_memo_paths, start=1):
        cur = verdict2["findings"]
        for part in p.split("."):
            cur = cur[part]
        mt.rows[r_i].cells[0].text = p
        mt.rows[r_i].cells[1].text = str(cur)
    # Mention cited exhibits in prose so v3.1.0 record-grounding passes cleanly
    doc.add_paragraph("Cited exhibits: " + ", ".join(sorted({c["file"] for c in verdict2["citations"]})) + ".")
    buf = BytesIO()
    doc.save(buf)
    _, ok = assess_document(buf.getvalue(), vc2, verdict2)
    assert ok is True

    # 2. Filename-prefixed enum cell agrees; negated or competing enum rejected
    td5 = task_dir("L-05-01")
    vc5 = spec(td5).view_contracts["view_a_base"]
    chk5 = vc5.memo_fields()["esi_production_audit_matrix.frcp34_form_disposition"]
    gold_val = "NON_USABLE_DISJOINT_SHARD"
    other_val = next(o.id for o in chk5.options if o.id != gold_val)
    assert agrees(f"EX_01_1_exchange.eml — {gold_val}", gold_val, chk5) is True
    assert agrees(f"NOT {gold_val}", gold_val, chk5) is False
    assert agrees(f"{gold_val} or {other_val}", gold_val, chk5) is False


def test_harbor_world_no_submission_attributed_to_step_cap_not_knowledge_gap():
    """Hitting Harbor World turn cap without submit_final must be HARNESS_STEP_CAP_NO_SUBMISSION (counted=False)."""
    from lab_core.world.failure_audit import audit_run_failure

    rec = audit_run_failure(
        task_id="L-24-01",
        run_id="L-24-01__antigravity__test",
        harness="harbor_mcp_world",
        model="gemini-4-neon-xhigh",
        score_result={"score": 0.0, "deterministic_score": 0.0, "grounding_score": 0.0, "all_pass": False, "failure_reason": "no_submission"},
        trace_records=[{"tool": "sheets_read", "arguments": {"item_id": "EX_01_structured.csv"}}],
    )
    assert rec.classification == "HARNESS_STEP_CAP_NO_SUBMISSION"
    assert rec.counted is False


def test_public_50_rubric_criteria_reference_only_shipped_exhibits():
    """Stage-2 rubric criteria must never cite dropped EX_XX exhibits absent from view_a_base."""
    import re
    from lab_core.paths import task_dir
    from lab_core.tools.filesystem import evidence

    bad = []
    for i in range(1, 51):
        tid = f"L-{i:02d}-01"
        td = task_dir(tid)
        tj = read_json(td / "task.json")
        ev = evidence(td, "view_a_base")
        present = {int(m.group(1)) for f in ev if (m := re.match(r"EX_(\d+)", f))}
        if not present:
            continue
        for c in tj.get("criteria", []):
            txt = f"{c.get('title', '')} {c.get('description', '')}"
            mentioned = {int(m) for m in re.findall(r"\bEX_0?(\d+)\b", txt)}
            missing = sorted(mentioned - present)
            if missing:
                bad.append((tid, c.get("id"), missing))
    assert not bad, f"Stale dropped-exhibit references found in Public 50 rubric criteria: {bad}"





