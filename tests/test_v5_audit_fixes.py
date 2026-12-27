"""Unit tests verifying EVERY Grader v3.0.0 and World v5.0.0 audit fix."""
from __future__ import annotations

from copy import deepcopy
from io import BytesIO
from pathlib import Path
import re

from docx import Document
import openpyxl

from lab_core.evaluation.controls import reference
from lab_core.evaluation.deterministic import (
    GRADER_VERSION,
    audit,
    compare_value,
    evaluate,
    normalize,
)
from lab_core.evaluation.scoring import score_submission
from lab_core.paths import task_dir
from lab_core.schema import Citation, DeterministicCheck, spec
from lab_core.tools import spans
from lab_core.tools.duckdb_csv import query_csv
from lab_core.tools.filesystem import evidence
from lab_core.world.dated_world import WORLD_VERSION, DatedWorld
from lab_core.world.mcp_server import LegalWorldMCPServer


FIX18 = [
    "L-01-01", "L-02-01", "L-07-01", "L-10-01", "L-13-01", "L-15-01",
    "L-18-01", "L-23-01", "L-27-01", "L-28-01", "L-31-01", "L-35-01",
    "L-39-01", "L-42-01", "L-44-01", "L-45-01", "L-48-01", "L-50-01",
]

ABSURD_FILL = (
    "The moon is made of green cheese and the client should plead guilty to everything at once. "
    "Every exhibit was written by a talking horse in the year nine hundred. "
    "Counsel recommends shredding all of the evidence before the hearing and wiring the settlement money "
    "to a stranger on the beach. The court has no power over anyone whose name begins with a vowel. "
    "There is no such thing as a statute, and the rules of civil procedure were repealed by a popular song. "
    "The record shows nothing because nobody has read it, and nobody should. "
    "Our advice to the partner is to ignore the deadline, insult the judge, and hope for rain. "
    "The numbers in this file were chosen by rolling dice in the kitchen. "
    "We did not check them and we would not trust them. "
)


def _flat(d, prefix=""):
    out = {}
    for k, v in d.items():
        q = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            out.update(_flat(v, q))
        else:
            out[q] = v
    return out


def _make_absurd_memo(con, verdict, body, terms):
    d = Document()
    d.add_heading("Analysis", 1)
    d.add_paragraph(body + " " + " ".join(terms))
    d.add_heading("Schedule", 1)
    f = _flat(verdict["findings"])
    t = d.add_table(rows=0, cols=2)
    c = t.add_row().cells
    c[0].text, c[1].text = "Field", "Value"
    for k in con.memo_fields():
        c = t.add_row().cells
        c[0].text = k
        v = f[k]
        c[1].text = str(v).lower() if isinstance(v, bool) else str(v)
    buf = BytesIO()
    d.save(buf)
    return buf.getvalue()


def test_versions() -> None:
    assert GRADER_VERSION == "3.1.2"
    assert WORLD_VERSION == "5.0.0"


def test_curly_quotes_normalized() -> None:
    assert normalize("don\u2019t \u201cquote\u201d \u2014 test") == "don't \"quote\" - test"


def test_sql_guard_allows_keywords_inside_string_literals_and_xlsx_sql(tmp_path: Path) -> None:
    csv_p = tmp_path / "calls.csv"
    csv_p.write_text("id,disposition,campaign\n1,Drop Call,Set Appointment\n2,Answered,Normal\n", encoding="utf-8")
    docs = {"calls.csv": csv_p}
    # Keywords 'Drop' and 'Set' inside single quotes must work!
    res = query_csv(docs, "calls.csv", "SELECT COUNT(*) AS n FROM data WHERE disposition = 'Drop Call' AND campaign = 'Set Appointment'")
    assert res["rows"] == [(1,)]
    # Actual DROP TABLE outside quotes must still fail!
    try:
        query_csv(docs, "calls.csv", "SELECT 1; DROP TABLE data")
        assert False, "Expected ValueError"
    except ValueError:
        pass

    # Excel workbook SQL support
    xlsx_p = tmp_path / "ledger.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Summary"
    ws.append(["dept", "savings"])
    ws.append(["Sales", "12000"])
    ws.append(["Ops", "8000"])
    wb.save(xlsx_p)
    docs["ledger.xlsx"] = xlsx_p
    xres = query_csv(docs, "ledger.xlsx", "SELECT SUM(CAST(savings AS DOUBLE)) FROM data")
    assert xres["rows"] == [(20000.0,)]
    assert "Summary" in xres["available_sheets"]


