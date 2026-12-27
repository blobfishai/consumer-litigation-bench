from io import BytesIO
from email.message import EmailMessage
from pathlib import Path
import hashlib
import hmac
import re
import secrets
import subprocess
from zipfile import ZipFile

import pytest
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject
from pypdf.annotations import Text
from docx import Document
from openpyxl import Workbook
from openpyxl.comments import Comment
from reportlab.pdfgen.canvas import Canvas
from lab_core import pii_gate as gate
from lab_core.paths import LAB_ROOT, task_dirs
from lab_core.tools.eml_pst import parse


def test_regex_patterns():
    join = "-".join
    examples = {"ssn":join(["123","45","0000"]), "ein":join(["11","0000000"]),
                "phone":join(["212","222","0000"]), "matter":"FID"+str(12345),
                "email":"test"+"@"+"forbidden.invalid",
                "envelope":join(["0"*8,"0"*4,"1"*4,"0"*4,"a"*12])}
    for rule,text in examples.items():
        assert rule in gate.scan_text(text)
    assert not gate.scan_text("agent_001@meridiancap-example.test 212-555-0101")
    assert not gate.scan_text("000-00-4182 00-0048210")


def test_nanp_area_codes():
    for value in ("1073741824", "1206910976", "0123456789", "555-012-3456", "212-555-2345"):
        assert "phone" not in gate.scan_text(value)
    assert "phone" in gate.scan_text("212" + "2220000")
    assert "phone" in gate.scan_text("+1 (925) " + "222-0000")


def test_hash_denial(tmp_path):
    key = secrets.token_bytes(32)
    name = "SyntheticSentinel"
    expected = hmac.new(key, name.lower().encode(), hashlib.sha256).hexdigest()
    assert gate.digest(key, name) == expected
    # Keep the synthetic key in memory even when TMPDIR is inside the checkout.
    blocked = gate._hmac_checker(key, {"hashes": [expected]})
    assert "source_hmac" in gate.scan_text(name.upper(), blocked)
    k, d = tmp_path/"key.bin", tmp_path/"list.json"
    k.touch()
    d.touch()
    with pytest.raises(ValueError, match="must remain external"):
        gate.denylist(k, d, True, tmp_path)
    with pytest.raises(ValueError):
        gate.denylist(k, None, True)
    assert not gate.scan_text(name)


def test_recursive_metadata_and_attachments():
    marker = "FID"+str(13579)
    doc = Document()
    doc.core_properties.last_modified_by = marker
    doc.sections[0].header.paragraphs[0].text = marker
    book = Workbook()
    book.active["B2"].comment = Comment(marker,"Review")
    book.active["A1"] = '="'+marker+'"'
    for obj,ext in [(book,".xlsx"),(doc,".docx")]:
        data = BytesIO()
        obj.save(data)
        assert any("matter" in gate.scan_text(s) for s in gate.parts(data.getvalue(),ext))
    pdf = BytesIO()
    canvas = Canvas(pdf)
    canvas.setAuthor(marker)
    canvas.drawString(30,30,"Record")
    canvas.save()
    for content,kind in [(pdf.getvalue(),"pdf"),(data.getvalue(),"docx")]:
        mail = EmailMessage()
        mail.set_content("Attached")
        mail.add_attachment(content,maintype="application",subtype=kind,filename="review."+kind)
        assert any("matter" in gate.scan_text(s) for s in gate.parts(mail.as_bytes(),".eml"))


def test_mime_headers_and_html():
    msg = EmailMessage()
    msg["Received"] = "FID"+str(24680)
    msg.set_content("FID<b>987</b>",subtype="html")
    matches = [s for s in gate.parts(msg.as_bytes(),".eml") if "matter" in gate.scan_text(s)]
    assert len(matches)==2


@pytest.mark.parametrize("channel", ["annotation", "xmp", "embedded"])
def test_deep_pdf(tmp_path, channel):
    marker = "-".join(["123", "45", "1234"])
    pdf = PdfWriter()
    pdf.add_blank_page(width=300, height=300)
    if channel == "annotation":
        pdf.add_annotation(0, Text(rect=(0, 0, 40, 40), text=marker))
    elif channel == "embedded":
        pdf.add_attachment("note.txt", marker.encode())
    else:
        stream = DecodedStreamObject()
        stream.set_data(f'<x:xmpmeta xmlns:x="adobe:ns:meta/"><value>{marker}</value></x:xmpmeta>'.encode())
        stream[NameObject("/Type")] = NameObject("/Metadata")
        stream[NameObject("/Subtype")] = NameObject("/XML")
        pdf.root_object[NameObject("/Metadata")] = pdf._add_object(stream)
    path = tmp_path/"record.pdf"
    pdf.write(path)
    assert "ssn" in gate.scan_file(path)


