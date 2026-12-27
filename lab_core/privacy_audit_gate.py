"""Extended release-review privacy gate sitting alongside `lab_core.pii_gate`.

Catches residual leak classes discovered during the 50-task privacy audit without
embedding any real secrets, names, or data-partner identifiers in code.
Diagnostics print only relative file path, location, rule name, and masked shape.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from xml.etree import ElementTree as ET

import openpyxl
from pypdf import PdfReader

SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "node_modules"}

TEXT_RULES: dict[str, re.Pattern[str]] = {
    "zoom_meeting_id": re.compile(
        r"(?i)\bmeeting\s+id\s*:\s*\d{3}[\s\-]\d{3,4}[\s\-]\d{4}\b"
    ),
    "spoken_word_digits": re.compile(
        r"(?i)\b(?:(?:zero|oh|one|two|three|four|five|six|seven|eight|nine)[\s,\-]+){5,}"
        r"(?:zero|oh|one|two|three|four|five|six|seven|eight|nine)\b"
    ),
    "maiden_name_broad": re.compile(
        r"(?i)\bmother(?:'s|’s)?\s+maiden\s+name\b(?!.{0,25}\[REDACTED)"
    ),
    "credit_score_personal": re.compile(
        r"(?i)\b(?:my|your|his|her)\s+credit\s+score\s+(?:went|drop\w*|fell|rose|is|was|sitting|at|from)\b.{0,25}\b[3-8]\d{2}\b"
    ),
    "lpoa_residing_address_broad": re.compile(
        r"(?i)\bresiding\b(?:\s+at)?\s+(?:(?:_*\d){2,6}_*\s+(?:_*[A-Za-z]){3,}|\d{2,6}\s+[A-Za-z0-9.\-']+(?:\s+[A-Za-z0-9.\-']+){0,4}\s+(?:dr|drive|st|street|ave|avenue|rd|road|blvd|boulevard|ln|lane|ct|way|pl|pkwy|cir|apt)\b)"
    ),
    "esign_transaction_id": re.compile(
        r"(?i)\btransaction\s+id\s*:\s*(?!\[?redacted\b)[A-Z0-9][A-Z0-9_\-]{10,}\b"
    ),
    "salesforce_id_broad": re.compile(
        r"\b(?:a[0-9A-Za-z]{3,4}0000[0-9A-Za-z]{7,10}|(?:001|003|005|006|00Q|00T|500|701)(?=[0-9A-Za-z]*[A-Za-z])[0-9A-Za-z]{12}(?:[0-9A-Za-z]{3})?(?:-[0-9A-Za-z]+)?)\b"
    ),
    "spelled_state_zip_real": re.compile(
        r"(?i)\b(?:Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|"
        r"Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|"
        r"Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New\s+Hampshire|New\s+Jersey|New\s+Mexico|"
        r"New\s+York|North\s+Carolina|North\s+Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode\s+Island|"
        r"South\s+Carolina|South\s+Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West\s+Virginia|"
        r"Wisconsin|Wyoming)[,\s]+(?!00000\b|90000\b)\d{5}(?:-\d{4})?\b"
    ),
    "state_case_number_broad": re.compile(
        r"\b(?:1[5-9]|2[0-9])CV\d{5,7}\b"
    ),
    "live_cmecf_stamp": re.compile(
        r"(?i)\bDocument\s+\d+(?:-\d+)?\s+(?:Filed\s+)?\d{2}/\d{2}/\d{2,4}\b"
        r"|\bPage\s*ID\s*#\s*:\s*\d+\b"
    ),
    "confidential_settlement_or_docket": re.compile(
        r"(?i)\bCONFIDENTIAL\s+SETTLEMENT\s+AGREEMENT\s+AND\s+RELEASE\b"
        r"|\bLASC\s*-\s*Case\s+Summary\b"
    ),
    "brand_pun_tember": re.compile(
        r"(?i)\b(?!september\b)[a-z]{4}tember\b"
    ),
    "unredacted_signature_name": re.compile(
        r"\b(?!Party-|Entity-|Senior\s|Account\s|Business\s|Regional\s|Sales\s|Client\s)[A-Z][a-z]{2,14}\s+[A-Z][a-z]{2,16}(?:Account\s+Manager)\b"
    ),
    "encoded_tel_link": re.compile(
        r"(?i)\btel:(?:=3D)?\+?(?:%20|[ \t]|\(|%28)*(?!1?[\-\. \t%20\(\)]*555[\-\. \t%20\(\)]*01)(?!0{7,}\b)(?!1?[\-\. \t%20\(\)]*000[\-\. \t%20\(\)]*000)(?=(?:[^\n\r\d]*\d){7})\d[\d\-\.\(\) \t%]{6,}(?:(?:%20|[ \t])*ext\.?(?:%20|[ \t])*\d{1,6})?"
    ),
}

CRED_LABEL_RE = re.compile(
    r"(?i)^\s*(?:zoom\s*pw|zoom\s*pass(?:word|code)?|meeting\s*pass(?:word|code)?|"
    r"pass(?:word|code|wd)|pw|pin(?:\s*code)?|access\s*code|login\s*(?:pw|password)|secret\s*key)\s*:?\s*$"
)
SAFE_CRED_VAL_RE = re.compile(
    r"(?i)^(?:\[?redacted[^\]]*\]?|n/?a|none|null|example|placeholder|xxx|\*{3,}|true|false|yes|no)$"
)
NON_NEUTRAL_META_RE = re.compile(r"(?i)\b(?:Records\s+Archive|Evidence\s+Review|Records\s+Office)\b")
PARTIAL_PARTY_CELL_RE = re.compile(
    r"^(?:Party-[0-9A-Fa-f]{4,8}(?:\s*[\"'\u201c\u201d][^\"'\u201c\u201d]{1,20}[\"'\u201c\u201d])?(?:\s*,\s*|\s+[A-Z]\.\s*|\s+)(?!LLC\b|Inc\b|LLP\b|Corp\b|Team\b|Group\b|Partners\b|Lead\b|Manager\b|Director\b|Total\b|Summary\b|Law\b|Bank\b|Consulting\b|Capital\b|Funding\b|Financial\b|Advisory\b|Services\b|Solutions\b)[A-Z][a-z]{2,15}"
    r"|Party-[0-9A-Fa-f]{4,8}\s+[A-Z]\.?"
    r"|(?!Team\b|Group\b|Manager\b|Director\b|Client\b|Customer\b|Lead\b|Agent\b|Advisor\b|Include\b|Alert\b|Stand\b|Cost\b|Sept\b|Adobe\b|Tree\b|Salesforce\b|Staging\b|Custodial\b|Agenda\b|New\b|Total\b|May\b|April\b|June\b|July\b|March\b|Bank\b)[A-Z][a-z]{2,15}(?:\s*,\s*|\s+)Party-[0-9A-Fa-f]{4,8})$"
)
FULL_PERSON_HDR_RE = re.compile(r"^[A-Z][a-z]{2,14}\s+[A-Z][a-z]{2,16}$")
FULL_PERSON_CELL_RE = re.compile(
    r"^[A-Z][a-z]{1,14}(?:\s+(?:de|da|del|la|van|von|el|al|di|du|le|st\.?))?\s+[A-Z][a-zA-Z]{2,18}$"
)
NON_PERSON_COL_HDR_RE = re.compile(
    r"(?i)\b(?:job|role|title|position|department|dept|division|state|city|bank|card|status|notes?|comment|type|pay\s*type|category|description|metric|item|line|vendor|company|entity|agenda|profit\s+and\s+loss|unit\s+economics|lead\s+volume|funnel|cap\s+table|confidential)\b"
)
SYNTHETIC_PERSONAS = {"david mercer", "eric barlow", "maya patel", "sarah chen", "robert chen"}
SAFE_HDR_WORDS = {
    "company", "name", "primary", "contact", "business", "client", "customer",
    "lead", "source", "first", "last", "phone", "email", "address", "city",
    "state", "zip", "code", "date", "time", "status", "total", "gross", "net",
    "amount", "paid", "due", "rate", "hours", "base", "salary", "bonus",
    "monthly", "weekly", "daily", "annual", "grand", "legal", "review",
    "sales", "support", "account", "manager", "funding", "advisor", "signed",
    "action", "credit", "score", "card", "bank", "loan", "revenue", "cost",
    "margin", "profit", "loss", "budget", "actual", "target", "variance",
    "billing", "invoice", "payment", "refund", "notes", "comment", "owner",
    "title", "role", "team", "unit", "stage", "tier", "type", "kind", "mode",
    "call", "calls", "zoom", "domo", "other", "public", "holiday", "all",
    "hands", "meeting", "day", "agenda", "task", "item", "step", "metric",
    "ball", "balls", "draw", "prize", "winner", "winners", "pull", "pulls",
    "bad", "debt", "biz", "days", "collection", "funded", "collected",
    "additional", "monetization", "senior", "junior", "assistant", "specialist",
    "director", "head", "executive", "associate", "analyst", "trainer",
    "operations", "marketing", "finance", "admin", "payroll", "employee",
    "employees", "contractor", "general", "services", "management", "new",
    "north", "south", "east", "west", "united", "states", "american", "first",
    "national", "capital", "consulting", "advisory", "partners", "holdings",
    "ventures", "group", "solutions", "financial", "january", "february",
    "march", "april", "may", "june", "july", "august", "september", "october",
    "november", "december", "week", "quarter", "year", "ytd", "mtd", "qtd",
    "open", "closed", "pending", "approved", "declined", "active", "inactive",
    "qualified", "unqualified", "inbound", "outbound", "organic", "direct",
    "referral", "affiliate", "partner", "channel", "average", "median",
    "minimum", "maximum", "count", "sum", "percent", "ratio", "spread",
    "agent", "staff", "rep", "reps", "person", "people", "member", "members",
    "trainee", "training", "manual", "introduction", "option", "pool",
    "offshore", "breakdown",
}
SPECIMEN_DOCKET_PNGS = {"specimen-court-order.png", "specimen-pleading-verification.png"}
FALSE_CLEARANCE_RE = re.compile(r"\b(?:COUNSEL_CLEARED_RELEASE|DEC-GATE-0-C1)\b")
HARDCODED_BRAND_RULE_RE = re.compile(r'["\']\w+_brand["\']\s*:')


@dataclass(frozen=True)
class AuditFinding:
    rel_path: str
    location: str
    rule: str
    masked_shape: str


def mask_shape(s: str) -> str:
    return "".join("a" if c.isalpha() else ("9" if c.isdigit() else c) for c in s[:40])


def scan_text(text: str, rel_path: str, location: str) -> list[AuditFinding]:
    out: list[AuditFinding] = []
    for rule, pat in TEXT_RULES.items():
        m = pat.search(text)
        if m:
            out.append(AuditFinding(rel_path, location, rule, mask_shape(m.group(0))))
    return out


def _scan_xlsx_bytes(data: bytes, rel_path: str) -> list[AuditFinding]:
    out: list[AuditFinding] = []
    try:
        wb = openpyxl.load_workbook(io.BytesIO(data), data_only=False)
    except Exception:
        return out
    try:
        for ws in wb.worksheets:
            rows = list(ws.iter_rows(max_row=2500, max_col=40, values_only=False))
            # Check header row for unredacted "First Last" names sitting beside Party-/Entity- columns
            if rows:
                hdr_vals = [str(c.value).strip() for c in rows[0] if c.value is not None]
                has_surrogate_hdr = any(v.startswith(("Party-", "Entity-")) for v in hdr_vals)
                if has_surrogate_hdr:
                    for c in rows[0]:
                        v = str(c.value).strip() if c.value is not None else ""
                        if FULL_PERSON_HDR_RE.match(v):
                            toks = {w.lower() for w in v.split()}
                            if not (toks & SAFE_HDR_WORDS):
                                out.append(AuditFinding(
                                    rel_path,
                                    f"sheet:{ws.title}!{c.coordinate}",
                                    "unredacted_staff_header_name",
                                    mask_shape(v),
                                ))
            # Check data columns containing Party-/Entity- surrogates for unredacted staff full names
            surrogate_counts: dict[int, int] = {}
            str_counts: dict[int, int] = {}
            for r_idx, row in enumerate(rows):
                if r_idx == 0:
                    continue
                for c_idx, cell in enumerate(row):
                    if cell.value is None:
                        continue
                    sv = str(cell.value).strip()
                    if not sv or not any(ch.isalpha() for ch in sv):
                        continue
                    str_counts[c_idx] = str_counts.get(c_idx, 0) + 1
                    if re.match(r"^(?:Party|Entity)-[0-9A-Fa-f]{4,8}$", sv):
                        surrogate_counts[c_idx] = surrogate_counts.get(c_idx, 0) + 1
            for c_idx, scnt in sorted(surrogate_counts.items()):
                tot_s = str_counts.get(c_idx, 1)
                if scnt < 2 or (scnt / tot_s) < 0.25:
                    continue
                # Skip sheets/columns whose non-surrogate header indicates a non-person table
                col_hdr = ws.title + " " + " ".join(
                    str(rows[r][c_idx].value).strip()
                    for r in range(min(3, len(rows)))
                    if c_idx < len(rows[r])
                    and rows[r][c_idx].value is not None
                    and not str(rows[r][c_idx].value).strip().startswith(("Party-", "Entity-"))
                )
                if NON_PERSON_COL_HDR_RE.search(col_hdr):
                    continue
                for r_idx in range(1, len(rows)):
                    if c_idx >= len(rows[r_idx]):
                        continue
                    cell = rows[r_idx][c_idx]
                    if cell.value is None:
                        continue
                    v = str(cell.value).strip()
                    if v.startswith(("Party-", "Entity-")) or v.lower() in SYNTHETIC_PERSONAS:
                        continue
                    if FULL_PERSON_CELL_RE.match(v):
                        toks = {w.lower() for w in v.split()}
                        if not (toks & SAFE_HDR_WORDS):
                            out.append(AuditFinding(
                                rel_path,
                                f"sheet:{ws.title}!{cell.coordinate}",
                                "unredacted_staff_column_name",
                                mask_shape(v),
                            ))
            for r_idx, row in enumerate(rows):
                for c_idx, cell in enumerate(row):
                    if cell.value is None:
                        continue
                    s = str(cell.value).strip()
                    if not s:
                        continue
                    # Adjacent-cell credential check (right or below)
                    if CRED_LABEL_RE.match(s):
                        neighbors = []
                        if c_idx + 1 < len(row) and row[c_idx + 1].value is not None:
                            neighbors.append((row[c_idx + 1].coordinate, str(row[c_idx + 1].value).strip()))
                        if r_idx + 1 < len(rows) and c_idx < len(rows[r_idx + 1]) and rows[r_idx + 1][c_idx].value is not None:
                            neighbors.append((rows[r_idx + 1][c_idx].coordinate, str(rows[r_idx + 1][c_idx].value).strip()))
                        for ncoord, nval in neighbors:
                            if nval and not SAFE_CRED_VAL_RE.match(nval) and not nval.startswith("https://portal.meridiancap-example.test"):
                                out.append(AuditFinding(
                                    rel_path,
                                    f"sheet:{ws.title}!{cell.coordinate}->{ncoord}",
                                    "xlsx_adjacent_credential",
                                    mask_shape(nval),
                                ))
                    # Standalone partial real name adjacent to Party-XXXX
                    if len(s) <= 38 and PARTIAL_PARTY_CELL_RE.match(s):
                        out.append(AuditFinding(
                            rel_path,
                            f"sheet:{ws.title}!{cell.coordinate}",
                            "party_partial_real_name",
                            mask_shape(s),
                        ))
                    out.extend(scan_text(s, rel_path, f"sheet:{ws.title}!{cell.coordinate}"))
    finally:
        wb.close()
    return out


def _scan_ooxml_meta_and_text(data: bytes, suffix: str, rel_path: str) -> list[AuditFinding]:
    out: list[AuditFinding] = []
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            for name in zf.namelist():
                nl = name.lower()
                if nl == "docprops/core.xml":
                    txt = zf.read(name).decode("utf-8", errors="ignore")
                    m = NON_NEUTRAL_META_RE.search(txt)
                    if m:
                        out.append(AuditFinding(rel_path, name, "non_neutral_office_metadata", mask_shape(m.group(0))))
                elif nl.endswith(".xml") and (
                    nl.startswith("word/") or nl.startswith("ppt/slides/") or nl.startswith("ppt/notesslides/")
                ):
                    try:
                        root = ET.fromstring(zf.read(name))
                        txt = "\n".join("".join(p.itertext()) for p in root.iter() if p.tag.rpartition("}")[2] == "p")
                        out.extend(scan_text(txt, rel_path, name))
                        if nl.startswith("ppt/slides/"):
                            for tbl in root.iter():
                                if tbl.tag.rpartition("}")[2] != "tbl":
                                    continue
                                col0: list[str] = []
                                for tr in tbl:
                                    if tr.tag.rpartition("}")[2] != "tr":
                                        continue
                                    for tc in tr:
                                        if tc.tag.rpartition("}")[2] == "tc":
                                            col0.append(" ".join("".join(tc.itertext()).split()))
                                            break
                                party_cnt = sum(1 for v in col0 if re.match(r"^(?:Party|Entity)-[0-9A-Fa-f]{4,8}$", v))
                                if party_cnt < 2:
                                    continue
                                for r_i, v in enumerate(col0, start=1):
                                    if not v or v.startswith(("Party-", "Entity-")) or v.lower() in SYNTHETIC_PERSONAS:
                                        continue
                                    if FULL_PERSON_CELL_RE.match(v) or re.match(r"^[A-Z][a-z]{1,14}\s+[A-Z][a-z]{1,8}-[a-z]{2,12}$", v):
                                        toks = {w.lower() for w in re.findall(r"[A-Za-z]+", v)}
                                        if not (toks & SAFE_HDR_WORDS):
                                            out.append(AuditFinding(
                                                rel_path,
                                                f"{name}:row:{r_i}",
                                                "unredacted_staff_pptx_table_name",
                                                mask_shape(v),
                                            ))
                    except Exception:
                        pass
    except Exception:
        pass
    if suffix in (".xlsx", ".xlsm"):
        out.extend(_scan_xlsx_bytes(data, rel_path))
    return out


def _scan_pdf_bytes(data: bytes, rel_path: str) -> list[AuditFinding]:
    out: list[AuditFinding] = []
    try:
        reader = PdfReader(io.BytesIO(data))
        for idx, page in enumerate(reader.pages, start=1):
            try:
                txt = page.extract_text() or ""
            except Exception:
                txt = ""
            if txt:
                out.extend(scan_text(txt, rel_path, f"page:{idx}"))
    except Exception:
        pass
    return out


def _scan_csv_text(text: str, rel_path: str) -> list[AuditFinding]:
    out: list[AuditFinding] = []
    out.extend(scan_text(text, rel_path, "file"))
    try:
        for r_idx, row in enumerate(csv.reader(io.StringIO(text)), start=1):
            if r_idx > 5000:
                break
            for c_idx, val in enumerate(row, start=1):
                s = val.strip()
                if 8 <= len(s) <= 38 and PARTIAL_PARTY_CELL_RE.match(s):
                    out.append(AuditFinding(rel_path, f"row:{r_idx}:col:{c_idx}", "party_partial_real_name", mask_shape(s)))
                    return out  # report once per CSV to avoid spam
    except Exception:
        pass
    return out


def scan_file(path: Path, rel_path: str | None = None) -> list[AuditFinding]:
    rel = rel_path or path.name
    suffix = path.suffix.lower()
    out: list[AuditFinding] = []

    if path.name in SPECIMEN_DOCKET_PNGS:
        out.append(AuditFinding(rel, "file", "specimen_docket_png", "image/png"))
        return out

    data = path.read_bytes()

    if path.name in ("DATA_LICENSE.md", "DATA_CARD.md"):
        txt = data.decode("utf-8", errors="ignore")
        m = FALSE_CLEARANCE_RE.search(txt)
        if m:
            out.append(AuditFinding(rel, "file", "false_counsel_clearance_claim", mask_shape(m.group(0))))
        return out

    if suffix == ".py":
        txt = data.decode("utf-8", errors="ignore")
        if HARDCODED_BRAND_RULE_RE.search(txt):
            out.append(AuditFinding(rel, "file", "hardcoded_brand_regex_in_code", "hardcoded_partner_regex"))
        return out

    if suffix in (".docx", ".xlsx", ".pptx", ".docm", ".xlsm"):
        return _scan_ooxml_meta_and_text(data, suffix, rel)
    if suffix == ".pdf":
        return _scan_pdf_bytes(data, rel)
    if suffix == ".csv":
        return _scan_csv_text(data.decode("utf-8", errors="replace"), rel)
    if suffix in (".txt", ".md", ".eml", ".json", ".jsonl", ".toml", ".yaml", ".yml"):
        return scan_text(data.decode("utf-8", errors="replace"), rel, "file")
    return out


def walk_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        yield root
        return
    for parent, dirs, files in os.walk(root):
        dirs[:] = sorted(set(dirs) - SKIP_DIRS)
        for name in sorted(files):
            yield Path(parent) / name


def scan_tree(root: Path, *, skip_rollouts: bool = False) -> list[AuditFinding]:
    root = Path(root)
    findings: list[AuditFinding] = []
    for path in walk_files(root):
        rel = path.relative_to(root).as_posix() if root.is_dir() else path.name
        if skip_rollouts and "/rollouts/" in f"/{rel}":
            continue
        findings.extend(scan_file(path, rel))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extended release-review privacy audit gate.")
    parser.add_argument("path", type=Path)
    parser.add_argument("--skip-rollouts", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    findings = scan_tree(args.path, skip_rollouts=args.skip_rollouts)
    if args.json:
        print(json.dumps([f.__dict__ for f in findings], indent=2))
    else:
        for f in findings:
            print(f"FAIL {f.rel_path} [{f.location}] {f.rule} shape={f.masked_shape}")
        print(f"privacy_audit_gate findings={len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