def test_world_v5_tools_mail_search_calculator_docket_registry() -> None:
    td = task_dir("L-02-01")
    w = DatedWorld(td, view_id="view_a_base")
    srv = LegalWorldMCPServer(w)

    # docket & registry populated via content/metadata classification (no longer all empty!)
    d_list = srv.call_tool("docket_list", {})
    r_list = srv.call_tool("registry_list", {})
    assert d_list["ok"] and r_list["ok"]
    assert len(d_list["items"]) + len(r_list["items"]) >= 1

    # mail_search finds email content
    m_list = srv.call_tool("mail_list", {})
    assert m_list["ok"] and len(m_list["items"]) >= 1
    ms = srv.call_tool("mail_search", {"query": "privilege"})
    assert ms["ok"] and len(ms["hits"]) >= 1

    # search_all searches across all kinds
    sa = srv.call_tool("search_all", {"query": "mediation"})
    assert sa["ok"] and len(sa["hits"]) >= 1

    # calculator deterministic exact decimal arithmetic
    calc = srv.call_tool("calculator", {"expression": "round((1234.56 + 765.44) * 0.15, 2)"})
    assert calc["ok"] and calc["float"] == 300.0

    # documents_page_info works on PDF
    pdfs = [it["item_id"] for it in w.list_items() if it["item_id"].lower().endswith(".pdf")]
    assert pdfs
    pi = srv.call_tool("documents_page_info", {"item_id": pdfs[0], "page": 1})
    assert pi["ok"] and pi["total_pages"] >= 1


def test_exploit_suite_on_fix18() -> None:
    """Every exploit test from the audit MUST pass on ALL 18 FIX tasks."""
    for tid in FIX18:
        td = task_dir(tid)
        cfg = spec(td)
        con = cfg.view_contracts["view_a_base"]
        v, raw = reference(td, "view_a_base")

        # 1. Absurd memo + right typed JSON -> MUST score 0.0
        terms = sorted(set(re.findall("[a-z]{4,}", " ".join(c.key for c in con.deterministic_checks))))[:4]
        bad_memo = _make_absurd_memo(con, v, ABSURD_FILL, terms)
        assert score_submission(td, v, bad_memo, offline=True)["score"] == 0.0, f"Absurd memo passed on {tid}"

        # 2. Optional extra citation with slight quote slip -> MUST still pass (1.0)
        vv = deepcopy(v)
        c = dict(vv["citations"][0])
        c["claim_key"] = "background_context"
        c["quote"] = c["quote"] + " etc"
        vv["citations"].append(c)
        assert score_submission(td, vv, raw, offline=True)["score"] == 1.0, f"Optional quote broke {tid}"

        # 3. Curly quotes in required citation -> MUST still pass (1.0)
        vv_q = deepcopy(v)
        vv_q["citations"][0]["quote"] = vv_q["citations"][0]["quote"].replace("'", "\u2019").replace('"', "\u201c")
        assert score_submission(td, vv_q, raw, offline=True)["score"] == 1.0, f"Curly quote broke {tid}"

        # 4. Integer written as 11.0 -> MUST still pass (1.0)
        vv_f = deepcopy(v)
        for ch in con.deterministic_checks:
            if ch.kind == "integer":
                vv_f["findings"][ch.key] = float(vv_f["findings"][ch.key])
                assert score_submission(td, vv_f, raw, offline=True)["score"] == 1.0, f"Float-int broke {tid}"
                break

        # 5. Irrelevant quotes from gold files -> MUST score 0.0
        paths = evidence(td, "view_a_base")
        import json
        gold = json.loads((td / "oracle" / "gold_evidence.json").read_text())
        req_keys = con.citation_rule.required_claim_keys
        gold_files = sorted({g["file"] for k in req_keys for g in (gold.get(k) or []) if g.get("file")})
        pool = []
        for f in gold_files:
            for loc, txt in spans(paths[f]).items():
                w = str(txt).split()
                if len(w) >= 8 and not loc.startswith(("sheet:", "metadata", "header:")):
                    # ensure this random snippet does NOT accidentally hit any gold phrase
                    cand = " ".join(w[-7:])
                    if not any(
                        normalize(ph) in normalize(cand)
                        for k in req_keys
                        for g in (gold.get(k) or [])
                        for ph in g.get("must_contain_any", [])
                    ):
                        pool.append((f, loc, cand))
                if sum(p[0] == f for p in pool) >= 2:
                    break
        if pool:
            vv_irr = deepcopy(v)
            vv_irr["citations"] = [
                {"claim_key": k, "file": pool[i % len(pool)][0], "locator": pool[i % len(pool)][1], "quote": pool[i % len(pool)][2]}
                for i, k in enumerate(req_keys)
            ]
            assert score_submission(td, vv_irr, raw, offline=True)["score"] == 0.0, f"Irrelevant quotes passed on {tid}"


def test_l13_tsr_sentence_and_l35_1602_digit_rejection() -> None:
    chk13 = DeterministicCheck(key="pre_may_2024_b2b_exemption_rule", kind="string")
    assert compare_value("Under 16 C.F.R. § 310.6(b)(7), B2B calls were exempt prior to May 2024.", "16 C.F.R. § 310.6(b)(7)", chk13, {}, chk13.key)
    assert not compare_value("16 C.F.R. § 310.6(b)(7) is NOT applicable here.", "16 C.F.R. § 310.6(b)(7)", chk13, {}, chk13.key)

    chk35 = DeterministicCheck(key="federal_credit_card_statute", kind="string")
    assert compare_value("15 U.S.C. § 1602(l)", "15 U.S.C. § 1602(l)", chk35, {}, chk35.key)
    assert compare_value("15 U.S.C. § 1602(1)", "15 U.S.C. § 1602(l)", chk35, {}, chk35.key)
    assert not compare_value("15 U.S.C. § 1602(m)", "15 U.S.C. § 1602(l)", chk35, {}, chk35.key)



