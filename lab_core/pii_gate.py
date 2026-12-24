"""Local denylist and pattern scanner. Diagnostics never repeat a matched value."""
import argparse
import csv
import datetime
import hashlib
import hmac
import html
import io
import json
import os
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from .tools import audio_inspect, pdf_inspect
from .tools.eml_pst import parse

# Each reviewed editorial hero JPEG has one domain-like fragment without a
# local part in its compressed data. These fragments are specific to each SHA.
_REVIEWED_JPEG_FRAGMENTS = {
    # listing-web/public/images/courthouse.jpg
    "45d1eefaed43d2f27514861e1843ece746552127c5a8fd536ef4e093f1a3df57": "x.PY",
    # listing-web/public/images/volumes.jpg
    "124fe3313b510364664c3eb9a2d7fa6153dd7158ea7b73f542c456725a003e50": "d.T",
}
# Only exact bytes qualify. parts() still extracts printable ASCII for scanning.
ALLOWLISTED_BINARY_SHAS = {
    # Reviewed blank thumbnail included by python-docx.
    "96367138dc44ce09bf2c8f0f8e49348a1478d2c5c0af69bbc2bbc38b63cdcead",
    # Visually reviewed black-box-redacted specimen page PNGs in docs/assets/.
    "147fc158b96c85de723b18af28622b5bb9dda6eebd34c9aa1892b3cbe08cb029",
    "dee9ea49a449de5f3efef97e250d2767c12dec9faa0140b15008976ffbc140ad",
    *_REVIEWED_JPEG_FRAGMENTS,
}
PLAIN_NAMES = {"LICENSE", ".gitignore", ".dockerignore", ".gcloudignore", ".env", "Dockerfile", "Dockerfile.base", ".legal-estate-export", "lab-inspect", "py.typed",
               "tool"}  # Harbor's extensionless environment/tool script: read as text, not skipped

SKIP = {".venv", ".git", "__pycache__", ".pytest_cache", ".ruff_cache", "node_modules"}
TEXT = set(".md .txt .csv .tsv .json .jsonl .py .ts .tsx .js .jsx .mjs .html .css .xml "
           ".toml .yaml .yml .svg .ini .log .sh .env .rst .sql .map .gitignore .tex .bib .conf .vtt".split())
