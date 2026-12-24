from decimal import Decimal
import re

from openpyxl import load_workbook
import pytest

from lab_core.evaluation.deterministic import evaluate
from lab_core.evaluation.mutations import run
from lab_core.paths import read_json, task_dirs, task_dir, task_documents_dir, task_mutations_dir
from lab_core.tools import spans
from lab_core.tools.filesystem import evidence


@pytest.mark.parametrize("task", task_dirs(), ids=lambda p: p.parent.name[:2])
def test_oracle_and_mutations(task):
    oracle, nop, mutants = run(task)
    assert oracle == 1 and nop == 0 and len(mutants) == 5
    assert not any(mutants.values())
    first = read_json(task_mutations_dir(task)/"mut_01.json")
    result = evaluate(task, first)
    assert 0 < result["deterministic_score"] < 1 and result["grounding_score"] == 1


def test_ooxml_and_mail():
    docs = evidence(task_dir("L-02-01"))
    for i, counts in [(9, "19:8"), (10, "40:13"), (11, "10:5")]:
        ins, dele = counts.split(":")
        record = spans(docs[f"MCA_{i:04}.eml"])
        assert f"w:ins={ins} w:del={dele}" in record.values()
        assert "[-" in str(record) and "{+" in str(record) and "+}[" in str(record)
    book = load_workbook(docs["MCA_0001.xlsx"])
    assert len(book.sheetnames) == 9 and book["POTENTIAL TRIAL EXHIBITS"]["I2"].value
    assert book["CLIENT PRODUCTION"]["F34"].value == "DEFS_000036"
    items = spans(evidence(task_dir("L-50-01"))["COV_03.eml"])
    assert sum(k.startswith("attachment:") and "#" not in k for k in items) == 5
    pages = [v for k, v in items.items() if k.startswith("attachment:enclosure_5.pdf#page:")]
    assert len(pages) == 125
    assert "reserve their right to seek" in pages[19]
    assert "recoupment of any" in pages[20]
    assert "IV.V" in items["attachment:enclosure_5.pdf#page:27"]


def test_cash_and_cap_table():
    sums = []
    for i, p in enumerate(evidence(task_dir("L-23-01")).values()):
        sheet = load_workbook(p).active
        tagged = [row[1].value for row in sheet.rows if row[3].value == "Not related to core business"]
        assert len(tagged) == 4
        sums.append(round(sum(tagged), 2))
        assert sheet[f"B{23+i}"].value == f"=SUM(B8:B{22+i})"
    assert sums == [236026.81, 459809.76]
    docs = evidence(task_dir("L-42-01"))
    p = docs["CORP_01.xlsx"]
    b = load_workbook(p, data_only=True)
    assert b.sheetnames == ["Cap Table", "Investors", "Employee Pool - Proposed"]
    assert b["Employee Pool - Proposed"]["A39"].value == "Total"
    assert load_workbook(p)["Employee Pool - Proposed"]["C39"].value == "=SUM(C17:C38)"
    assert b.active["B35"].value == 850000
    assert round(b.active["J68"].value, 2) == 1440839.31
    assert str(b.active["C9"].value) in spans(p)["sheet:Cap Table!C9"]
    assert "25,755.58" in spans(p)["sheet:Cap Table!A37"]
    assert any("41,061" in v and "Alpine Ridge" in v for k, v in spans(docs["CORP_02.docx"]).items()
               if k.startswith("table:"))


def test_invoice_arithmetic():
    billed = paid = Decimal(0)
    folder = task_documents_dir(task_dir("L-35-01"), "view_a_base")/"billing"
    assert len(list(folder.glob("*.pdf"))) == 12
    for p in folder.glob("INV-PA-*.pdf"):
        text = spans(p)["page:1"]

        def amount(label):
            return Decimal(re.search(label+r"[\s|]*([\d,.]+)", text)[1].replace(",", ""))

        billed += amount("Invoice Total USD")
        paid += amount("Total Net Payments USD")
    assert (billed, paid, billed-paid) == tuple(map(Decimal, ["34502.34", "26627.24", "7875.10"]))