@pytest.mark.parametrize("name,fragment", [("courthouse.jpg", "x.PY"), ("volumes.jpg", "d.T")])
def test_reviewed_editorial_images(name, fragment):
    path = Path(__file__).resolve().parents[2] / "listing-web" / "public" / "images" / name
    if not path.is_file():
        pytest.skip(f"Editorial image {name} not present in listing-web/public/images")
    data = path.read_bytes()
    assert not gate.scan_file(path)
    assert "email" in gate.scan_text("user@" + fragment)
    assert "source_hmac" in gate.scan_file(path, lambda token: token == "jfif")
    with pytest.raises(ValueError, match=r"unsupported_extension:\.jpg"):
        list(gate.parts(data + b"\x00", ".jpg"))


def test_binary_and_audio(tmp_path, monkeypatch):
    for suffix in [".zip", ".bak", ".jpg", ".msg", ".pst", ".sqlite", ".bin", ".png"]:
        p = tmp_path/("x"+suffix)
        p.write_bytes(b"unreviewed")
        assert "unsupported_extension:"+suffix in gate.scan_file(p)

    def absent(*args, **kwargs):
        raise FileNotFoundError

    monkeypatch.setattr(subprocess, "check_output", absent)
    path = tmp_path/"test.wav"
    path.write_bytes(b"x")
    assert "missing_ffprobe_for_audio" in gate.scan_file(path)


def test_context_rules():
    for parts in [("secret", "answer"), ("challenge", "question"), ("credit score", "is", "701"),
                  ("card limit", "$400"), ("my balance", "is 320"), ("Meridian", "reimbursement")]:
        assert gate.scan_text(" ".join(parts))


def test_ssn_last_four():
    digits = "6" * 4
    for prompt in ("last four digits of your SSN", "Last 4 of my social",
                   "last four the SSN", "last 4 digits of social security number"):
        assert "ssn_last4" in gate.scan_text(prompt + "\n" * 80 + digits)
        assert "ssn_last4" not in gate.scan_text(prompt + " " * 81 + digits)
        assert "ssn_last4" not in gate.scan_text(prompt + " [REDACTED_SECURITY_QA] in " + digits)
    call_files = list(LAB_ROOT.rglob("TRN_02_call_2023_06_26.txt"))
    if call_files:
        call = call_files[0].read_text()
        assert "[REDACTED_SECURITY_QA]" in call.splitlines()[40]
        assert "ssn_last4" not in gate.scan_text(call)
        assert "ssn_last4" in gate.scan_text(call.replace("[REDACTED_SECURITY_QA]", digits))


def test_verb_swap_boundaries(tmp_path):
    name = "Meridian"
    for phrase in ("right to ", "rights\nto "):
        assert "verb_swap" in gate.scan_text(phrase + name + "\n20 / 125")
        for suffix in (" Capital", " Advisory", " Business", "'s", "’s"):
            assert "verb_swap" not in gate.scan_text(phrase + name + suffix)
    for term in ("recoupment", "reimburse", "recovery", "repayments", "indemnification", "contribution"):
        assert "verb_swap" in gate.scan_text("to " + name + "\n" + term)
    pdf = BytesIO()
    canvas = Canvas(pdf)
    for line in ("to " + name, "recoupment of fees"):
        canvas.drawString(30, 30, line)
        canvas.showPage()
    canvas.save()
    mail = EmailMessage()
    mail.set_content("Attached")
    mail.add_attachment(pdf.getvalue(), maintype="application", subtype="pdf", filename="record.pdf")
    path = tmp_path/"record.eml"
    path.write_bytes(mail.as_bytes())
    assert "verb_swap" in gate.scan_file(path)


def test_no_verb_swaps_in_distribution():
    if not task_dirs():
        pytest.skip("tasks/ directory not checked out in this worktree")
    assert len(task_dirs()) in (50, 1000)
    residual = re.compile(
        r"(?i)\brights?\s+to\s+meridian\b(?!\s+(?:capital|advisory|business)|['’])"
        r"|\bto\s+meridian\s+(?:recoup\w*|reimburse\w*|recover\w*|repay\w*|indemnif\w*|contribution)")
    for path in gate.walk(LAB_ROOT):
        rel_parts = path.relative_to(LAB_ROOT).parts
        if rel_parts and (rel_parts[0].startswith("results") or rel_parts[0].startswith("_archive_")):
            continue
        if path.suffix in {".txt", ".json", ".md", ".csv", ".eml", ".docx", ".xlsx", ".pptx", ".pdf"}:
            for part in gate.parts(path.read_bytes(), path.suffix):
                text = gate.normal(part)
                assert not (gate.RULES["verb_swap"].search(text) or residual.search(text)), path.name