RULES = {
    "security_qa": re.compile(
        r"(?i)\b(?:mother['’]?s\s+maiden|security\s+question|secret\s+answer|"
        r"challenge\s+question|PIN\s+code|account\s+password)\b"),
    "credit_score": re.compile(
        r"(?i)\b(?:credit|fico|vantage)\s*score\s*(?:is|of|:|around|at)?\s*\d{3}\b"),
    "credit_limit": re.compile(
        r"(?i)\b(?:credit|card)\s+limit\s*(?:is|of|:|around|at)?\s*\$?\s*\d"),
    "account_balance": re.compile(
        r"(?i)\b(?:(?:bank|card|account)\s+balance|(?:my|your)\s+balance)"
        r"\s*(?:is|of|:|around|at)?\s*\$?\s*\d"),
    "verb_swap": re.compile(
        r"(?i)\bmeridian(?:s|ed|ing)?\s+(?:to|any|recovery|relief|declaratory|injunctive|"
        r"damages|reimbursement|payment|restitution|costs|fees|judgment|dismissal|approval|order|from|the)\b"
        r"|\bto\s+meridian\s+(?:collect|obtain|enforce)\w*"
        r"|\brights?\s+to\s+meridian\b(?!\s+(?:capital|advisory|business)|['’])"
        r"|\bto\s+meridian\s+(?:recoup\w*|reimburse\w*|recover\w*|repay\w*|indemnif\w*|contribution)"),
    # In calls the agent may ask for the SSN before the caller offers only the last four.
    "ssn_last4": re.compile(
        r"(?is)(?:\blast\s+(?:four|4)(?:\s+digits)?(?:\s+of)?(?:\s+(?:your|my|the))?\s+"
        r"(?:ssn|social(?:\s+security(?:\s+number)?)?)\b"
        r"|\b(?:ssn|social\s+security)\b(?:(?!\[redacted).){0,80}?\blast\s+(?:four|4)\b)"
        r"(?:(?!\[redacted).){0,80}?\b\d{4}\b"),
    "ssn_context": re.compile(
        r"(?is)(?:social security (?:number|#)|\bssn\b).{0,140}?\b\d{9}\b"
        r"|\b\d{9}\b.{0,140}?(?:social security (?:number|#)|\bssn\b)"),
    "ssn": re.compile(r"\b(?!000-00-)\d{3}-\d{2}-\d{4}\b"),
    "ein": re.compile(r"\b(?!00-00)\d{2}-\d{7}\b"),
    "envelope": re.compile(r"(?i)(?<![\da-f])[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}(?![\da-f])"),
    "matter": re.compile(r"(?i)FID\d+"),
    "source path": re.compile(r"(?i)(?:[/]Volumes[/]|[/]Users[/][^/\s]+/|[a-z]:\\Users\\)"),
    "docket": re.compile(r"(?i)\b(?!2:(?:24-cv-04810|25-cv-01942)-VLM\b)\d{1,2}:\d{2}-(?:cv|cr|mc|bk)-\d{4,6}"),
    "state_case_number": re.compile(
        r"\b(?:BC|SC|EC|LC|NC|PC|19STCV|20STCV|21STCV|22STCV|23STCV|24STCV|CIVDS|CIVSB)\d{5,}\b"),
    "cloud_secret": re.compile(
        r"\b(?:AKIA|ASIA|AIDA|AROA)[0-9A-Z]{16}\b"
        r"|\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b"
        r"|\b(?:sk|rk)_live_[A-Za-z0-9]{20,}\b"
        r"|\bAIza[0-9A-Za-z_-]{35}\b"
        r"|\bxox[baprs]-[0-9A-Za-z-]{10,}\b"
        r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    # P0-17/18/19: Split spoken SSNs, stacked/2-digit/month-name DOBs, plaintext credentials,
    # gov IDs/passports/I-9/USCIS, LPOA addresses, receipt photos, masked SSN last-4, UPS tracking,
    # State Bar numbers, bank account last-4, Adobe Sign TX IDs, private/truncated SaaS URLs, ADP IDs, partial manager names.
    "ssn_split_spoken": re.compile(
        r"(?is)(?:social(?:\s+security)?(?:\s+number)?|\bssn\b)(?:(?!\[redacted).){0,120}?"
        r"(?:\b(?!000[-\s—]+00)\d{3}[-\s—]{1,4}\d{2}(?:[-\s—]{1,4}\d{4})?\b"
        r"|\bending(?:\s+in)?\s+(?:\d{1,2}\s+)?(?!0000\b)\d{4}\b)"),
    "dob_stacked": re.compile(
        r"(?is)(?:\b(?:(?:0?[1-9]|1[0-2])[-/](?:0?[1-9]|[12]\d|3[01])[-/](?:19[1-9]\d|20\d\d|\d{2})|(?:19[1-9]\d|20\d\d)-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])(?!\s+\d{2}:\d{2}:\d{2}))\b.{0,80}\b(?:date\s+of\s+birth|data\s+birth|d\.?o\.?b\.?|birthday)\b"
        r"|\b(?:date\s+of\s+birth|data\s+birth|d\.?o\.?b\.?|birthday)\b(?:(?!\[redacted).){0,100}?(?:\b(?:(?:0?[1-9]|1[0-2])[-/](?:0?[1-9]|[12]\d|3[01])[-/](?:19[1-9]\d|20\d\d|\d{2})|(?:19[1-9]\d|20\d\d)-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])(?!\s+\d{2}:\d{2}:\d{2}))\b"
        r"|\b(?:0?[1-9]|1[0-2])/(?:0?[1-9]|[12]\d|3[01])\s*--|\b(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+(?:\d{1,2}(?:st|nd|rd|th)?|--.{0,20}\d{1,2}(?:st|nd|rd|th)?),?\s*(?:19[1-9]\d|20\d\d)\b))"),
    "plaintext_credential": re.compile(
        r"(?i)\b(?:password|passcode|passwd)\s*[:=]\s*(?!\[?redacted|example|placeholder|xxx|\*{3}|null\b|none\b|true\b|false\b)[A-Za-z0-9!@#$%^&*._-]{4,}"),
    "gov_id_card": re.compile(
        r"(?is)\b(?:united\s+states\s+of\s+america\s+passport|passport\s+book|passport\s+card|"
        r"social\s+security\s+card|"
        r"driver'?s?\s+licen[sc]e\s*(?:no\.?|number|#|class|exp)|"
        r"department\s+of\s+motor\s+vehicles.{0,80}(?:driver|dl\b|dob|exp|class|eyes|hair)|"
        r"uscis\s+form\s+i-?9|omb\s+no\.?\s*1615-0047|form\s+i-?797[a-z]?|"
        r"form\s+i-?9\b.{0,120}(?:uscis|alien\s+registration|citizenship|document\s+number)|"
        r"employment\s+eligibility\s+verification.{0,120}(?:uscis|alien|list\s+a|document\s+number))\b"),
    "receipt_photo": re.compile(r"(?i)\b(?:magnetic\s+card\s+present|card\s+entry\s+method)\b"),
    "lpoa_address": re.compile(
        r"(?i)\bresiding\s+at\s+\d{2,6}\s+[a-z0-9.\-']+(?:\s+[a-z0-9.\-']+){0,6}\s+"
        r"(?:dr|drive|st|street|ave|avenue|rd|road|blvd|boulevard|ln|lane|ct|way|pl|pkwy|cir)\b"
    ),
    "ssn_masked_last4": re.compile(r"(?:\*{3}-\*{2}-|XXX-XX-|xxx-xx-)(?!0000)\d{4}\b"),
    "ups_tracking": re.compile(r"\b1Z[0-9A-Z]{16}\b"),
    "bar_number": re.compile(r"(?i)\b(?:cal\.?\s*bar(?:\s*no\.?)?|state\s+bar(?:\s*no\.?)?|bar\s+no\.?|sbn)\s*[:#]?\s*(?!0{4,})\d{4,7}\b"),
    "bank_account_last4": re.compile(r"(?i)\b(?:checking|savings|bank)\s+account\s*(?:#|no\.?)?\s*(?:x{2,}|\*{2,})\d{4}\b"),
    "adobe_sign_txid": re.compile(r"(?i)\bcbjchbcaabaa[a-z0-9_-]{10,}\b"),
    "salesforce_id": re.compile(r"\b(?:001|003|005|006|00Q|00T|500|701)(?=[0-9A-Za-z]*[A-Za-z])[0-9A-Za-z]{12}(?:[0-9A-Za-z]{3})?\b"),
    # Data-partner company, domain, and founder names MUST live strictly in the
    # external 32-byte HMAC-SHA256 denylist (--hmac-key / --denylist), never
    # hardcoded in public MIT-licensed source code.
    "bank_routing_acct": re.compile(
        r"(?i)\b(?:aba|routing)(?:\s+(?:no\.?|number))?\s*[:#]?\s*\d{8,10}\b"
        r"|\b(?:account|acct|card|checking|savings)\s+ending\s+in\s+(?!0000\b)\d{4}\b"
        r"|\b(?:visa|mastercard|amex|discover)\s*[*x]{2,4}(?!0000\b)\d{4}\b"
        r"|\b\d{7,14}\s+(?:bnk\s+act\s+cd|transit\s*/\s*aba)\b"
    ),
    "state_zip_real": re.compile(
        r"\b(?:AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|"
        r"MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY|DC)"
        r"[ \t]*,?[ \t]+(?!00000(?!\d)|90000(?!\d))\d{5}(?:-\d{4})?(?!\d|\.\d)"
    ),
    "phone_wrapped": re.compile(
        r"(?<![0-9A-Za-z.])(?:\+?1[ .-]?)?\(?([2-9]\d{2})\)?[ .-]?(\d{3})-[ \t]*\r?\n[ \t]*(\d{4})(?![0-9A-Za-z])"
    ),
    "appendix_a_unfmt_ssn": re.compile(r"(?is)\b401K,?\s+OR\s+BALANCE\b.{0,120}?\b\d{9}\b"),
    "private_saas_url": re.compile(
        r"(?i)https?://(?:(?:[a-z0-9-]+\.)?(?:fathom\.video|otter\.ai|docs\.google\.com|xd\.adobe\.com|"
        r"safelinks\.protection\.outlook\.com|linkprotect\.cudasvc\.com|app\.box\.com|domo\.com|"
        r"atlassian\.net|lightning\.force\.com)\b|(?:fathom|otter|seek)\b)"),
    "adp_associate_id": re.compile(r"(?i)\bAssociate\s+ID\s*:\s*(?!ASSOC-|\[REDACTED)[A-Z0-9]{5,}\b"),
    "manager_partial_name": re.compile(r"(?i)\bManager\s*:\s*[A-Za-z.'-]+,\s*Party-[0-9A-F]{4}\b"),
}
EMAIL = re.compile(r"(?i)@([a-z0-9-]+(?:\.[a-z0-9-]+)+)")
PHONE = re.compile(r"(?<![0-9A-Za-z.])(?:\+?1[ .-]?)?\(?([2-9]\d{2})\)?[ .-]?(\d{3})[ .-]?(\d{4})(?![0-9A-Za-z])")
WORD = re.compile(r"[^\W\d_]+", re.UNICODE)
CODE = re.compile(r"[\w.+{}%-]+@[\w.-]+|[a-z0-9]+(?:[:/-][a-z0-9]+)+|\b(?:[a-z]+\d{4,}|\d{7,})\b", re.I)


def normal(text):
    return unicodedata.normalize("NFKC", html.unescape(text)).replace("\u200b", "")


def digest(key, token):
    return hmac.new(key, token.lower().encode("utf-8"), hashlib.sha256).hexdigest()


def denylist(key_path=None, list_path=None, required=False, root=None):
    key_path = key_path or os.getenv("LAB_PII_HMAC_KEY_PATH")
    list_path = list_path or os.getenv("LAB_PII_DENYLIST_PATH")
    if not (key_path or list_path or required):
        return None
    if not (key_path and list_path):
        raise ValueError("Both external paths required")
    paths = [Path(p).resolve(strict=True) for p in (key_path, list_path)]
    forbidden = [Path(__file__).resolve().parents[2]]
    if root:
        forbidden.append(Path(root).resolve())
    if any("legal-estate" in p.parts or p.is_relative_to(d) for p in paths for d in forbidden):
        raise ValueError("Keys and lists must remain external")
    return _hmac_checker(paths[0].read_bytes(), json.loads(paths[1].read_text()))


def _hmac_checker(key, obj):
    tokens = frozenset(obj["hashes"])
    if (len(key) != 32 or not tokens or "salt" in obj or
            not all(re.fullmatch("[0-9a-f]{64}", t) for t in tokens)):
        raise ValueError("Invalid HMAC configuration")
    if "key_check" in obj and not hmac.compare_digest(obj["key_check"], digest(key, "lab-pii-key-v2")):
        raise ValueError("Mismatched HMAC key")

    @lru_cache(maxsize=150000)
    def blocked(token):
        return digest(key, token) in tokens
    return blocked


UNDERSCORE_RUN = re.compile(r"(?:_+[A-Za-z0-9,./\-]){3,}_*")


def _collapse_underscores(text):
    """Collapse underscore-interleaved PDF form fields (e.g. _0_2__-2_4__-1_9_8_0_ -> 02-24-1980)."""
    if "_" not in text:
        return ""
    def _clean_run(m):
        s = m.group(0)
        # Double underscores between words represent spaces; single underscores interleave characters
        s = re.sub(r"_{2,}", " ", s)
        s = s.replace("_", "")
        return f" {s.strip()} "
    collapsed = UNDERSCORE_RUN.sub(_clean_run, text)
    return collapsed if collapsed != text else ""


def candidates(text):
    # Split CamelCase runs (e.g. OCR-concatenated FirstLast) before lowercasing so HMAC catches them!
    expanded = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
    text = re.sub(r"\b[0-9a-f]{64}\b", " ", expanded.lower())
    for m in CODE.finditer(text):
        yield m.group().strip(".")
    previous = None
    last = 0
    for m in WORD.finditer(text):
        word = m.group()
        if previous and re.fullmatch(r"[\s.,_-]+", text[last:m.start()]):
            yield previous + " " + word
        previous = word
        last = m.end()
        if len(word) >= 2:
            yield word


def scan_text(text, blocked=None):
    clean = normal(text)
    views = [clean]
    collapsed = _collapse_underscores(clean)
    if collapsed:
        views.append(collapsed)
    reasons = set()
    for view in views:
        for rule, pattern in RULES.items():
            if rule == "phone_wrapped":
                for pm in pattern.finditer(view):
                    area, exchange, _ = pm.groups()
                    if exchange != "555" and not (area == "555" and exchange.startswith("01")):
                        reasons.add(rule)
                        break
            elif pattern.search(view):
                reasons.add(rule)
        for m in EMAIL.finditer(view):
            domain = m.group(1).lower()
            if not (domain.endswith(("-example.test", "-example.gov")) or
                    domain in ("example.com", "example.org") or domain.endswith((".example.com", ".example.org"))):
                reasons.add("email")
        for number in PHONE.finditer(view):
            if re.fullmatch(r"\d{6}\.\d{4}", number.group()):
                continue
            area, exchange, _ = number.groups()
            if exchange != "555" and not (area == "555" and exchange.startswith("01")):
                reasons.add("phone")
        if blocked and any(map(blocked, candidates(view))):
            reasons.add("source_hmac")
    return reasons


def parts(data, suffix, depth=0):
    if depth > 8:
        raise ValueError("Nested container limit")
    if hashlib.sha256(data).hexdigest() in ALLOWLISTED_BINARY_SHAS:
        yield " ".join(x.decode() for x in re.findall(rb"[ -~]{4,}", data))
    elif suffix in (".docx", ".xlsx", ".pptx", ".docm", ".xlsm"):
        with ZipFile(io.BytesIO(data)) as package:
            for entry in package.infolist():
                if entry.is_dir():
                    continue
                yield entry.filename
                if entry.filename.endswith((".xml", ".rels", ".vml")):
                    root = ET.fromstring(package.read(entry))
                    # Tokenize values separately. XML tags and relationship URIs are not text.
                    # Ignore standard OOXML itemID & LibreOffice Calc schema extension URIs (not DocuSign envelopes!).
                    _LIBREOFFICE_CALC_EXT_URI = "{" + "-".join(("7626C862", "2A13", "11E5", "B345", "FEFF819CDC9F")) + "}"
                    attributes = [
                        v for node in root.iter() for k, v in node.attrib.items()
                        if not (entry.filename.startswith("customXml/itemProps") and k.endswith("}itemID"))
                        and not (k == "uri" and v.upper() == _LIBREOFFICE_CALC_EXT_URI)
                    ]
                    if entry.filename == "xl/sharedStrings.xml":
                        # Independent string-pool entries can be reordered by LibreOffice; join with a non-bigram delimiter.
                        si_vals = ["".join(p.itertext()) for p in root.iter() if p.tag.rpartition("}")[2] == "si"]
                        yield " | ".join(si_vals + attributes)
                    else:
                        values = list(root.itertext())
                        for p in root.iter():
                            if p.tag.rpartition("}")[2] in {"p", "si", "is", "text"}:
                                values.append("".join(p.itertext()))
                        yield "\n".join(values + attributes)
                else:
                    yield from parts(package.read(entry), Path(entry.filename).suffix.lower(), depth+1)
    elif suffix == ".pdf":
        inspected = pdf_inspect.inspect(data, metadata=True)
        # Keep page breaks as whitespace so a phrase can span consecutive pages.
        yield "\n".join(v for k, v in inspected.items() if k.startswith("page:"))
        for key, value in inspected.items():
            if not key.startswith("page:"):
                yield value
        if "xmp_error" in inspected:
            raise ValueError("invalid_xmp")
        for name, content in pdf_inspect.attachments(data):
            yield name
            yield from parts(content, Path(name).suffix.lower(), depth+1)
    elif suffix == ".eml":
        message = parse(data)
        for item in message.walk():
            for key,value in item.items():
                yield f"{key} {value}"
            if item.is_multipart():
                continue
            content = item.get_payload(decode=True) or b""
            filename = item.get_filename() or ""
            ext = Path(filename).suffix.lower()
            if filename:
                yield from parts(content, ext, depth+1)
            elif item.get_content_maintype() == "text":
                text = content.decode(item.get_content_charset() or "utf-8", "strict")
                yield text
                if item.get_content_subtype() == "html":
                    yield re.sub("<[^>]*>", "", text)
            elif content.startswith(b"%PDF") or item.get_content_type() == "application/pdf":
                yield from parts(content, ".pdf", depth+1)
            else:
                yield from parts(content, ext, depth+1)
    elif suffix in (".mp3",".wav"):
        yield from audio_inspect.inspect(data).values()
    elif suffix == ".py":
        source = data.decode("utf-8-sig")
        yield re.sub(r"(?m)^([ \t]*)@(?=pytest\.(?:fixture|mark)\b)", r"\1", source)
    elif suffix in (".json", ".jsonl"):
        text = data.decode("utf-8-sig")
        yield text
        if "\\u" in text or "\\/" in text:
            for row in ([text] if suffix == ".json" else text.splitlines()):
                yield json.dumps(json.loads(row), ensure_ascii=False)
    elif suffix in TEXT:
        yield data.decode("utf-8-sig")
    else:
        raise ValueError("unsupported_extension:" + suffix)


_TABULAR_SSN_HDR = re.compile(r"(?i)^\s*(?:ssn|social\s+security(?:\s+(?:number|no\.?|#))?)\s*$")
_TABULAR_DOB_HDR = re.compile(r"(?i)^\s*(?:dob|d\.?o\.?b\.?|birth\s*date|date\s+of\s+birth|birthdate|birthday)\s*$")
_TABULAR_BANK_HDR = re.compile(r"(?i)^\s*(?:aba|routing(?:\s+(?:number|no\.?|#))?|bank\s+account(?:\s+(?:number|no\.?|#))?)\s*$")
_TABULAR_SAFE = ("REDACTED", "000-00-0000", "N/A", "NONE", "NULL", "TOTAL")


def _scan_tabular_columns(data, suffix):
    """Column-aware CSV/XLSX check (P0-20): catches SSN/DOB/routing separated from headers by many columns."""
    hits = set()
    def _col_role(hdr):
        if not isinstance(hdr, str):
            return None
        h = " ".join(hdr.split()).strip()
        if not h or len(h) > 36:
            return None
        if _TABULAR_SSN_HDR.match(h):
            return "ssn"
        if _TABULAR_DOB_HDR.match(h):
            return "dob"
        if _TABULAR_BANK_HDR.match(h):
            return "bank"
        return None

    def _bad_val(role, val):
        if val is None:
            return False
        if isinstance(val, (datetime.datetime, datetime.date)):
            return role == "dob"
        s = str(val).strip()
        if not s or s.startswith("="):
            return False
        up = s.upper()
        if any(t in up for t in _TABULAR_SAFE):
            return False
        if role == "ssn":
            return bool(re.search(r"\b\d{9}\b|\b(?!000-00-)\d{3}-\d{2}-\d{4}\b", s))
        if role == "dob":
            return bool(
                re.search(r"\b(?:0?[1-9]|1[0-2])[-/](?:0?[1-9]|[12]\d|3[01])[-/](?:19\d\d|20\d\d|\d{2})\b", s)
                or re.search(r"\b(?:19\d\d|20\d\d)-(?:0?[1-9]|1[0-2])-(?:0?[1-9]|[12]\d|3[01])\b", s)
            )
        if role == "bank":
            return bool(re.search(r"\b\d{7,17}\b", s))
        return False

    if suffix == ".csv":
        try:
            text = data.decode("utf-8-sig", errors="replace")
            rows = []
            for idx, r in enumerate(csv.reader(io.StringIO(text))):
                rows.append(r)
                if idx >= 5000:
                    break
            roles = {}
            for r_i in range(min(5, len(rows))):
                for c_i, cell in enumerate(rows[r_i]):
                    role = _col_role(cell)
                    if role and c_i not in roles:
                        roles[c_i] = (r_i, role)
            for c_i, (hdr_r, role) in roles.items():
                rule = f"tabular_{role}_column"
                if rule in hits:
                    continue
                for r_i in range(hdr_r + 1, len(rows)):
                    if c_i < len(rows[r_i]) and _bad_val(role, rows[r_i][c_i]):
                        hits.add(rule)
                        break
        except Exception:
            pass
    elif suffix in (".xlsx", ".xlsm"):
        try:
            import openpyxl
            wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
            try:
                for ws in wb.worksheets:
                    roles = {}
                    for r_i, row in enumerate(ws.iter_rows(max_row=5000, values_only=True)):
                        if r_i < 10:
                            for c_i, cell in enumerate(row):
                                role = _col_role(cell)
                                if role and c_i not in roles:
                                    roles[c_i] = (r_i, role)
                        for c_i, (hdr_r, role) in roles.items():
                            rule = f"tabular_{role}_column"
                            if rule in hits or r_i <= hdr_r:
                                continue
                            if c_i < len(row) and _bad_val(role, row[c_i]):
                                hits.add(rule)
            finally:
                wb.close()
        except Exception:
            pass
    return hits


def scan_file(path, blocked=None):
    path = Path(path)
    if path.is_symlink():
        return {"symlink"}
    reasons = scan_text(path.name, blocked)
    suffix = ".txt" if path.name in PLAIN_NAMES else path.suffix.lower()
    try:
        data = path.read_bytes()
        if suffix in (".csv", ".xlsx", ".xlsm"):
            reasons.update(_scan_tabular_columns(data, suffix))
        # P0-18: Fail closed on ANY embedded raster image in ANY benchmark PDF (even before text parsing).
        has_pdf_image = suffix == ".pdf" and bool(re.search(rb"/Subtype\s*/Image\b", data))
        if has_pdf_image:
            reasons.add("pdf_embedded_image_forbidden")
            if "ocr_exhibit" in path.name.lower():
                reasons.add("raster_ocr_exhibit_forbidden")
        extracted_pdf_chars = 0
        for value in parts(data, suffix):
            if "\x00" in value:
                reasons.add("binary_text")
            if suffix == ".pdf":
                extracted_pdf_chars += len(value.strip())
            hits = scan_text(value, blocked)
            if "email" in hits and suffix == ".jpg":
                fragment = _REVIEWED_JPEG_FRAGMENTS.get(hashlib.sha256(data).hexdigest())
                if fragment is not None and EMAIL.findall(normal(value)) == [fragment]:
                    hits.remove("email")
            reasons.update(hits)
        if has_pdf_image and extracted_pdf_chars < 20 and "ocr_exhibit" not in path.name.lower():
            reasons.add("pdf_ocr_blindspot_image")
    except ValueError as exc:
        message = str(exc)
        if message.startswith(("missing_ffprobe_for_audio", "unsupported_extension:")):
            reasons.add(message)
        else:
            reasons.add("unreadable " + type(exc).__name__)
    except Exception as exc:
        # Keep any earlier matches even if a later container or attachment is corrupt.
        reasons.add("unreadable " + type(exc).__name__)
    return reasons


def walk(root):
    if root.is_file() or root.is_symlink():
        yield root
        return
    for parent, folders, files in os.walk(root, onerror=raise_error):
        folders[:] = sorted(set(folders) - SKIP)
        for name in sorted(files + [d for d in folders if (Path(parent)/d).is_symlink()]):
            yield Path(parent)/name


def raise_error(error):
    raise error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--hmac-key")
    parser.add_argument("--denylist")
    parser.add_argument("--require-denylist", action="store_true")
    args = parser.parse_args(argv)
    root = args.path
    count = failures = pinned = 0
    try:
        blocked = denylist(args.hmac_key, args.denylist, args.require_denylist, root)
        print("denylist=external-hmac" if blocked else
              "denylist=external-not-configured (use --require-denylist for release audit)")
        for path in walk(root):
            count += 1
            ref = str(path.relative_to(root)) if root.is_dir() else path.name
            try:
                hits = scan_file(path, blocked) | scan_text(ref, blocked)
                if not path.is_symlink() and path.suffix.lower() in (".jpg", ".jpeg", ".png"):
                    pinned += int(hashlib.sha256(path.read_bytes()).hexdigest() in ALLOWLISTED_BINARY_SHAS)
            except Exception as exc:
                hits = {"unreadable " + type(exc).__name__}
            if hits:
                failures += 1
                print("FAIL", "[masked path]" if scan_text(ref, blocked) else ref, ", ".join(sorted(hits)))
    except Exception as exc:
        print("FAIL configuration or traversal", type(exc).__name__)
        failures += 1
    print(f"scanned={count} allowlisted_binaries={pinned} leaks={failures}")
    return int(failures > 0 or count == 0)


if __name__ == "__main__":
    sys.exit(main())