def test_instrument_integrity():
    docs = evidence(task_dir("L-07-01"))
    assert [len(spans(docs[f"EX_{i:02}.pdf"])) for i in (9, 10, 11)] == [72, 83, 26]
    assert "REDACTED_SECURITY_QA" in str(spans(docs["EX_04.docx"]))
    for i in (45, 46):
        assert "REDACTED_SECURITY_QA" in spans(docs["EX_10.pdf"])[f"page:{i}"]
    credit = spans(docs["EX_10.pdf"])["page:54"]
    assert "REDACTED_CREDIT_DATA" in credit
    assert not re.search(r"\b(?:225|230,000|500,000)\b", credit)
    for i in (5, 6):
        assert "REDACTED_CREDIT_DATA" in spans(docs["EX_11.pdf"])[f"page:{i}"]
    assert not re.search(r"\b(?:810|807|805|2,000|40,000)\b",
                         spans(docs["EX_11.pdf"])["page:5"] + " " + spans(docs["EX_11.pdf"])["page:6"])
    px = spans(docs["EX_01.pdf"])
    assert "In or around" in px["page:1"] and "$100,000" in px["page:1"]
    assert "9.99%" in px["page:2"] and "19." in px["page:4"]
    sales, later, agreement = evidence(task_dir("L-13-01")).values()
    assert "unsecured credit cards" in spans(sales)["time:09:17"].lower()
    assert "tax adoptable" in spans(later)["time:30:13"]
    assert "Editorial note" not in later.read_text()
    assert len(spans(agreement)) == 5 and len(" ".join(spans(agreement).values())) > 18000


def test_uncondensed_record():
    docs = evidence(task_dir("L-07-01"))
    px = " ".join(" ".join(spans(docs["EX_01.pdf"]).values()).split())
    assert len(px.split()) >= 1600
    # Authentic court-pleading OCR preserves all numbered paragraphs (margin line numbers may precede digits).
    assert all(re.search(rf"{i}\.\s", px) for i in range(1, 20))
    for phrase in ["my business tax ID number", "going over the APR", "threatened me with legal action",
                   "Better Business Bureau", "9.99% signing interest rate"]:
        assert phrase in px
    lpoa = spans(docs["EX_06.pdf"])["page:1"]
    pa = spans(evidence(task_dir("L-35-01"))["PA_08.pdf"])["page:1"]
    # Real black-box redaction physically removes SSN/DOB rather than leaving raw digits.
    assert not re.search(r"\b\d{3}-\d{2}-\d{4}\b|\b\d{9}\b", pa + " " + lpoa)
    assert "LIMITED POWER OF ATTORNEY" in lpoa and "LIMITED POWER OF ATTORNEY" in pa
    _, verification, agreement = evidence(task_dir("L-13-01")).values()
    assert verification.read_text().splitlines()[364].count("Meridian") >= 3
    assert "595 dollars" in spans(verification)["time:23:53"]
    text = " ".join(" ".join(spans(agreement).values()).split()).casefold()
    for term in ["on hold", "above 20%", "liquidation plan", "conditions handling fee",
                 "no upfront fees", "late fee", "4 to 6 separate unsecured credit cards",
                 "funding estimate agreement", "no warranties"]:
        assert term in text


def test_governance_and_sixth_claim_lists():
    agreement = spans(evidence(task_dir("L-42-01"))["CORP_04.docx"])
    clauses = [agreement[f"paragraph:{i}"] for i in range(325, 339)]
    assert all(v.startswith(f"({c})") for v, c in zip(clauses, "abcdefghijklmn", strict=True))
    filing = spans(evidence(task_dir("L-50-01"))["COV_03.eml"])
    sixth = " ".join(filing[f"attachment:enclosure_5.pdf#page:{i}"] for i in range(25, 30))
    assert re.findall(r"\(([a-r])\)", sixth)[:18] == list("abcdefghijklmnopqr")
    assert "Scottsdale" in sixth and "CLM-884021-B" in " ".join(filing.values())