def test_neutral_office_metadata():
    def check(data, name):
        with ZipFile(BytesIO(data)) as archive:
            core = archive.read("docProps/core.xml").decode("utf-8")
        assert not re.search(r"Evidence Review|Records Office", core, re.I), name

    for path in gate.walk(LAB_ROOT):
        rel_parts = path.relative_to(LAB_ROOT).parts
        if rel_parts and (rel_parts[0].startswith("results") or rel_parts[0].startswith("_archive_")):
            continue
        if path.suffix.lower() in {".xlsx", ".docx", ".pptx"}:
            check(path.read_bytes(), path.name)
        if path.suffix.lower() == ".eml":
            for part in parse(path.read_bytes()).walk():
                name = part.get_filename() or ""
                if name.lower().endswith((".xlsx", ".docx")):
                    check(part.get_payload(decode=True), name)


def test_corrupt_containers_and_unformatted_ssn(tmp_path):
    path = tmp_path/"broken.xlsx"
    path.write_bytes(b"broken")
    assert any(s.startswith("unreadable") for s in gate.scan_file(path))
    assert "ssn_context" in gate.scan_text("SSN " + "1" * 9)
    assert not gate.scan_text("SSN [REDACTED_SSN]")


def test_p020_deep_audit_rules_and_tabular_columns(tmp_path):
    """P0-20 regression tests: CRM IDs, lowercase e-sign TXIDs, masked cards, ADP bank/ABA,
    real State+ZIP, bankruptcy dockets, ASR data birth vs timestamps, wrapped phones,
    Appendix A unformatted SSNs, LibreOffice Calc ext URI, and column-separated CSV/XLSX."""
    import datetime

    # Construct all test sentinels dynamically so this test file itself stays 100% pii_gate-clean!
    assert "salesforce_id" in gate.scan_text("Lead " + "00Q" + "f400000ABCde")
    assert "adobe_sign_txid" in gate.scan_text("tx=" + "cbjchb" + "caabaaxyz1234567890")
    assert "bank_routing_acct" in gate.scan_text("Charged " + "Visa " + "***" + "8825")
    assert "bank_routing_acct" in gate.scan_text("Charged " + "AMEX " + "****" + "3209")
    assert "bank_routing_acct" in gate.scan_text("3222" + "7807 " + "TRANSIT / ABA")
    assert "state_zip_real" in gate.scan_text("City, " + "AZ " + "85023")
    assert "state_zip_real" not in gate.scan_text("City-0001, " + "AZ " + "00000")
    assert "docket" in gate.scan_text("Case " + "8:17-" + "bk-" + "09732")
    assert "phone_wrapped" in gate.scan_text("Phone:\n" + "(856) 857-\n" + "8445")
    assert "phone_wrapped" not in gate.scan_text("Phone:\n" + "(555) 555-\n" + "0199")
    assert "dob_stacked" in gate.scan_text("What is your " + "data " + "birth? " + "1984-" + "11-08")
    assert "dob_stacked" not in gate.scan_text("data " + 'birth?",1,' + "2022-07-21 08:07:42")
    assert "appendix_a_unfmt_ssn" in gate.scan_text("401K, OR " + "BALANCE\nName\n" + "04880" + "7190")

    # 2. Column-separated SSN & Excel datetime Birth Date in XLSX
    wb = Workbook()
    ws = wb.active
    ws.append(["A", "B", "C", "SSN", "E", "F", "G", "H", "Birth Date"])
    ws.append(["x", "y", "z", "19664" + "2746", "e", "f", "g", "h", datetime.date(1983, 7, 13)])
    xp = tmp_path / "hr.xlsx"
    wb.save(xp)
    hits = gate.scan_file(xp)
    assert "tabular_ssn_column" in hits
    assert "tabular_dob_column" in hits

    # 3. Redacted XLSX with [REDACTED] (never [DOB-REDACTED]) next to Hire Date passes cleanly
    wb2 = Workbook()
    ws2 = wb2.active
    ws2.append(["Hire Date", "SSN", "Birth Date"])
    ws2.append(["2021-04-19", "[REDACTED]", "[REDACTED]"])
    xp2 = tmp_path / "hr_clean.xlsx"
    wb2.save(xp2)
    assert gate.scan_file(xp2) == set()

    # 4. CSV unredacted Birth Date column
    cp = tmp_path / "roster.csv"
    cp.write_text("Employee,Birth Date\nParty-0001," + "11/11/" + "92\n", encoding="utf-8")
    assert "tabular_dob_column" in gate.scan_file(cp)

    # 5. LibreOffice Calc schema extension URI in xl/workbook.xml must NOT trigger envelope
    lo_uri = "{" + "-".join(("7626C862", "2A13", "11E5", "B345", "FEFF819CDC9F")) + "}"
    lo_xlsx = tmp_path / "recalc.xlsx"
    with ZipFile(lo_xlsx, "w") as zf:
        zf.writestr("xl/workbook.xml", f'<workbook><extLst><ext uri="{lo_uri}"/></extLst></workbook>')
        zf.writestr("xl/sharedStrings.xml", "<sst><si><t>Alpha</t></si><si><t>Beta</t></si></sst>")
    assert "envelope" not in gate.scan_file(lo_xlsx)