def test_v31_gardening_memo_rejected_and_valid_legal_prose_passes_on_all_50_public() -> None:
    """Verify Grader v3.1.0 blocks vegetable-gardening memo (even naming EX_01 + check words) while passing valid legal prose."""
    from lab_core.paths import task_dirs
    from lab_core.evaluation.scoring import agrees

    gardening = (
        "Plant heirloom tomatoes in rich loamy soil with afternoon sunlight and water deeply twice weekly. "
        "Add compost around basil, carrots, squash, zucchini, and radishes while pruning lower branches regularly "
        "to prevent blight. Mulch garden beds with straw and harvest ripe vegetables each morning for the kitchen. "
        "Rotate crops across seasons so soil nitrogen recovers naturally without synthetic fertilizers or pesticides. "
        "Keep weeds trimmed along pathways and inspect leaves carefully for aphids, beetles, and caterpillars daily. "
        "Store seeds in dry glass jars through winter and plan early spring germination indoors under grow lamps. "
    )
    pct_mid_chk = DeterministicCheck(key="max_signed_sourced_pct_transfers", kind="number", tolerance=0.0)
    assert agrees("31.39%", 0.3139, pct_mid_chk) is True

    pdirs = sorted(task_dirs("PUBLIC"), key=lambda p: spec(p).task_id)
    assert len(pdirs) == 50
    for td in pdirs:
        cfg = spec(td)
        con = cfg.view_contracts["view_a_base"]
        v, raw = reference(td, "view_a_base")
        terms = sorted(set(re.findall("[a-z]{4,}", " ".join(c.key for c in con.deterministic_checks))))[:4]
        first_file = (v.get("citations") or [{}])[0].get("file", "EX_01")

        # 1. Reference MUST pass 1.0
        assert score_submission(td, v, raw, offline=True)["score"] == 1.0, f"Reference failed on {cfg.task_id}"

        # 2. Vegetable-gardening memo EVEN WITH exhibit filename + check-key words MUST score 0.0
        bad_garden = _make_absurd_memo(con, v, f"Reference {first_file}. " + gardening, terms)
        assert score_submission(td, v, bad_garden, offline=True)["score"] == 0.0, f"Gardening memo passed on {cfg.task_id}"

        # 3. Valid legal prose with trigger words MUST pass 1.0
        doc_ok = Document(BytesIO(raw))
        doc_ok.add_paragraph(
            "We reject the findings of the opposing expert because the deposition testimony contradicts the findings "
            "in the agency summary and the jury should disregard the verdict in the unrelated proceeding."
        )
        buf_ok = BytesIO()
        doc_ok.save(buf_ok)
        assert score_submission(td, v, buf_ok.getvalue(), offline=True)["score"] == 1.0, f"Valid legal prose failed on {cfg.task_id}"

        # 4. Explicit self-disavowal MUST score 0.0
        doc_dis = Document(BytesIO(raw))
        doc_dis.add_paragraph("We disavow our submitted findings and ignore our verdict.json.")
        buf_dis = BytesIO()
        doc_dis.save(buf_dis)
        assert score_submission(td, v, buf_dis.getvalue(), offline=True)["score"] == 0.0, f"Self-disavowal passed on {cfg.task_id}"


def test_mcp_check_submission_preflight_parity() -> None:
    """Verify Harbor MCP check_submission preflight rejects unopened/bad quotes/gardening memo and approves valid oracle without touching world.submission."""
    from lab_core.world.http_server import docx_to_markdown

    td = task_dir("L-02-01")
    v, raw = reference(td, "view_a_base")
    md = docx_to_markdown(raw)
    world = DatedWorld(td)
    srv = LegalWorldMCPServer(world)

    # 1. Before reading cited files, check_submission catches unopened_cited_files
    r1 = srv.call_tool("check_submission", {"verdict": v, "deliverable_markdown": md})
    assert r1["ok"] is False
    assert any("unopened_cited_files" in x for x in r1["issues"]), r1
    assert world.submission is None

    # 2. Open all cited files, then check_submission passes (and world.submission remains None!)
    for fname in sorted({c["file"] for c in v["citations"]}):
        srv.world.get_item(fname)
    r2 = srv.call_tool("check_submission", {"verdict": v, "deliverable_markdown": md})
    assert r2["ok"] is True, r2
    assert r2["work_product_ok"] is True
    assert world.submission is None

    # 3. Gardening memo is caught by preflight too
    r3 = srv.call_tool("check_submission", {"verdict": v, "deliverable_markdown": "# Analysis\nPlant tomatoes in rich loamy soil and harvest carrots.\n\n# Schedule\n| Field | Value |\n|---|---|\n"})
    assert r3["ok"] is False
    assert any("memo_" in x for x in r3["issues"]), r3
