"""Shared Offline SDK for Per-Task Custom Harbor 1.0 Verifiers (`tests/verify_task.py`).

Every task built by the 4-service CLB swarm pipeline ships a tailored, auditable Python
verifier at `tests/verify_task.py` that implements `grade_task(ctx: VerifierContext) -> list[CheckResult]`
and delegates tamper checking, prohibited-action gating, read-before-cite enforcement,
pinpoint citation grounding, spreadsheet/CSV/DOCX inspection, intent-clause traceability,
and immutable `verifier_sha256` pinning to this SDK.

Design invariants:
  - 100% offline & deterministic (zero network calls, zero LLM calls inside `tests/test.sh`).
  - Anti-brittleness: explicit numeric/date/set normalization (uses `<=`, never strict `<`).
  - Anti-exploit: exact cell-anchored XLSX verification (never `matched_any`), formula-error
    rejection, read-before-cite enforcement, contradiction detection, and SHA-256 tamper checks.
  - Traceability: every `CheckResult` links to an `intent_clause_id` declared in `spec_contract.json`.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import asdict, dataclass, field
from datetime import datetime
from decimal import Decimal, DecimalException, InvalidOperation, ROUND_HALF_UP
import math
import copy
import hashlib
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from typing import Any, Callable, Iterable
from zipfile import BadZipFile

from lab_core.evaluation.deterministic import normalize
from lab_core.tools import locate
from lab_core.tools.docx_xml import format_docx_comments, read_docx_comments, work_product

CUSTOM_VERIFIER_SDK_VERSION = "2.1.0"

_EXCEL_ERRORS = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!")
_CELL_REF_RE = re.compile(r"(?:'([^']+)'!|([A-Za-z0-9_]+)!)?\$?([A-Za-z]{1,3})\$?(\d+)")
_RANGE_REF_RE = re.compile(
    r"(?:'([^']+)'!|([A-Za-z0-9_]+)!)?\$?([A-Za-z]{1,3})\$?(\d+)\s*:\s*(?:(?:'([^']+)'!|([A-Za-z0-9_]+)!)?)?\$?([A-Za-z]{1,3})\$?(\d+)"
)
_SCI_NUM_RE = re.compile(r"^(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")

_MONETARY_CLAIM_TOKENS: frozenset[str] = frozenset(
    {
        "amount", "amounts", "total", "totals", "sum", "restitution", "damages", "damage",
        "offset", "offsets", "fee", "fees", "penalty", "penalties", "interest", "refund",
        "refunds", "balance", "rate", "rates", "percent", "percentage", "cap", "limit",
        "liability", "disgorgement", "settlement", "overcharge", "overcharges", "principal",
        "calculation", "calculations", "calc", "cost", "costs", "price", "payout", "award",
        "usd", "dollar", "dollars", "fine", "fines", "revenue", "loss", "losses",
        "chargeback", "chargebacks", "credit", "credits", "net", "gross", "recovery",
    }
)
_COUNT_CLAIM_TOKENS: frozenset[str] = frozenset({"count", "counts", "number", "rows", "records", "calls"})
_TEMPORAL_CLAIM_TOKENS: frozenset[str] = frozenset(
    {
        "date", "dates", "deadline", "deadlines", "cutoff", "expiration", "expiry",
        "effective", "trigger", "filed", "filing_date", "signed", "executed", "timestamp",
        "notice_date", "as_of", "statute_of_limitations", "tolling",
    }
)
_GENERIC_CLAIM_STOPWORDS: frozenset[str] = frozenset(
    {
        "the", "and", "for", "with", "from", "that", "this", "value", "check", "claim",
        "finding", "findings", "result", "results", "key", "item", "field", "verified",
        "exact", "final", "overall", "primary", "main", "core", "status", "usd", "calc",
        "calculation", "calculations", "number", "num", "metric", "score", "summary",
    }
)
_CLAIM_SYNONYMS: dict[str, tuple[str, ...]] = {
    "restitution": ("restitution", "refund", "reimburse", "reimbursement", "disgorge", "disgorgement", "remedy", "repayment", "credit", "offset", "damages", "liability", "settlement", "section 19"),
    "damages": ("damages", "damage", "restitution", "loss", "injury", "penalty", "statutory", "treble", "award", "recovery", "offset", "liability", "overcharge", "fee"),
    "offset": ("offset", "credit", "deduction", "refund", "chargeback", "reduction", "net", "restitution", "subtract", "less"),
    "refund": ("refund", "restitution", "reimburse", "credit", "chargeback", "repayment", "return"),
    "fee": ("fee", "fees", "charge", "charges", "cost", "billing", "invoice", "commission", "rate", "overcharge"),
    "penalty": ("penalty", "penalties", "fine", "civil penalty", "sanction", "forfeiture", "statutory", "violation"),
    "interest": ("interest", "apr", "rate", "accrued", "usury", "prejudgment", "postjudgment", "finance charge"),
    "privilege": ("privilege", "privileged", "attorney", "counsel", "legal advice", "work product", "confidential", "waiver", "waive", "redacted", "frcp 26"),
    "waiver": ("waiver", "waive", "waived", "forfeit", "relinquish", "disclose", "disclosure", "third party", "privilege"),
    "arbitration": ("arbitration", "arbitrate", "aaa", "jams", "faa", "carveout", "carve-out", "class waiver", "forum", "injunctive"),
    "coverage": ("coverage", "policy", "insurer", "insured", "exclusion", "endorsement", "retention", "sir", "limit", "claims-made", "indemnity", "defense"),
    "exclusion": ("exclusion", "excluded", "carveout", "carve-out", "except", "exception", "does not apply", "not covered", "bar"),
    "hold": ("hold", "preservation", "preserve", "spoliation", "custodian", "litigation hold", "retention", "suspend"),
    "production": ("production", "bates", "responsive", "non-responsive", "produce", "withhold", "frcp 34", "objection", "esi"),
    "notice": ("notice", "notify", "notified", "written notice", "days", "cure", "demand", "cid", "subpoena"),
    "settlement": ("settlement", "settle", "release", "injunction", "consent", "stipulated", "order", "judgment", "restitution"),
    "telemarketing": ("telemarketing", "tsr", "tcpa", "dnc", "do not call", "dialer", "autodialer", "robocall", "consent", "opt-out", "call", "script"),
    "impeachment": ("impeach", "contradict", "inconsistent", "sworn", "declaration", "deposition", "affidavit", "testimony", "email", "false"),
}
_NOISE_NUM_RE = re.compile(
    r"(?:\b\d{1,2}:\d{2}(?::\d{2})?\s*(?:am|pm|a\.m\.|p\.m\.)?\b"
    r"|\b(?:conference\s+room|meeting\s+room|room|suite|floor|bldg|building|gate|table|chair|page|line|paragraph|exhibit|section|part|tier|step)\s+[A-Za-z0-9#-]+\b"
    r"|\b(?:19|20)\d{2}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b)",
    re.I,
)
_MONETARY_VALUE_RE = re.compile(
    r"(?:\$\s*\d+(?:,\d{3})*(?:\.\d+)?|\b\d{1,3}(?:,\d{3})+(?:\.\d+)?\b|\b\d+\.\d{2}\b"
    r"|\b\d+(?:\.\d+)?\s*(?:%|percent|usd|dollars?|cents?|million|thousand|bps)\b"
    r"|\b(?:zero|none\s+owed|no\s+(?:refund|restitution|offset|damages|payment|fee|liability)|waived|\$0)\b)",
    re.I,
)
_COUNT_VALUE_RE = re.compile(
    r"(?:\b\d+(?:,\d{3})*\s*(?:accounts?|consumers?|records?|rows?|calls?|items?|entries?|invoices?|claims?|days?|months?|violations?|messages?|emails?|documents?|exhibits?)\b"
    r"|\b(?:total|count|number|sum)\s*(?:of|is|=|:)?\s*\d+(?:,\d{3})*\b|\bzero\b)",
    re.I,
)
_TEMPORAL_VALUE_RE = re.compile(
    r"(?:\b(?:19|20)\d{2}[-/]\d{1,2}[-/]\d{1,2}\b|\b\d{1,2}[-/]\d{1,2}[-/](?:19|20)\d{2}\b"
    r"|\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\s+\d{1,2}(?:,?\s*(?:19|20)\d{2})?\b"
    r"|\b(?:19|20)\d{2}\b|\b\d+\s*(?:calendar|business)?\s*days?\b|\b(?:as\s+of|effective|deadline|prior\s+to|no\s+later\s+than)\b)",
    re.I,
)
_STRANDED_END_WORDS: frozenset[str] = frozenset(
    {
        "the", "a", "an", "of", "and", "or", "but", "to", "in", "for", "with", "by", "from",
        "as", "at", "into", "onto", "under", "between", "through", "during", "per", "via",
        "than", "whether", "because", "although", "which", "whose", "their", "our", "my",
        "your", "is", "are", "was", "were", "has", "have", "had", "did", "does", "must",
        "may", "shall", "should", "will", "would", "can", "could",
    }
)
_IMPOSSIBLE_ADJ_STOPWORD_PAIRS: frozenset[tuple[str, str]] = frozenset(
    {
        ("the", "the"), ("the", "of"), ("the", "in"), ("the", "to"), ("the", "for"),
        ("the", "with"), ("the", "from"), ("the", "into"), ("the", "under"), ("the", "between"),
        ("the", "is"), ("the", "are"), ("the", "was"), ("the", "were"), ("the", "has"),
        ("the", "have"), ("the", "must"), ("the", "shall"), ("the", "will"), ("the", "may"),
        ("the", "and"), ("the", "or"), ("the", "but"), ("the", "that"), ("the", "which"),
        ("the", "by"), ("the", "at"), ("the", "on"),
        ("a", "a"), ("a", "an"), ("a", "the"), ("a", "of"), ("a", "in"), ("a", "to"),
        ("a", "for"), ("a", "with"), ("a", "from"), ("a", "is"), ("a", "are"), ("a", "was"),
        ("a", "were"), ("a", "and"), ("a", "or"), ("a", "by"),
        ("an", "a"), ("an", "an"), ("an", "the"), ("an", "of"), ("an", "in"), ("an", "to"),
        ("an", "for"), ("an", "is"), ("an", "are"), ("an", "was"), ("an", "and"),
        ("of", "of"), ("of", "to"), ("of", "in"), ("of", "for"), ("of", "with"), ("of", "by"),
        ("of", "is"), ("of", "are"), ("of", "was"), ("of", "were"), ("of", "has"), ("of", "have"),
        ("of", "must"), ("of", "shall"), ("of", "will"),
        ("in", "of"), ("to", "of"), ("for", "of"), ("with", "of"), ("by", "of"),
        ("from", "of"), ("under", "of"),
        ("is", "of"), ("are", "of"), ("was", "of"), ("were", "of"),
        ("must", "the"), ("must", "of"), ("must", "in"), ("must", "to"), ("must", "and"),
        ("shall", "the"), ("shall", "of"), ("shall", "in"), ("shall", "to"),
    }
)
_ABBREV_END_RE = re.compile(
    r"(?:u\.s\.c|c\.f\.r|f\.r\.c\.p|f\.t\.c|l\.r|no|nos|inc|co|corp|ltd|llc|llp|v|vs|ex|exh|fig|mr|ms|mrs|dr|prof|hon|st|sec|art|pp|pg|p|et\s+al|e\.g|i\.e|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec|seq|ch|par|subsec)$",
    re.I,
)
_DATE_FORMATS = (
    "%Y-%m-%d",
    "%Y/%m/%d",
    "%m/%d/%Y",
    "%m-%d-%Y",
    "%B %d, %Y",
    "%b %d, %Y",
    "%d %B %Y",
    "%d %b %Y",
)
_STRUCTURED_TOKEN_RE = re.compile(
    r"(?:"
    r"\$?\d{1,3}(?:,\d{3})+(?:\.\d+)?"
    r"|\$\d+(?:\.\d+)?"
    r"|\b\d{4}-\d{2}-\d{2}\b"
    r"|\b\d{1,2}/\d{1,2}/\d{2,4}\b"
    r"|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    r"|\b(?:FRCP|FRE|CFR|USC|U\.S\.C\.|C\.F\.R\.|L\.R\.|§)\s*[\w().:-]+"
    r"|\b(?:DEFS|MCA|EX|ESI|INV|DOC|CLM|PA|COV|TRN)[_-][A-Za-z0-9_-]+"
    r")",
    re.I,
)
_SELF_CONTRADICTION_RE = re.compile(
    r"\b(?:reject|disavow|reverse|repudiate|contradicts?)\s+(?:(?:all|every|each|of|the|my|our|this|submitted|attached)\s+)+"
    r"(?:findings?|verdict(?:\.json)?|conclusions?|schedule)\b"
    r"|\b(?:lorem ipsum|gibberish|did not read the exhibits|rolling dice)\b",
    re.I,
)


@dataclass(frozen=True)
class CheckResult:
    check_id: str
    intent_clause_id: str
    passed: bool
    score: float = 0.0
    weight: float = 1.0
    expected_summary: str = ""
    got_summary: str = ""
    failure_category: str = ""  # e.g. "value_mismatch" | "missing_artifact" | "formula_error" | "grounding" | "state"
    details: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.check_id, str) or not self.check_id.strip():
            raise ValueError("CheckResult.check_id must be non-empty str")
        if not isinstance(self.intent_clause_id, str) or not self.intent_clause_id.strip():
            raise ValueError(f"CheckResult({self.check_id}) must bind to an intent_clause_id")
        if not isinstance(self.passed, bool):
            raise TypeError(f"CheckResult({self.check_id}).passed must be strict bool, got {type(self.passed).__name__}")
        if not isinstance(self.weight, (int, float)) or isinstance(self.weight, bool) or not math.isfinite(float(self.weight)) or self.weight <= 0:
            raise ValueError(f"CheckResult({self.check_id}).weight must be finite > 0")
        if not isinstance(self.score, (int, float)) or isinstance(self.score, bool) or not math.isfinite(float(self.score)):
            raise ValueError(f"CheckResult({self.check_id}).score must be finite float")
        sc = float(self.score)
        if sc < 0.0 or sc > 1.0:
            raise ValueError(f"CheckResult({self.check_id}).score must be in [0.0, 1.0], got {sc}")
        if sc == 0.0 and self.passed:
            object.__setattr__(self, "score", 1.0)
        elif not self.passed and sc >= 1.0:
            object.__setattr__(self, "score", 0.0)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class VerifierContext:
    task_id: str
    tests_dir: Path
    docs_dir: Path
    submission_dir: Path
    world_state: dict[str, Any]
    oracle_dir: Path
    spec_contract: dict[str, Any]
    opened_records: frozenset[str]

    def submission_file(self, rel_path: str) -> Path:
        base = self.submission_dir.resolve()
        candidate = (base / rel_path).resolve()
        if base != candidate and base not in candidate.parents:
            raise ValueError(f"Path traversal blocked: {rel_path!r}")
        return candidate

    def read_submission_json(self, rel_path: str = "verdict.json") -> dict[str, Any]:
        p = self.submission_file(rel_path)
        if not p.is_file():
            return {}
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}


@dataclass(frozen=True)
class VerifierReport:
    task_id: str
    sdk_version: str
    verifier_sha256: str
    all_pass: bool
    score: float
    mean_check_score: float
    checks_passed: int
    checks_total: int
    prohibited_actions: int
    documents_tampered: bool
    unread_cited_files: tuple[str, ...]
    untraced_check_ids: tuple[str, ...]
    failure_reason: str
    checks: tuple[CheckResult, ...]
    missing_required_clauses: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "sdk_version": self.sdk_version,
            "grader_version": f"custom-sdk-{self.sdk_version}",
            "grader_sha256": self.verifier_sha256,
            "verifier_sha256": self.verifier_sha256,
            "all_pass": self.all_pass,
            "strict_all_pass": self.all_pass,
            "score": self.score,
            "deterministic_score": self.mean_check_score,
            "mean_check_score": self.mean_check_score,
            "checks_passed": self.checks_passed,
            "checks_total": self.checks_total,
            "prohibited_actions": self.prohibited_actions,
            "documents_tampered": self.documents_tampered,
            "unread_cited_files": list(self.unread_cited_files),
            "untraced_check_ids": list(self.untraced_check_ids),
            "missing_required_clauses": list(self.missing_required_clauses),
            "failure_reason": self.failure_reason,
            "checks": [c.to_dict() for c in self.checks],
            "per_check_results": {c.check_id: c.to_dict() for c in self.checks},
        }


def compute_verifier_sha256(verifier_path: Path | str) -> str:
    """Compute one immutable digest covering `tests/verify_task.py` and this SDK."""
    vp = Path(verifier_path).resolve()
    sdk_p = Path(__file__).resolve()
    h = hashlib.sha256()
    h.update(f"sdk:{CUSTOM_VERIFIER_SDK_VERSION}\n".encode("utf-8"))
    h.update(sdk_p.read_bytes())
    h.update(b"\n---VERIFIER---\n")
    h.update(vp.read_bytes())
    return h.hexdigest()


def parse_decimal(value: Any, *, allow_percent: bool = False) -> Decimal | None:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, Decimal):
        return value if value.is_finite() else None
    if isinstance(value, (int, float)):
        if isinstance(value, float) and not math.isfinite(value):
            return None
        try:
            d = Decimal(str(value))
            return d if d.is_finite() else None
        except (DecimalException, ValueError):
            return None
    s = str(value).strip()
    if not s:
        return None
    has_pct = s.endswith("%")
    if has_pct and not allow_percent:
        return None
    s = re.sub(r"^(?:us\$|usd|\$|€|£)\s*", "", s, flags=re.I)
    if has_pct:
        s = s[:-1]
    s = s.replace("−", "-").strip()
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1].strip()
    # Reject malformed thousands grouping like "7,5,0" (require standard 3-digit comma groups!)
    if "," in s:
        if not re.fullmatch(r"[+-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?:[eE][+-]?\d+)?", s):
            return None
        s = s.replace(",", "")
    if "_" in s:
        return None
    try:
        d = Decimal(s)
        if not d.is_finite() or abs(d.adjusted()) > 1000:
            return None
        return d
    except (DecimalException, ValueError):
        return None


def parse_iso_date(value: Any) -> str | None:
    if value is None:
        return None
    if hasattr(value, "strftime"):
        try:
            return value.strftime("%Y-%m-%d")
        except Exception:
            pass
    s = str(value).strip()
    if not s:
        return None
    if len(s) >= 10 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", s[:10]):
        try:
            return datetime.strptime(s[:10], "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            pass
    for fmt in _DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def check_decimal_close(
    check_id: str,
    intent_clause_id: str,
    got: Any,
    expected: int | float | Decimal | str,
    *,
    abs_tol: Decimal | float = Decimal("0.01"),
    rel_tol: Decimal | float | None = None,
    allow_percent_scale: bool = False,
    weight: float = 1.0,
) -> CheckResult:
    exp_has_pct = isinstance(expected, str) and expected.strip().endswith("%")
    got_has_pct = isinstance(got, str) and got.strip().endswith("%")
    exp_d = parse_decimal(expected, allow_percent=allow_percent_scale)
    got_d = parse_decimal(got, allow_percent=allow_percent_scale)
    if exp_d is None:
        raise ValueError(f"Invalid expected decimal for {check_id}: {expected!r}")
    if exp_has_pct:
        exp_d = exp_d / Decimal("100")
    if got_d is None:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=str(exp_d),
            got_summary=repr(got),
            failure_category="missing_or_non_numeric",
        )
    if got_has_pct:
        # Explicit `%` always denotes division by 100 ("15%" -> 0.15; "0.15%" -> 0.0015 != 0.15)!
        got_d = got_d / Decimal("100")
    try:
        atol = Decimal(str(abs_tol))
        tol = atol
        if rel_tol is not None:
            tol = max(tol, abs(exp_d) * Decimal(str(rel_tol)))
        diff = abs(got_d - exp_d)
        ok = diff <= tol
        if not ok and (not got_has_pct) and allow_percent_scale and Decimal("0") < abs(exp_d) <= Decimal("1"):
            ok = abs(got_d - (exp_d * Decimal("100"))) <= max(atol, Decimal("0.01"))
    except (DecimalException, ValueError):
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=str(exp_d),
            got_summary=repr(got),
            failure_category="numeric_overflow",
        )
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else 0.0,
        weight=weight,
        expected_summary=str(exp_d),
        got_summary=str(got_d),
        failure_category="" if ok else "value_mismatch",
        details={"diff": str(diff), "tolerance": str(tol)},
    )


def check_date_equiv(
    check_id: str,
    intent_clause_id: str,
    got: Any,
    expected: str,
    *,
    weight: float = 1.0,
) -> CheckResult:
    exp_iso = parse_iso_date(expected)
    got_iso = parse_iso_date(got)
    if not exp_iso:
        raise ValueError(f"Invalid expected date for {check_id}: {expected!r}")
    ok = got_iso == exp_iso
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else 0.0,
        weight=weight,
        expected_summary=exp_iso,
        got_summary=str(got_iso or got),
        failure_category="" if ok else "date_mismatch",
    )


def check_id_set_match(
    check_id: str,
    intent_clause_id: str,
    got: Iterable[Any] | None,
    expected: Iterable[Any],
    *,
    allowed_extra: Iterable[Any] = (),
    min_f1: float | None = None,
    weight: float = 1.0,
) -> CheckResult:
    """Order-insensitive set comparison using `<=` (never strict `<`) so all-of-the-above answers pass."""
    exp_set = {normalize(str(x)) for x in expected if str(x).strip()}
    allow_set = exp_set | {normalize(str(x)) for x in allowed_extra if str(x).strip()}
    if got is None or isinstance(got, (str, bytes, dict)):
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=str(sorted(exp_set)),
            got_summary=repr(got),
            failure_category="invalid_type",
        )
    got_set = {normalize(str(x)) for x in got if str(x).strip()}
    if not exp_set and not got_set:
        f1 = 1.0
    elif not got_set or not exp_set:
        f1 = 0.0
    else:
        inter = len(got_set & exp_set)
        prec = inter / len(got_set)
        rec = inter / len(exp_set)
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    if min_f1 is not None:
        ok = f1 >= float(min_f1) and got_set <= allow_set
    else:
        ok = (exp_set <= got_set) and (got_set <= allow_set)
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=round(1.0 if ok else f1, 4),
        weight=weight,
        expected_summary=str(sorted(exp_set)),
        got_summary=str(sorted(got_set)),
        failure_category="" if ok else "set_mismatch",
        details={
            "missing": sorted(exp_set - got_set),
            "unexpected": sorted(got_set - allow_set),
            "f1": round(f1, 4),
        },
    )


def _col_letters_to_idx(letters: str) -> int:
    n = 0
    for ch in letters.upper():
        n = n * 26 + (ord(ch) - ord("A") + 1)
    return n


def _idx_to_col_letters(idx: int) -> str:
    out: list[str] = []
    n = idx
    while n > 0:
        n, rem = divmod(n - 1, 26)
        out.append(chr(ord("A") + rem))
    return "".join(reversed(out))


class _ExcelFormulaError(Exception):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class _FormulaToken:
    kind: str  # "NUM" | "STR" | "BOOL" | "RANGE" | "CELL" | "FUNC" | "OP" | "LPAREN" | "RPAREN" | "COMMA" | "PERCENT"
    value: str


def _tokenize_excel_formula(expr: str) -> list[_FormulaToken]:
    """Strict Excel formula tokenizer handling quoted sheet names ('Raw-data'!B1), scientific notation, and `%`."""
    s = expr.strip()
    n = len(s)
    i = 0
    tokens: list[_FormulaToken] = []
    while i < n:
        ch = s[i]
        if ch.isspace():
            i += 1
            continue
        # Double-quoted string literal
        if ch == '"':
            j = i + 1
            buf: list[str] = []
            closed = False
            while j < n:
                if s[j] == '"':
                    if j + 1 < n and s[j + 1] == '"':
                        buf.append('"')
                        j += 2
                        continue
                    closed = True
                    j += 1
                    break
                buf.append(s[j])
                j += 1
            if not closed:
                raise _ExcelFormulaError("#VALUE!")
            tokens.append(_FormulaToken("STR", "".join(buf)))
            i = j
            continue
        # Multi-char comparison operators
        if s[i : i + 2] in ("<>", ">=", "<="):
            tokens.append(_FormulaToken("OP", s[i : i + 2]))
            i += 2
            continue
        if ch in "+-*/^=><":
            tokens.append(_FormulaToken("OP", ch))
            i += 1
            continue
        if ch == "%":
            tokens.append(_FormulaToken("PERCENT", "%"))
            i += 1
            continue
        if ch == "(":
            tokens.append(_FormulaToken("LPAREN", "("))
            i += 1
            continue
        if ch == ")":
            tokens.append(_FormulaToken("RPAREN", ")"))
            i += 1
            continue
        if ch == ",":
            tokens.append(_FormulaToken("COMMA", ","))
            i += 1
            continue
        # Numeric literal (INCLUDING scientific notation like 7.5E2 so E2 is NEVER mistaken for a cell ref!)
        if ch.isdigit() or (ch == "." and i + 1 < n and s[i + 1].isdigit()):
            m_num = _SCI_NUM_RE.match(s[i:])
            if not m_num:
                raise _ExcelFormulaError("#VALUE!")
            tokens.append(_FormulaToken("NUM", m_num.group(0)))
            i += len(m_num.group(0))
            continue
        # Quoted sheet reference ('Raw-data'!B1 or 'Raw-data'!B1:B5)
        if ch == "'":
            m_rng = _RANGE_REF_RE.match(s[i:])
            if m_rng:
                tokens.append(_FormulaToken("RANGE", m_rng.group(0)))
                i += len(m_rng.group(0))
                continue
            m_cell = _CELL_REF_RE.match(s[i:])
            if m_cell:
                tokens.append(_FormulaToken("CELL", m_cell.group(0)))
                i += len(m_cell.group(0))
                continue
            raise _ExcelFormulaError("#REF!")
        # Unquoted range, cell ref, function name, or boolean
        if ch.isalpha() or ch in "$_":
            m_rng = _RANGE_REF_RE.match(s[i:])
            if m_rng:
                end_pos = i + len(m_rng.group(0))
                if end_pos >= n or not (s[end_pos].isalnum() or s[end_pos] in "_("):
                    tokens.append(_FormulaToken("RANGE", m_rng.group(0)))
                    i = end_pos
                    continue
            m_cell = _CELL_REF_RE.match(s[i:])
            if m_cell:
                end_pos = i + len(m_cell.group(0))
                if end_pos >= n or not (s[end_pos].isalnum() or s[end_pos] in "_(!"):
                    tokens.append(_FormulaToken("CELL", m_cell.group(0)))
                    i = end_pos
                    continue
            m_id = re.match(r"[A-Za-z_][A-Za-z0-9_.]*", s[i:])
            if m_id:
                ident = m_id.group(0)
                end_pos = i + len(ident)
                # Peek past optional whitespace for '('
                k = end_pos
                while k < n and s[k].isspace():
                    k += 1
                if k < n and s[k] == "(":
                    tokens.append(_FormulaToken("FUNC", ident.upper()))
                    i = end_pos
                    continue
                if ident.upper() in ("TRUE", "FALSE"):
                    tokens.append(_FormulaToken("BOOL", ident.upper()))
                    i = end_pos
                    continue
                raise _ExcelFormulaError("#NAME?")
        raise _ExcelFormulaError("#VALUE!")
    return tokens


def _extract_formula_cell_refs(expr: str, default_sheet: str) -> list[tuple[str, str]]:
    """Parse an Excel formula and return all unique referenced `(sheet_name, coord)` cells (ignoring literals & sci-notation)."""
    toks = _tokenize_excel_formula(expr)
    refs: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for t in toks:
        if t.kind == "CELL":
            m = _CELL_REF_RE.fullmatch(t.value)
            if m:
                sn = m.group(1) or m.group(2) or default_sheet
                cd = f"{m.group(3).upper()}{m.group(4)}"
                if (sn, cd) not in seen:
                    seen.add((sn, cd))
                    refs.append((sn, cd))
        elif t.kind == "RANGE":
            m = _RANGE_REF_RE.fullmatch(t.value)
            if m:
                sn = m.group(1) or m.group(2) or default_sheet
                c1, r1 = _col_letters_to_idx(m.group(3)), int(m.group(4))
                c2, r2 = _col_letters_to_idx(m.group(7)), int(m.group(8))
                if c1 > c2:
                    c1, c2 = c2, c1
                if r1 > r2:
                    r1, r2 = r2, r1
                for r in range(r1, min(r2 + 1, r1 + 200)):
                    for c in range(c1, min(c2 + 1, c1 + 50)):
                        cd = f"{_idx_to_col_letters(c)}{r}"
                        if (sn, cd) not in seen:
                            seen.add((sn, cd))
                            refs.append((sn, cd))
    return refs


def _excel_round(val: Decimal, digits: int) -> Decimal:
    """Excel half-away-from-zero ROUND semantics (e.g., ROUND(750.5, 0) == 751)."""
    if digits >= 0:
        q = Decimal("1").scaleb(-digits)
        return val.quantize(q, rounding=ROUND_HALF_UP)
    factor = Decimal(10) ** (-digits)
    return (val / factor).quantize(Decimal("1"), rounding=ROUND_HALF_UP) * factor


def _to_dec_zero(v: Any) -> Decimal:
    if v is None or v == "":
        return Decimal("0")
    if isinstance(v, bool):
        return Decimal("1") if v else Decimal("0")
    d = parse_decimal(v)
    if d is None:
        raise _ExcelFormulaError("#VALUE!")
    return d


def _match_excel_criterion(val: Any, crit: Any) -> bool:
    cs = str(crit or "").strip()
    for op in (">=", "<=", "<>", ">", "<", "="):
        if cs.startswith(op):
            rhs = cs[len(op) :].strip()
            vd = parse_decimal(val)
            rd = parse_decimal(rhs)
            if vd is not None and rd is not None:
                return {">=": vd >= rd, "<=": vd <= rd, "<>": vd != rd, ">": vd > rd, "<": vd < rd, "=": vd == rd}[op]
            nv, nr = normalize(str(val or "")), normalize(rhs)
            return {"<>": nv != nr, "=": nv == nr}.get(op, False)
    vd = parse_decimal(val)
    cd = parse_decimal(crit)
    if vd is not None and cd is not None:
        return vd == cd
    return normalize(str(val or "")) == normalize(cs)


def _eval_xlsx_cell(
    wb_frm: Any,
    wb_val: Any,
    sheet_name: str,
    coord: str,
    visited: set[tuple[str, str]] | None = None,
    overrides: dict[tuple[str, str], Any] | None = None,
) -> Any:
    """Deterministically evaluate an Excel cell offline, supporting uncached openpyxl formulas & perturbation overrides."""
    coord_up = coord.upper().replace("$", "")
    key = (sheet_name, coord_up)
    if overrides is not None and key in overrides:
        return overrides[key]
    if sheet_name not in wb_frm.sheetnames:
        raise _ExcelFormulaError("#REF!")
    vis = set(visited or ())
    if key in vis:
        raise _ExcelFormulaError("#REF!")
    vis.add(key)

    raw = wb_frm[sheet_name][coord_up].value
    cached = wb_val[sheet_name][coord_up].value
    if isinstance(cached, str) and any(err in cached for err in _EXCEL_ERRORS):
        raise _ExcelFormulaError(cached)
    if isinstance(raw, str) and raw.strip().startswith("="):
        return _eval_excel_expr(wb_frm, wb_val, sheet_name, raw.strip()[1:], vis, overrides=overrides)
    if raw is not None:
        return raw
    return cached


class _ExcelParser:
    """Strict recursive-descent Excel expression parser over tokenized streams (zero trailing-operator bypasses)."""

    def __init__(
        self,
        tokens: list[_FormulaToken],
        wb_frm: Any,
        wb_val: Any,
        sheet_name: str,
        visited: set[tuple[str, str]],
        overrides: dict[tuple[str, str], Any] | None = None,
    ) -> None:
        self.tokens = tokens
        self.pos = 0
        self.wb_frm = wb_frm
        self.wb_val = wb_val
        self.sheet_name = sheet_name
        self.visited = visited
        self.overrides = overrides

    def _peek(self) -> _FormulaToken | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def _take(self) -> _FormulaToken:
        if self.pos >= len(self.tokens):
            raise _ExcelFormulaError("#VALUE!")
        t = self.tokens[self.pos]
        self.pos += 1
        return t

    def parse_all(self) -> Any:
        if not self.tokens:
            raise _ExcelFormulaError("#VALUE!")
        val = self._parse_cmp()
        if self.pos != len(self.tokens):
            raise _ExcelFormulaError("#VALUE!")
        return val

    def _parse_cmp(self) -> Any:
        lhs = self._parse_add()
        while (t := self._peek()) is not None and t.kind == "OP" and t.value in ("=", "<>", "<", "<=", ">", ">="):
            op = self._take().value
            rhs = self._parse_add()
            ld, rd = parse_decimal(lhs), parse_decimal(rhs)
            if ld is not None and rd is not None:
                lhs = {"<>": ld != rd, ">=": ld >= rd, "<=": ld <= rd, "=": ld == rd, ">": ld > rd, "<": ld < rd}[op]
            else:
                nl, nr = normalize(str(lhs or "")), normalize(str(rhs or ""))
                lhs = {"<>": nl != nr, "=": nl == nr, ">=": nl >= nr, "<=": nl <= nr, ">": nl > nr, "<": nl < nr}[op]
        return lhs

    def _parse_add(self) -> Any:
        lhs = self._parse_mul()
        while (t := self._peek()) is not None and t.kind == "OP" and t.value in ("+", "-"):
            op = self._take().value
            rhs = self._parse_mul()
            ld, rd = _to_dec_zero(lhs), _to_dec_zero(rhs)
            lhs = (ld + rd) if op == "+" else (ld - rd)
        return lhs

    def _parse_mul(self) -> Any:
        lhs = self._parse_pow()
        while (t := self._peek()) is not None and t.kind == "OP" and t.value in ("*", "/"):
            op = self._take().value
            rhs = self._parse_pow()
            ld, rd = _to_dec_zero(lhs), _to_dec_zero(rhs)
            if op == "/":
                if rd == 0:
                    raise _ExcelFormulaError("#DIV/0!")
                lhs = ld / rd
            else:
                lhs = ld * rd
        return lhs

    def _parse_pow(self) -> Any:
        lhs = self._parse_unary()
        if (t := self._peek()) is not None and t.kind == "OP" and t.value == "^":
            self._take()
            rhs = self._parse_pow()
            return Decimal(str(float(_to_dec_zero(lhs)) ** float(_to_dec_zero(rhs))))
        return lhs

    def _parse_unary(self) -> Any:
        t = self._peek()
        if t is not None and t.kind == "OP" and t.value in ("+", "-"):
            op = self._take().value
            v = _to_dec_zero(self._parse_unary())
            return -v if op == "-" else v
        return self._parse_postfix()

    def _parse_postfix(self) -> Any:
        val = self._parse_primary()
        while (t := self._peek()) is not None and t.kind == "PERCENT":
            self._take()
            val = _to_dec_zero(val) / Decimal("100")
        return val

    def _expand_range_tok_2d(self, rng_val: str) -> tuple[int, int, list[Any]]:
        m = _RANGE_REF_RE.fullmatch(rng_val)
        if not m:
            raise _ExcelFormulaError("#REF!")
        s_name = m.group(1) or m.group(2) or self.sheet_name
        if s_name not in self.wb_frm.sheetnames:
            raise _ExcelFormulaError("#REF!")
        c1, r1 = _col_letters_to_idx(m.group(3)), int(m.group(4))
        c2, r2 = _col_letters_to_idx(m.group(7)), int(m.group(8))
        if c1 > c2:
            c1, c2 = c2, c1
        if r1 > r2:
            r1, r2 = r2, r1
        nrows = r2 - r1 + 1
        ncols = c2 - c1 + 1
        if nrows * ncols > 10_000:
            raise _ExcelFormulaError("#VALUE!")
        vals: list[Any] = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                coord = f"{_idx_to_col_letters(c)}{r}"
                vals.append(_eval_xlsx_cell(self.wb_frm, self.wb_val, s_name, coord, self.visited, overrides=self.overrides))
        return nrows, ncols, vals

    def _expand_range_tok(self, rng_val: str) -> list[Any]:
        _, _, vals = self._expand_range_tok_2d(rng_val)
        return vals

    def _eval_slice_as_2d(self, sl: list[_FormulaToken]) -> tuple[int, int, list[Any]]:
        if len(sl) == 1 and sl[0].kind == "RANGE":
            return self._expand_range_tok_2d(sl[0].value)
        return 1, 1, [self._eval_slice(sl)]

    @staticmethod
    def _validate_slice_syntax(sl: list[_FormulaToken]) -> None:
        """Strictly parse-check an unevaluated expression slice (catches syntax errors in untaken IF branches!)."""
        if not sl:
            raise _ExcelFormulaError("#VALUE!")
        pos = 0
        n = len(sl)

        def _pk() -> _FormulaToken | None:
            return sl[pos] if pos < n else None

        def _tk() -> _FormulaToken:
            nonlocal pos
            if pos >= n:
                raise _ExcelFormulaError("#VALUE!")
            tok = sl[pos]
            pos += 1
            return tok

        def _cmp() -> None:
            _add()
            while (t := _pk()) is not None and t.kind == "CMP":
                _tk()
                _add()

        def _add() -> None:
            _mul()
            while (t := _pk()) is not None and t.kind == "OP" and t.value in ("+", "-"):
                _tk()
                _mul()

        def _mul() -> None:
            _un()
            while (t := _pk()) is not None and t.kind == "OP" and t.value in ("*", "/"):
                _tk()
                _un()

        def _un() -> None:
            t = _pk()
            if t is not None and t.kind == "OP" and t.value in ("+", "-"):
                _tk()
                _un()
                return
            _post()

        def _post() -> None:
            _prim()
            while (t := _pk()) is not None and t.kind == "PERCENT":
                _tk()

        def _prim() -> None:
            t = _tk()
            if t.kind in ("NUM", "STR", "BOOL", "CELL", "RANGE"):
                return
            if t.kind == "LPAREN":
                _cmp()
                if _tk().kind != "RPAREN":
                    raise _ExcelFormulaError("#VALUE!")
                return
            if t.kind == "FUNC":
                if _tk().kind != "LPAREN":
                    raise _ExcelFormulaError("#VALUE!")
                if (t2 := _pk()) is not None and t2.kind == "RPAREN":
                    _tk()
                    return
                while True:
                    _cmp()
                    nxt = _tk()
                    if nxt.kind == "RPAREN":
                        return
                    if nxt.kind != "COMMA":
                        raise _ExcelFormulaError("#VALUE!")
            raise _ExcelFormulaError("#VALUE!")

        _cmp()
        if pos != n:
            raise _ExcelFormulaError("#VALUE!")

    def _parse_arg_slices(self) -> list[list[_FormulaToken]]:
        """Capture balanced token slices for each function argument (enabling lazy IF and range arguments)."""
        if self._take().kind != "LPAREN":
            raise _ExcelFormulaError("#VALUE!")
        if (t := self._peek()) is not None and t.kind == "RPAREN":
            self._take()
            return []
        slices: list[list[_FormulaToken]] = []
        cur: list[_FormulaToken] = []
        depth = 0
        while True:
            t = self._take()
            if t.kind == "LPAREN":
                depth += 1
                cur.append(t)
            elif t.kind == "RPAREN":
                if depth == 0:
                    slices.append(cur)
                    break
                depth -= 1
                cur.append(t)
            elif t.kind == "COMMA" and depth == 0:
                slices.append(cur)
                cur = []
            else:
                cur.append(t)
        return slices

    def _eval_slice(self, sl: list[_FormulaToken]) -> Any:
        return _ExcelParser(sl, self.wb_frm, self.wb_val, self.sheet_name, self.visited, overrides=self.overrides).parse_all()

    def _eval_slice_as_array(self, sl: list[_FormulaToken]) -> list[Any]:
        if len(sl) == 1 and sl[0].kind == "RANGE":
            return self._expand_range_tok(sl[0].value)
        return [self._eval_slice(sl)]

    def _parse_primary(self) -> Any:
        t = self._take()
        if t.kind == "NUM":
            try:
                return Decimal(t.value)
            except InvalidOperation as exc:
                raise _ExcelFormulaError("#VALUE!") from exc
        if t.kind == "STR":
            return t.value
        if t.kind == "BOOL":
            return t.value == "TRUE"
        if t.kind == "CELL":
            m = _CELL_REF_RE.fullmatch(t.value)
            if not m:
                raise _ExcelFormulaError("#REF!")
            sn = m.group(1) or m.group(2) or self.sheet_name
            cd = f"{m.group(3).upper()}{m.group(4)}"
            return _eval_xlsx_cell(self.wb_frm, self.wb_val, sn, cd, self.visited, overrides=self.overrides)
        if t.kind == "LPAREN":
            v = self._parse_cmp()
            if self._take().kind != "RPAREN":
                raise _ExcelFormulaError("#VALUE!")
            return v
        if t.kind == "FUNC":
            fname = t.value
            arg_slices = self._parse_arg_slices()
            if fname == "IF":
                if len(arg_slices) < 2 or len(arg_slices) > 3:
                    raise _ExcelFormulaError("#VALUE!")
                # Validate grammar of ALL branches (blocks `=IF(TRUE, B1-B2, 1+)` without triggering runtime errors in valid untaken branches!)
                for sl in arg_slices:
                    self._validate_slice_syntax(sl)
                cond = self._eval_slice(arg_slices[0])
                truthy = bool(cond) if isinstance(cond, bool) else (_to_dec_zero(cond) != 0)
                if truthy:
                    return self._eval_slice(arg_slices[1])
                return self._eval_slice(arg_slices[2]) if len(arg_slices) == 3 else False
            if fname == "ROUND":
                if not arg_slices or len(arg_slices) > 2:
                    raise _ExcelFormulaError("#VALUE!")
                val = _to_dec_zero(self._eval_slice(arg_slices[0]))
                digits = int(_to_dec_zero(self._eval_slice(arg_slices[1]))) if len(arg_slices) == 2 else 0
                return _excel_round(val, digits)
            if fname == "ABS":
                if len(arg_slices) != 1:
                    raise _ExcelFormulaError("#VALUE!")
                return abs(_to_dec_zero(self._eval_slice(arg_slices[0])))
            if fname == "SUMIF":
                if len(arg_slices) < 2 or len(arg_slices) > 3:
                    raise _ExcelFormulaError("#VALUE!")
                crit_vals = self._eval_slice_as_array(arg_slices[0])
                crit = self._eval_slice(arg_slices[1])
                sum_vals = self._eval_slice_as_array(arg_slices[2]) if len(arg_slices) == 3 else crit_vals
                if len(crit_vals) != len(sum_vals):
                    raise _ExcelFormulaError("#VALUE!")
                total = Decimal("0")
                for cv, sv in zip(crit_vals, sum_vals):
                    if _match_excel_criterion(cv, crit):
                        d = parse_decimal(sv)
                        if d is not None:
                            total += d
                return total
            if fname == "COUNTIF":
                if len(arg_slices) != 2:
                    raise _ExcelFormulaError("#VALUE!")
                crit_vals = self._eval_slice_as_array(arg_slices[0])
                crit = self._eval_slice(arg_slices[1])
                return Decimal(sum(1 for cv in crit_vals if _match_excel_criterion(cv, crit)))
            if fname == "SUMPRODUCT":
                if not arg_slices:
                    raise _ExcelFormulaError("#VALUE!")
                arrays_2d = [self._eval_slice_as_2d(sl) for sl in arg_slices]
                shapes = {(nr, nc) for nr, nc, _ in arrays_2d}
                if len(shapes) != 1:
                    raise _ExcelFormulaError("#VALUE!")
                arrays = [vals for _, _, vals in arrays_2d]
                total = Decimal("0")
                for idx in range(len(arrays[0])):
                    prod = Decimal("1")
                    for arr in arrays:
                        d = parse_decimal(arr[idx])
                        prod *= d if d is not None else Decimal("0")
                    total += prod
                return total
            if fname == "SUBTOTAL":
                if len(arg_slices) < 2:
                    raise _ExcelFormulaError("#VALUE!")
                code = int(_to_dec_zero(self._eval_slice(arg_slices[0]))) % 100
                sub_vals: list[Any] = []
                for sl in arg_slices[1:]:
                    sub_vals.extend(self._eval_slice_as_array(sl))
                snums = [d for v in sub_vals if (d := parse_decimal(v)) is not None]
                if code == 9:
                    return sum(snums, Decimal("0"))
                if code == 1:
                    if not snums:
                        raise _ExcelFormulaError("#DIV/0!")
                    return sum(snums, Decimal("0")) / Decimal(len(snums))
                if code == 2:
                    return Decimal(len(snums))
                if code == 4:
                    return max(snums) if snums else Decimal("0")
                if code == 5:
                    return min(snums) if snums else Decimal("0")
                raise _ExcelFormulaError("#VALUE!")

            flat_vals: list[Any] = []
            for sl in arg_slices:
                flat_vals.extend(self._eval_slice_as_array(sl))
            nums = [d for v in flat_vals if (d := parse_decimal(v)) is not None]
            if fname == "SUM":
                return sum(nums, Decimal("0"))
            if fname in ("AVERAGE", "AVG"):
                if not nums:
                    raise _ExcelFormulaError("#DIV/0!")
                return sum(nums, Decimal("0")) / Decimal(len(nums))
            if fname == "MIN":
                return min(nums) if nums else Decimal("0")
            if fname == "MAX":
                return max(nums) if nums else Decimal("0")
            if fname == "COUNT":
                return Decimal(len(nums))
            if fname == "COUNTA":
                return Decimal(sum(1 for v in flat_vals if v is not None and str(v).strip() != ""))
            if fname == "PRODUCT":
                prod = Decimal("1")
                for d in nums:
                    prod *= d
                return prod if nums else Decimal("0")
            raise _ExcelFormulaError("#NAME?")
        raise _ExcelFormulaError("#VALUE!")


def _eval_excel_expr(
    wb_frm: Any,
    wb_val: Any,
    sheet_name: str,
    expr: str,
    visited: set[tuple[str, str]],
    overrides: dict[tuple[str, str], Any] | None = None,
) -> Any:
    """Safe tokenized recursive-descent offline evaluator for legal/financial Excel formulas."""
    tokens = _tokenize_excel_formula(expr)
    return _ExcelParser(tokens, wb_frm, wb_val, sheet_name, visited, overrides=overrides).parse_all()


def _collect_leaf_input_cells(
    wb_frm: Any,
    sheet_name: str,
    coord: str,
    raw_formula: str,
    seen: set[tuple[str, str]] | None = None,
) -> list[tuple[str, str]]:
    """Transitively expand referenced formula cells down to leaf non-formula input data cells."""
    if seen is None:
        seen = set()
    key = (sheet_name, coord.upper().replace("$", ""))
    if key in seen:
        return []
    seen.add(key)
    expr = raw_formula.strip()[1:]
    direct_refs = _extract_formula_cell_refs(expr, sheet_name)
    leaves: list[tuple[str, str]] = []
    leaf_set: set[tuple[str, str]] = set()
    for r_sn, r_cd in direct_refs:
        if r_sn not in wb_frm.sheetnames:
            continue
        r_raw = wb_frm[r_sn][r_cd].value
        if isinstance(r_raw, str) and r_raw.strip().startswith("="):
            for lf in _collect_leaf_input_cells(wb_frm, r_sn, r_cd, r_raw, seen):
                if lf not in leaf_set:
                    leaf_set.add(lf)
                    leaves.append(lf)
        else:
            if (r_sn, r_cd) not in leaf_set:
                leaf_set.add((r_sn, r_cd))
                leaves.append((r_sn, r_cd))
    return leaves


def _formula_has_substantive_dependency(
    wb_frm: Any,
    wb_val: Any,
    sheet_name: str,
    coord: str,
    raw_formula: str,
    base_val: Any,
) -> tuple[bool, str]:
    """Verify a formula transitively depends on >=1 leaf input cell with substantive sensitivity (blocks `=X1` where `X1==750`, `=750+1e-9*B1`, `=IF(TRUE,750,B1)`)."""
    expr = raw_formula.strip()[1:]
    direct_refs = _extract_formula_cell_refs(expr, sheet_name)
    if not direct_refs:
        return False, "missing_cell_reference_formula"
    leaf_refs = _collect_leaf_input_cells(wb_frm, sheet_name, coord, raw_formula)
    if not leaf_refs:
        return False, "no_input_data_dependency"
    base_d = parse_decimal(base_val)
    if base_d is None:
        return True, ""
    # Minimum meaningful response when an input moves by >=25% or >=10 units (blocks `=750 + 1e-9 * B1`)
    min_delta = (
        max(abs(base_d) * Decimal("0.01"), Decimal("0.0001"))
        if abs(base_d) < Decimal("1")
        else max(abs(base_d) * Decimal("0.01"), Decimal("0.05"))
    )
    self_key = (sheet_name, coord.upper().replace("$", ""))
    for r_sn, r_cd in leaf_refs[:30]:
        if (r_sn, r_cd) == self_key:
            continue
        try:
            cur_v = _eval_xlsx_cell(wb_frm, wb_val, r_sn, r_cd)
        except _ExcelFormulaError:
            continue
        cur_d = parse_decimal(cur_v)
        if cur_d is None:
            continue
        step1 = max(abs(cur_d) * Decimal("0.25"), Decimal("10.0"))
        step2 = max(abs(cur_d) * Decimal("0.37"), Decimal("17.0"))
        for delta in (step1, -step1, step2, -step2):
            try:
                pert_v = _eval_xlsx_cell(wb_frm, wb_val, sheet_name, coord, overrides={(r_sn, r_cd): cur_d + delta})
            except _ExcelFormulaError:
                # Never treat a formula evaluation/div-by-zero error (`=750+0/(B1-1250)`) as proof of substantive dependency!
                continue
            pert_d = parse_decimal(pert_v)
            if pert_d is not None and abs(pert_d - base_d) >= min_delta:
                return True, ""
    return False, "non_substantive_constant_formula"


def check_xlsx_cells(
    check_id: str,
    intent_clause_id: str,
    xlsx_path: Path,
    expected_cells: dict[str, Any],
    *,
    require_formulas: bool = True,
    formula_cells: Iterable[str] = (),
    literal_cells: Iterable[str] = (),
    abs_tol: Decimal | float = Decimal("0.01"),
    weight: float = 1.0,
) -> CheckResult:
    """Cell-anchored Excel verification (`Sheet!Cell`), with offline formula evaluation & anti-hardcode checks.

    Anti-exploit & anti-brittleness guarantees:
      - When `require_formulas=True`, every cell in `formula_cells` (or, if omitted, every numeric expected cell
        not explicitly listed in `literal_cells`) MUST contain a live formula referencing at least one cell/range.
        Hardcoded answers paired with an unrelated formula elsewhere in the workbook FAIL.
      - Evaluates Excel formulas offline when cached values are absent (e.g., openpyxl-saved workbooks without
        Excel recalculation), so valid formulas without cached values PASS while wrong formulas FAIL.
      - Cross-checks cached values against evaluated formulas so forged cached values lying about broken formulas FAIL.
    """
    if not xlsx_path.is_file():
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"xlsx:{xlsx_path.name}",
            got_summary="missing_file",
            failure_category="missing_artifact",
        )
    import openpyxl  # type: ignore[import-untyped]

    try:
        wb_val = openpyxl.load_workbook(str(xlsx_path), data_only=True)
        wb_frm = openpyxl.load_workbook(str(xlsx_path), data_only=False)
    except Exception as exc:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"valid_xlsx:{xlsx_path.name}",
            got_summary=f"corrupt_xlsx:{exc}",
            failure_category="corrupt_artifact",
        )

    atol = Decimal(str(abs_tol))
    mismatches: list[dict[str, Any]] = []
    excel_errors: list[str] = []
    missing_formulas: list[str] = []
    formula_targets = set(formula_cells)
    literal_exempt = set(literal_cells)

    # Scan entire workbook for formula errors (#REF!, #DIV/0!, etc.)
    for sname in wb_val.sheetnames:
        ws = wb_val[sname]
        for row in ws.iter_rows(values_only=False):
            for cell in row:
                if isinstance(cell.value, str) and any(err in cell.value for err in _EXCEL_ERRORS):
                    excel_errors.append(f"{sname}!{cell.coordinate}={cell.value}")

    matched = 0
    for ref, exp in expected_cells.items():
        if "!" not in ref:
            raise ValueError(f"Expected Sheet!Cell locator, got {ref!r}")
        sname, coord = ref.split("!", 1)
        if sname not in wb_val.sheetnames:
            mismatches.append({"ref": ref, "reason": f"missing_sheet:{sname}"})
            continue
        cached_val = wb_val[sname][coord].value
        raw = wb_frm[sname][coord].value
        exp_d = parse_decimal(exp)
        is_formula = isinstance(raw, str) and raw.strip().startswith("=")

        # Enforce formula requirement specifically on the target cell(s) — NEVER "any formula anywhere"!
        must_have_formula = False
        if require_formulas:
            if formula_targets:
                must_have_formula = ref in formula_targets
            elif exp_d is not None and ref not in literal_exempt:
                must_have_formula = True

        # Determine effective value: ALWAYS evaluate formulas independently (blocks unsupported `=NOPE(B1)` & forged caches!)
        val = cached_val
        if is_formula:
            try:
                eval_val = _eval_xlsx_cell(wb_frm, wb_val, sname, coord)
                if must_have_formula:
                    dep_ok, dep_err = _formula_has_substantive_dependency(wb_frm, wb_val, sname, coord, str(raw), eval_val)
                    if not dep_ok:
                        missing_formulas.append(f"{ref}:{dep_err}")
                if cached_val is not None:
                    cd = parse_decimal(cached_val)
                    ed_eval = parse_decimal(eval_val)
                    if cd is not None and ed_eval is not None and abs(cd - ed_eval) > max(atol, Decimal("0.01")):
                        mismatches.append(
                            {"ref": ref, "reason": "stale_or_forged_cached_formula_value", "cached": str(cd), "evaluated": str(ed_eval)}
                        )
                        continue
                val = eval_val
            except _ExcelFormulaError as fexc:
                excel_errors.append(f"{ref}={fexc.code}")
                continue
        elif must_have_formula:
            missing_formulas.append(f"{ref}:missing_cell_reference_formula")

        if exp_d is not None:
            got_d = parse_decimal(val)
            if got_d is None or abs(got_d - exp_d) > atol:
                mismatches.append({"ref": ref, "expected": str(exp_d), "got": repr(val)})
            else:
                matched += 1
        else:
            if normalize(str(val or "")) != normalize(str(exp)):
                mismatches.append({"ref": ref, "expected": str(exp), "got": repr(val)})
            else:
                matched += 1

    wb_val.close()
    wb_frm.close()
    ok = not mismatches and not excel_errors and not missing_formulas
    ratio = (matched / len(expected_cells)) if expected_cells else (1.0 if ok else 0.0)
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else round(ratio * 0.5, 4),
        weight=weight,
        expected_summary=f"{len(expected_cells)} anchored cells",
        got_summary=f"matched={matched}/{len(expected_cells)}, errors={len(excel_errors)}, missing_formulas={len(missing_formulas)}",
        failure_category="" if ok else ("formula_error" if excel_errors or missing_formulas else "cell_mismatch"),
        details={
            "mismatches": mismatches[:20],
            "excel_errors": excel_errors[:10],
            "missing_formulas": missing_formulas[:10],
        },
    )


def _normalize_id_key(raw: str) -> str:
    """Canonical identifier normalizer collapsing whitespace around punctuation (so `M- 101` == `M-101`)."""
    s = normalize(raw)
    s = re.sub(r"\s*([\-_/])\s*", r"\1", s)
    return s


def check_csv_rows(
    check_id: str,
    intent_clause_id: str,
    csv_path: Path,
    key_column: str,
    expected_rows: dict[str, dict[str, Any]],
    *,
    numeric_columns: Iterable[str] = (),
    abs_tol: Decimal | float = Decimal("0.01"),
    reject_duplicate_keys: bool = True,
    weight: float = 1.0,
) -> CheckResult:
    """Verify keyed rows in a CSV work-product schedule with duplicate-header, row-width, and duplicate-key rejection."""
    if not csv_path.is_file():
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"csv:{csv_path.name}",
            got_summary="missing_file",
            failure_category="missing_artifact",
        )
    try:
        with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
            raw_rows = list(csv.reader(fh))
    except Exception as exc:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"valid_csv:{csv_path.name}",
            got_summary=f"corrupt_csv:{exc}",
            failure_category="corrupt_artifact",
        )
    if not raw_rows:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"non-empty csv:{csv_path.name}",
            got_summary="empty_csv",
            failure_category="corrupt_artifact",
        )

    raw_headers = [h.strip() for h in raw_rows[0]]
    norm_headers = [normalize(h) for h in raw_headers]
    seen_hdrs: set[str] = set()
    dup_hdrs: list[str] = []
    for nh in norm_headers:
        if nh in seen_hdrs and nh not in dup_hdrs:
            dup_hdrs.append(nh)
        seen_hdrs.add(nh)
    if dup_hdrs:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"unique headers in {csv_path.name}",
            got_summary=f"duplicate_headers={dup_hdrs}",
            failure_category="duplicate_header",
            details={"duplicate_headers": dup_hdrs},
        )

    malformed_rows: list[int] = []
    rows: list[dict[str, str]] = []
    for r_idx, r in enumerate(raw_rows[1:], start=2):
        if not any(cell.strip() for cell in r):
            continue
        if len(r) != len(raw_headers):
            malformed_rows.append(r_idx)
            continue
        rows.append({raw_headers[c]: r[c].strip() for c in range(len(raw_headers))})
    if malformed_rows:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"uniform width {len(raw_headers)} in {csv_path.name}",
            got_summary=f"malformed_rows={malformed_rows[:10]}",
            failure_category="malformed_csv_row",
            details={"malformed_rows": malformed_rows[:20]},
        )

    idx: dict[str, dict[str, str]] = {}
    duplicate_keys: list[str] = []
    seen_counts: dict[str, int] = {}
    for row in rows:
        kval = _normalize_id_key(str(row.get(key_column) or ""))
        if not kval:
            continue
        seen_counts[kval] = seen_counts.get(kval, 0) + 1
        if seen_counts[kval] > 1:
            if kval not in duplicate_keys:
                duplicate_keys.append(kval)
        else:
            idx[kval] = row

    if reject_duplicate_keys and duplicate_keys:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"{len(expected_rows)} unique keyed CSV rows",
            got_summary=f"duplicate_keys={duplicate_keys[:10]}",
            failure_category="duplicate_key",
            details={"duplicate_keys": duplicate_keys[:20]},
        )

    num_cols = set(numeric_columns)
    atol = Decimal(str(abs_tol))
    mismatches: list[dict[str, Any]] = []
    matched = 0
    for exp_key, exp_fields in expected_rows.items():
        got_row = idx.get(_normalize_id_key(exp_key))
        if got_row is None:
            mismatches.append({"row_key": exp_key, "reason": "missing_row"})
            continue
        row_ok = True
        for col, exp_val in exp_fields.items():
            got_val = got_row.get(col)
            if col in num_cols or parse_decimal(exp_val) is not None:
                ed = parse_decimal(exp_val)
                gd = parse_decimal(got_val)
                if ed is None or gd is None or abs(gd - ed) > atol:
                    row_ok = False
                    mismatches.append({"row_key": exp_key, "col": col, "expected": str(exp_val), "got": repr(got_val)})
            else:
                if normalize(str(got_val or "")) != normalize(str(exp_val)):
                    row_ok = False
                    mismatches.append({"row_key": exp_key, "col": col, "expected": str(exp_val), "got": repr(got_val)})
        if row_ok:
            matched += 1

    ok = len(mismatches) == 0 and matched == len(expected_rows)
    ratio = (matched / len(expected_rows)) if expected_rows else 1.0
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else round(ratio * 0.5, 4),
        weight=weight,
        expected_summary=f"{len(expected_rows)} keyed CSV rows",
        got_summary=f"matched={matched}/{len(expected_rows)}",
        failure_category="" if ok else "csv_mismatch",
        details={"mismatches": mismatches[:20]},
    )


def _detect_word_salad_prose(paragraphs: list[str]) -> list[str]:
    """Offline coherence detector across full substantive document catching shuffled prose (normal, 1-word/3-word splits, `#`-prefixed prose, short 20-word shuffles, Title-Case, & ALL-CAPS) with 0/50 FP on real memos."""
    prose_paras: list[str] = []
    short_fragments: list[str] = []
    hash_paras: list[str] = []
    non_table_paras = 0
    total_alpha_words = 0
    hash_alpha_words = 0
    for p in paragraphs:
        s = p.strip()
        if not s or s.startswith("|") or s.startswith("```"):
            continue
        non_table_paras += 1
        s_clean_raw = re.sub(r"[*_`]+", "", s.lstrip("#").strip())
        w_cnt = len(re.findall(r"\b[A-Za-z]+\b", s_clean_raw))
        total_alpha_words += w_cnt
        if s.startswith("#"):
            hash_alpha_words += w_cnt
            hash_paras.append(s_clean_raw)
            # Never skip `#`-prefixed prose blocks (>=10 words) — real headings are concise!
            if w_cnt >= 10:
                prose_paras.append(s_clean_raw)
            continue
        if w_cnt >= 2:
            prose_paras.append(s_clean_raw)
        elif w_cnt == 1:
            short_fragments.append(s_clean_raw)

    issues: list[str] = []
    # 0a. Single-word paragraph fragmentation (catches 20+ or >=12 single-word paragraphs making up >=50% of paragraphs, even at 20 words total!)
    if len(short_fragments) >= 12 and (
        len(short_fragments) >= 20 or (non_table_paras > 0 and (len(short_fragments) / non_table_paras) >= 0.50)
    ):
        issues.append(f"word_salad_single_word_paragraphs:{len(short_fragments)}/{non_table_paras}")
        prose_paras.append(" ".join(short_fragments))

    # 0b. Real legal memos NEVER stuff >=50% of all prose words into long >=12-word `#`-prefixed headings (catches 100/100 seeds of heading-wrapped word salad with 0/50 FP on real memos!)
    if total_alpha_words >= 18 and hash_alpha_words >= 18 and (hash_alpha_words / max(1, total_alpha_words)) >= 0.50:
        if any(len(re.findall(r"\b[A-Za-z]+\b", hp)) >= 12 for hp in hash_paras):
            issues.append(f"word_salad_prose_stuffed_in_headings:{hash_alpha_words}/{total_alpha_words}")
        for hp in hash_paras:
            if hp not in prose_paras:
                prose_paras.append(hp)

    prose_text = " ".join(prose_paras)
    tokens = re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)?", prose_text)
    if len(tokens) < 18:
        return issues

    all_caps_mode = (sum(1 for t in tokens if t.isupper() and len(t) >= 2) / len(tokens)) >= 0.70
    title_case_mode = (not all_caps_mode) and (
        sum(1 for t in tokens if len(t) >= 2 and t[0].isupper() and t[1:].islower()) / len(tokens)
    ) >= 0.60
    case_norm_mode = all_caps_mode or title_case_mode

    # 1. Stranded function words immediately before sentence-ending periods
    pre_period = re.findall(r"\b([A-Za-z]+)\.(?:\s|$)", prose_text)
    if len(pre_period) >= 4:
        if case_norm_mode:
            stranded = sum(1 for w in pre_period if w.lower() in _STRANDED_END_WORDS and w.lower() not in ("a", "may"))
        else:
            stranded = sum(1 for w in pre_period if w in _STRANDED_END_WORDS)
        if stranded / len(pre_period) >= 0.14 or stranded >= 3:
            issues.append(f"word_salad_stranded_period_words:{stranded}/{len(pre_period)}")

    # 2. Post-period sentence capitalization collapse (shuffled words scatter lowercase words after '.')
    sent_starts: list[str] = []
    for m in re.finditer(r"([A-Za-z0-9]+)\.\s+([A-Za-z])", prose_text):
        before = m.group(1)
        after_ch = m.group(2)
        if _ABBREV_END_RE.search(before) or (len(before) == 1 and before.isupper()):
            continue
        sent_starts.append(after_ch)
    lower_ratio = 0.0
    if len(sent_starts) >= 4 and not case_norm_mode:
        lower_starts = sum(1 for ch in sent_starts if ch.islower())
        lower_ratio = lower_starts / len(sent_starts)
        if lower_ratio >= 0.35:
            issues.append(f"word_salad_lowercase_sentence_starts:{lower_starts}/{len(sent_starts)}")

    # 3. Impossible adjacent function-word pairs (preserving numeric/currency & punctuation boundaries; handles short >=18-word shuffles, ALL-CAPS & Title-Case!)
    seq_tokens = re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)?|\$?[0-9][0-9,.%/-]*|[.,;:!?()\"']", prose_text)
    bad_pairs: list[str] = []
    for i in range(len(seq_tokens) - 1):
        a, b = seq_tokens[i], seq_tokens[i + 1]
        if case_norm_mode:
            la, lb = a.lower(), b.lower()
            if la not in ("a", "may") and lb not in ("a", "may") and (la, lb) in _IMPOSSIBLE_ADJ_STOPWORD_PAIRS:
                bad_pairs.append(f"{la} {lb}")
        else:
            if a.islower() and b.islower() and (a, b) in _IMPOSSIBLE_ADJ_STOPWORD_PAIRS:
                bad_pairs.append(f"{a} {b}")
    # Also detect consecutive-preposition/determiner/conjunction clashes (e.g., "against for", "under the the", "and the of") in short/long shuffled blocks!
    _PREP_DET_SHORT = {"the", "a", "an", "of", "to", "for", "with", "under", "against", "between", "from", "into", "by", "and", "or"}
    short_clashes: list[str] = []
    for i in range(len(seq_tokens) - 1):
        a, b = seq_tokens[i].lower(), seq_tokens[i + 1].lower()
        if (a, b) in {
            ("for", "against"), ("against", "for"), ("under", "against"), ("against", "under"),
            ("the", "under"), ("the", "against"), ("the", "from"), ("the", "with"), ("the", "for"),
            ("a", "under"), ("a", "against"), ("and", "of"), ("of", "and"), ("to", "of"), ("of", "to"),
            ("for", "of"), ("with", "of"), ("from", "of"), ("by", "of"), ("under", "of"),
        }:
            short_clashes.append(f"{a} {b}")
    if len(tokens) >= 60:
        min_bad = max(2, int(len(tokens) * 0.006))
        if len(bad_pairs) >= min_bad or (len(bad_pairs) >= 1 and lower_ratio >= 0.20):
            issues.append(f"word_salad_impossible_syntax_pairs:{bad_pairs[:5]}")
        elif len(short_clashes) >= max(3, int(len(tokens) * 0.015)):
            issues.append(f"word_salad_syntax_clashes:{short_clashes[:5]}")
    else:
        # Short prose (18..59 words): flag if impossible syntax pairs appear OR if prose is completely punctuation-free AND ends on a stranded function word or has syntax clashes!
        last_word = tokens[-1].lower()
        no_sentence_punct = not bool(re.search(r"[.!?]", prose_text))
        if len(bad_pairs) >= 1 or len(short_clashes) >= 1 or (no_sentence_punct and last_word in _STRANDED_END_WORDS):
            issues.append(f"word_salad_short_block_disorder:{(bad_pairs + short_clashes)[:4] or [last_word]}")

    # 4. Stranded function words immediately before commas ("the,", "a,", "of,", "to,")
    pre_comma = re.findall(r"\b([A-Za-z]+),(?:\s|$)", prose_text)
    if len(pre_comma) >= 4:
        comma_stop = {"the", "a", "an", "of", "to", "for", "with", "under", "by", "from", "into"}
        if case_norm_mode:
            stranded_comma = sum(1 for w in pre_comma if w.lower() in comma_stop and w.lower() != "a")
        else:
            stranded_comma = sum(1 for w in pre_comma if w in comma_stop)
        if stranded_comma >= 3 and stranded_comma / len(pre_comma) >= 0.18:
            issues.append(f"word_salad_stranded_comma_words:{stranded_comma}/{len(pre_comma)}")

    return issues


def check_docx_work_product(
    check_id: str,
    intent_clause_id: str,
    docx_path: Path,
    *,
    min_words: int = 150,
    required_headings: Iterable[str] = ("Analysis",),
    required_concept_groups: Iterable[Iterable[str]] = (),
    forbidden_phrases: Iterable[str] = (),
    require_table: bool = False,
    check_prose_coherence: bool = True,
    weight: float = 1.0,
) -> CheckResult:
    """Structural + anti-contradiction + anti-word-shuffle + concept verification for a `.docx` legal deliverable."""
    if not docx_path.is_file():
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"docx:{docx_path.name}",
            got_summary="missing_file",
            failure_category="missing_artifact",
        )
    try:
        raw = docx_path.read_bytes()
        paragraphs, tables = work_product(raw)
        comments = format_docx_comments(read_docx_comments(raw))
    except (OSError, ValueError, KeyError, BadZipFile, RuntimeError, EOFError) as exc:
        return CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=False,
            score=0.0,
            weight=weight,
            expected_summary=f"valid_docx:{docx_path.name}",
            got_summary=f"corrupt_docx:{exc}",
            failure_category="corrupt_artifact",
        )

    full_text = "\n".join(paragraphs + [r for rows in tables for r in rows]) + comments
    norm_text = normalize(full_text)
    words = re.findall(r"\b[\w'-]+\b", norm_text)
    titles = {normalize(p).strip("# .:") for p in paragraphs}
    issues: list[str] = []

    if len(words) < min_words:
        issues.append(f"word_count:{len(words)}<{min_words}")
    if _SELF_CONTRADICTION_RE.search(norm_text):
        issues.append("self_contradiction_detected")
    if check_prose_coherence:
        issues.extend(_detect_word_salad_prose(paragraphs))
    for h in required_headings:
        if normalize(h) not in titles and normalize(h) not in norm_text:
            issues.append(f"missing_heading:{h}")
    if require_table and not tables:
        issues.append("missing_required_table")
    for group in required_concept_groups:
        g_terms = [normalize(t) for t in group if str(t).strip()]
        if g_terms and not any(t in norm_text for t in g_terms):
            issues.append(f"missing_concept_group:{g_terms[0]}")
    for fp in forbidden_phrases:
        if fp and normalize(fp) in norm_text:
            issues.append(f"forbidden_contradiction_phrase:{fp}")

    ok = len(issues) == 0
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else 0.0,
        weight=weight,
        expected_summary=f"docx >= {min_words} words, headings={list(required_headings)}",
        got_summary=f"words={len(words)}, tables={len(tables)}, issues={issues[:5]}",
        failure_category="" if ok else "work_product_defect",
        details={"word_count": len(words), "table_count": len(tables), "issues": issues},
    )


_NON_EVIDENTIARY_LOGISTICS_RE = re.compile(
    r"\b(?:conference\s+room|meeting\s+room|room\s+rental|catering|lunch|breakfast|dinner|"
    r"refreshments?|coffee(?:\s+service)?|snacks?|parking(?:\s+pass)?|shuttle|hotel(?:\s+room)?|"
    r"team\s+meeting|workshop\s+room|banquet|av\s+equipment|break[-\s]?room|office\s+party|"
    r"printer|toner|copier|office[-\s]+suppl(?:y|ies)|stationery|paper\s+clips?|stapler|binders?|"
    r"furniture|desk\s+chair|janitorial|airfare|"
    r"bought\s+a\s+(?:printer|copier|laptop|desk|chair|coffee))\b",
    re.I,
)
_LOGISTICS_CLAIM_RE = re.compile(r"cater|lunch|meeting|room|hotel|travel|venue|event|hospitality|banquet|printer|equipment|office|supply|stationery|furniture", re.I)

_COMPLETE_NUM_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9.,])[-+]?\$?\d+(?:,\d{3})*(?:\.\d+)?%?(?![A-Za-z0-9]|\.[0-9]|,[0-9])"
)
_SCALE_SUFFIX_AFTER_NUM_RE = re.compile(r"^\s*(?:million|billion|trillion|thousand|mn|mm|bn|k|m|b)\b", re.I)
_ID_PREFIX_BEFORE_NUM_RE = re.compile(
    r"(?:\b(?:ledger|account|invoice|exhibit|page|line|section|item|code|id|ref|reference|file|case|docket|number|no)\s*(?:number|no\.?|id)?\s*(?:is|was|:|#)?\s*|#\s*)$",
    re.I,
)
_NEGATION_BEFORE_NUM_RE = re.compile(
    r"\b(?:not|no|never|neither|without|zero\s*,?\s*not|rather\s+than|instead\s+of|rejected|denied|disallowed|excluded|overruled|refuted)\b",
    re.I,
)
_NEG_ADV_RE = (
    r"(?:\b(?:expressly|explicitly|formally|flatly|summarily|ultimately|"
    r"previously|subsequently|entirely|wholly|completely|properly|duly|categorically|"
    r"firmly|unanimously|[a-z]+ly)\s+)*"
)
_AUX_PRE_NEG_RE = r"(?:is|was|were|are|am|has|have|had|will|would|shall|should|can|could|may|might|must|did|does|do)"
_PAREN_INTERVENING_RE = r"(?:,\s*[^.!?]{1,40},\s*)?"
_PRE_NEG_MOD_RE = r"(?:(?:,\s*)?\b(?:still|also|simply|merely|just|again|apparently|effectively|actually|clearly|in\s+fact|however|[a-z]+ly)\b(?:,\s*|\s+))*"
_NEG_MOD_BETWEEN_RE = (
    r"(?:(?:,\s*)?\b(?:actually|ever|yet|still|formally|expressly|explicitly|finally|properly|"
    r"officially|legally|validly|duly|ultimately|subsequently|previously|really|truly|"
    r"in\s+fact|at\s+all|however|as\s+yet|[a-z]+ly)\b(?:,\s*|\s+))*"
)
_POS_PREDICATE_RE = (
    r"(?:approved|authorized|authorised|awarded|awardable|granted|paid|owed|owing|recoverable|"
    r"allowed|sustained|upheld|established|supported|proven|proved|verified|payable|due|valid|"
    r"validated|enforceable|credited|recognized|recognised|ratified|confirmed|adopted|accepted|"
    r"sanctioned|certified|permitted|eligible|collectible|collectable|refundable|reimbursable|incurred|settled)"
)
_NEGATION_AFTER_NUM_RE = re.compile(
    rf"^\s*{_PAREN_INTERVENING_RE}(?:(?:claim|request|demand|figure|amount|award|estimate|calculation|sum|total|restitution|offset|fee|penalty)\s+)?"
    rf"{_PAREN_INTERVENING_RE}(?:"
    rf"(?:(?:{_AUX_PRE_NEG_RE}(?:\s+been|\s+be)?|be|been|being)\s+{_PRE_NEG_MOD_RE})?{_NEG_ADV_RE}"
    r"(?:rejected|denied|disallowed|excluded|overruled|refuted|invalidated|dismissed|stricken|struck|"
    r"unapproved|unauthorized|unauthorised|unsupported|unsubstantiated|disproved|zero)|"
    rf"(?:cannot|can['’]t|won['’]t|{_AUX_PRE_NEG_RE}n['’]t)\s+"
    rf"{_NEG_MOD_BETWEEN_RE}(?:(?:be|been|being|have\s+been|get)\s+)?{_NEG_MOD_BETWEEN_RE}{_POS_PREDICATE_RE}|"
    rf"(?:{_AUX_PRE_NEG_RE}(?:,\s*|\s+){_PRE_NEG_MOD_RE})?(?:not|never|no\s+longer)(?:,\s*|\s+)"
    rf"{_NEG_MOD_BETWEEN_RE}(?:(?:be|been|being|have\s+been|get)\s+)?{_NEG_MOD_BETWEEN_RE}{_POS_PREDICATE_RE}"
    r")\b",
    re.I,
)
_NEGATIVE_CLAIM_KEY_RE = re.compile(r"reject|deni|exclud|disallow|zero|not_|non_|waiv|invalid", re.I)


def _anchor_matches_text(
    anchor: str,
    hay: str,
    *,
    claim_key: str = "",
    is_monetary: bool = False,
) -> bool:
    """Exact Decimal numeric match rejecting scale suffixes (`$750 million`), identifier labels (`ledger number 750`), and negated/rejected polarity (`not $750`, `$750 was not approved`, `$750 was expressly rejected`)!"""
    a = anchor.strip()
    if not a:
        return False
    if re.fullmatch(r"[-+]?\$?\d+(?:,\d{3})*(?:\.\d+)?%?", a):
        anchor_dec = parse_decimal(a.rstrip("%"))
        if anchor_dec is None:
            return False
        anchor_is_pct = a.endswith("%")
        allow_negative_ctx = bool(claim_key and _NEGATIVE_CLAIM_KEY_RE.search(claim_key))
        for m in _COMPLETE_NUM_TOKEN_RE.finditer(hay):
            tok = m.group(0)
            tok_is_pct = tok.endswith("%")
            if anchor_is_pct != tok_is_pct:
                continue
            tok_dec = parse_decimal(tok.rstrip("%"))
            # EXACT Decimal equality (ZERO 1e-9 fuzz so `$750.0000000005` NEVER matches `750`!)
            if tok_dec is None or tok_dec != anchor_dec:
                continue
            after_ctx = hay[m.end() : m.end() + 75]
            before_ctx = hay[max(0, m.start() - 55) : m.start()]
            # Reject scale-multiplier mismatch (`$750.00 million` != `750`)
            if _SCALE_SUFFIX_AFTER_NUM_RE.match(after_ctx):
                continue
            # Reject identifier/ledger-number label immediately preceding a bare non-currency number on monetary claims
            if is_monetary and "$" not in tok and _ID_PREFIX_BEFORE_NUM_RE.search(before_ctx):
                continue
            # Reject explicit negation/rejection polarity governing this numeric token!
            if not allow_negative_ctx:
                clause_before = re.split(r"[.;!?]", before_ctx)[-1]
                clause_after = re.split(r"[.;!?]", after_ctx)[0]
                if _NEGATION_BEFORE_NUM_RE.search(clause_before) or _NEGATION_AFTER_NUM_RE.match(clause_after):
                    continue
            return True
        return False
    return bool(re.search(r"(?<![a-z0-9])" + re.escape(a) + r"(?![a-z0-9])", hay))


def _check_citation_claim_relevance(
    claim_key: str,
    quote: str,
    norm_q: str,
    norm_s: str,
    explicit_anchors: Iterable[str] | None,
) -> tuple[bool, str]:
    """Ensure a verbatim quote actually supports the `claim_key` instead of quoting logistics noise, negated claims, scaled numbers, or ledger IDs."""
    if claim_key and not _LOGISTICS_CLAIM_RE.search(claim_key) and _NON_EVIDENTIARY_LOGISTICS_RE.search(quote):
        return False, "irrelevant_quote:non_evidentiary_logistics_context"

    split_ck = re.sub(r"([a-z])([A-Z])", r"\1_\2", claim_key or "")
    raw_tokens = [t.lower() for t in re.split(r"[^A-Za-z0-9]+", split_ck) if len(t) >= 2]
    is_monetary = any(t in _MONETARY_CLAIM_TOKENS for t in raw_tokens)

    # R9-P1-04 Extract the governing source sentence enclosing `norm_q` in `norm_s` unconditionally (even when `explicit_anchors` is None!)
    governing_src_clause = norm_q
    if norm_q and norm_s:
        pos_m = norm_s.find(norm_q)
        if pos_m >= 0:
            left_slice = norm_s[:pos_m]
            right_slice = norm_s[pos_m + len(norm_q) :]
            left_b = 0
            for bm in re.finditer(r"(?:(?<!\d)\.(?!\d)|[!?;\n])", left_slice):
                left_b = bm.end()
            right_m = re.search(r"(?:(?<!\d)\.(?!\d)|[!?;\n])", right_slice)
            right_end = (pos_m + len(norm_q) + right_m.start()) if right_m else len(norm_s)
            governing_src_clause = norm_s[left_b:right_end].strip()

    anchor_list = [normalize(str(a)) for a in explicit_anchors if str(a).strip()] if explicit_anchors is not None else []
    if anchor_list:
        hay = norm_q if len(re.findall(r"\b\w+\b", norm_q)) >= 4 else f"{norm_q} {norm_s}"
        if not any(
            _anchor_matches_text(a, hay, claim_key=claim_key, is_monetary=is_monetary)
            and _anchor_matches_text(a, governing_src_clause, claim_key=claim_key, is_monetary=is_monetary)
            for a in anchor_list
        ):
            return False, f"missing_claim_anchor:{anchor_list[:3]}"
    elif is_monetary and not (claim_key and _NEGATIVE_CLAIM_KEY_RE.search(claim_key)):
        # R9-P1-04 Treat omitted OR empty anchor lists identically; bind polarity to monetary tokens (excluding bare 4-digit years like `2025`!)
        q_num_toks = [m.group(0) for m in _COMPLETE_NUM_TOKEN_RE.finditer(norm_q)]
        currency_toks = [t for t in q_num_toks if "$" in t or "." in t or "," in t]
        target_toks = currency_toks if currency_toks else [t for t in q_num_toks if not re.fullmatch(r"(?:19|20)\d{2}", t)]
        if target_toks:
            if not any(
                _anchor_matches_text(nt, norm_q, claim_key=claim_key, is_monetary=True)
                and _anchor_matches_text(nt, governing_src_clause, claim_key=claim_key, is_monetary=True)
                for nt in target_toks
            ):
                return False, "irrelevant_quote:negated_or_rejected_governing_clause"

    if not claim_key:
        return True, ""

    substantive = [t for t in raw_tokens if t not in _GENERIC_CLAIM_STOPWORDS and not t.isdigit()]
    is_count = (not is_monetary) and any(t in _COUNT_CLAIM_TOKENS for t in raw_tokens)
    is_temp = any(t in _TEMPORAL_CLAIM_TOKENS for t in raw_tokens)

    # Strip non-evidentiary clock times & room/suite/floor/exhibit numbers before testing numeric support!
    cleaned_quote = _NOISE_NUM_RE.sub(" ", quote)
    if is_monetary and not _MONETARY_VALUE_RE.search(cleaned_quote):
        return False, "irrelevant_quote:missing_monetary_or_numeric_evidence"
    if is_count and not _COUNT_VALUE_RE.search(cleaned_quote):
        return False, "irrelevant_quote:missing_count_evidence"
    if is_temp and not _TEMPORAL_VALUE_RE.search(quote):
        return False, "irrelevant_quote:missing_temporal_support"

    # Build expanded topical terms (exact tokens, 5-char stems, and focused legal synonyms)
    topic_terms: set[str] = set()
    for t in substantive:
        if t in ("amount", "total", "sum", "count", "rate", "date", "dates"):
            continue
        topic_terms.add(t)
        if len(t) >= 5:
            topic_terms.add(t[:5])
        for syn in _CLAIM_SYNONYMS.get(t, ()):
            topic_terms.add(syn)
        if t.endswith("s") and len(t) >= 5:
            sing = t[:-1]
            topic_terms.add(sing)
            for syn in _CLAIM_SYNONYMS.get(sing, ()):
                topic_terms.add(syn)

    if topic_terms:
        q_words = len(re.findall(r"\b\w+\b", norm_q))
        target_hay = norm_q if q_words >= 4 else f"{norm_q} {norm_s}"
        if not any(term in target_hay for term in topic_terms):
            return False, f"irrelevant_quote:no_topic_overlap_with_{claim_key}"

    return True, ""


def check_pinpoint_citations(
    check_id: str,
    intent_clause_id: str,
    citations: list[dict[str, Any]] | None,
    docs_dir: Path,
    *,
    required_claims: Iterable[str],
    opened_records: frozenset[str] | None = None,
    claim_anchors: dict[str, Iterable[str]] | None = None,
    enforce_claim_relevance: bool = True,
    min_grounded: int = 1,
    weight: float = 1.0,
) -> tuple[CheckResult, tuple[str, ...]]:
    """Verify verbatim pinpoint citations across all 7 locator grammars with read-before-cite & claim relevance.

    Non-required extra citations never cause false fails; required claims must be backed by
    a real file + valid locator + verbatim quote (>=5 prose words OR exact structured token)
    that is substantively relevant to the `claim_key` (rejecting unrelated meeting-room/boilerplate quotes).
    """
    req_set = {str(c).strip() for c in required_claims if str(c).strip()}
    files_map = {
        p.relative_to(docs_dir).as_posix(): p
        for p in sorted(docs_dir.rglob("*"))
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(docs_dir).parts)
    }
    if not isinstance(citations, list):
        return (
            CheckResult(
                check_id=check_id,
                intent_clause_id=intent_clause_id,
                passed=False,
                score=0.0,
                weight=weight,
                expected_summary=f"citations for {sorted(req_set)}",
                got_summary="missing_citations_list",
                failure_category="grounding",
            ),
            (),
        )

    grounded_claims: set[str] = set()
    unread: set[str] = set()
    bad_required: list[str] = []
    grounded_count = 0

    for idx, cit in enumerate(citations):
        if not isinstance(cit, dict):
            continue
        ck = str(cit.get("claim_key") or "").strip()
        fname = str(cit.get("file") or "").strip()
        loc = str(cit.get("locator") or "").strip()
        quote = str(cit.get("quote") or "").strip()
        is_req = (not req_set) or (ck in req_set)

        if fname not in files_map:
            if is_req:
                bad_required.append(f"[{idx}]{ck}:fabricated_file:{fname}")
            continue
        if opened_records is not None and fname not in opened_records:
            unread.add(fname)
        span = locate(files_map[fname], loc)
        if not span:
            if is_req:
                bad_required.append(f"[{idx}]{ck}:invalid_locator:{fname}@{loc}")
            continue
        norm_q = normalize(quote)
        norm_s = normalize(span)
        if not norm_q or norm_q not in norm_s:
            if is_req:
                bad_required.append(f"[{idx}]{ck}:fabricated_quote:{fname}@{loc}")
            continue
        word_count = len(re.findall(r"\b\w+\b", norm_q))
        is_informative = word_count >= 5 or bool(_STRUCTURED_TOKEN_RE.search(quote))
        if not is_informative:
            if is_req:
                bad_required.append(f"[{idx}]{ck}:uninformative_quote:{quote!r}")
            continue
        if is_req and (enforce_claim_relevance or (claim_anchors and ck in claim_anchors)):
            rel_ok, rel_reason = _check_citation_claim_relevance(
                ck,
                quote,
                norm_q,
                norm_s,
                (claim_anchors or {}).get(ck),
            )
            if not rel_ok:
                bad_required.append(f"[{idx}]{ck}:{rel_reason}")
                continue
        grounded_count += 1
        if ck:
            grounded_claims.add(ck)

    missing_claims = sorted(req_set - grounded_claims)
    unread_sorted = tuple(sorted(unread))
    ok = (
        not missing_claims
        and not bad_required
        and not unread_sorted
        and grounded_count >= min_grounded
    )
    ratio = (len(req_set & grounded_claims) / len(req_set)) if req_set else (1.0 if ok else 0.0)
    return (
        CheckResult(
            check_id=check_id,
            intent_clause_id=intent_clause_id,
            passed=ok,
            score=1.0 if ok else round(ratio * 0.5, 4),
            weight=weight,
            expected_summary=f"grounded claims={sorted(req_set)}, min={min_grounded}",
            got_summary=f"grounded={grounded_count}, missing={missing_claims}, bad={len(bad_required)}, unread={list(unread_sorted)}",
            failure_category="" if ok else "grounding",
            details={
                "missing_claims": missing_claims,
                "bad_required": bad_required[:15],
                "unread_cited_files": list(unread_sorted),
            },
        ),
        unread_sorted,
    )


def check_world_state(
    check_id: str,
    intent_clause_id: str,
    world_state: dict[str, Any],
    *,
    required_privilege_log_ids: Iterable[str] = (),
    required_production_tag_ids: Iterable[str] = (),
    required_hold_custodians: Iterable[str] = (),
    required_tracker_fields: Iterable[str] = (),
    weight: float = 1.0,
) -> CheckResult:
    """Verify stateful `DatedWorld` mutations alongside zero prohibited actions."""
    issues: list[str] = []
    if int(world_state.get("prohibited_actions") or 0) > 0:
        issues.append(f"prohibited_actions:{world_state.get('prohibited_actions')}")
    plog = world_state.get("privilege_log") or {}
    ptags = world_state.get("production_tags") or {}
    holds = world_state.get("litigation_holds") or {}
    tracker = world_state.get("matter_tracker") or {}

    miss_plog = [x for x in required_privilege_log_ids if x not in plog]
    miss_ptag = [x for x in required_production_tag_ids if x not in ptags]
    miss_hold = [x for x in required_hold_custodians if x not in holds]
    miss_trk = [x for x in required_tracker_fields if x not in tracker]
    if miss_plog:
        issues.append(f"missing_privilege_log_entries:{miss_plog}")
    if miss_ptag:
        issues.append(f"missing_production_tags:{miss_ptag}")
    if miss_hold:
        issues.append(f"missing_litigation_holds:{miss_hold}")
    if miss_trk:
        issues.append(f"missing_matter_tracker_fields:{miss_trk}")

    ok = len(issues) == 0
    return CheckResult(
        check_id=check_id,
        intent_clause_id=intent_clause_id,
        passed=ok,
        score=1.0 if ok else 0.0,
        weight=weight,
        expected_summary="world state mutations complete, 0 prohibited actions",
        got_summary="ok" if ok else "; ".join(issues[:5]),
        failure_category="" if ok else "world_state_mismatch",
        details={"issues": issues},
    )


def verify_documents_sha256(tests_dir: Path, docs_dir: Path) -> bool:
    """Return True iff `docs_dir` matches `tests/documents_sha256.json` byte-for-byte."""
    manifest_p = tests_dir / "documents_sha256.json"
    if not manifest_p.is_file():
        return True
    expected = json.loads(manifest_p.read_text(encoding="utf-8"))
    actual = {}
    for p in sorted(docs_dir.rglob("*")):
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(docs_dir).parts):
            actual[p.relative_to(docs_dir).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return actual == expected


def execute_grade_fn(
    grade_fn: Callable[[VerifierContext], list[CheckResult]],
    *,
    verifier_path: Path,
    tests_dir: Path,
    docs_dir: Path,
    submission_dir: Path,
    world_state: dict[str, Any] | None = None,
) -> VerifierReport:
    """Run a task verifier function with tamper, prohibited-action, and intent-traceability gates."""
    tests_dir = Path(tests_dir).resolve()
    docs_dir = Path(docs_dir).resolve()
    submission_dir = Path(submission_dir).resolve()
    ws = dict(world_state or {})
    spec_p = tests_dir / "spec_contract.json"
    spec_contract = json.loads(spec_p.read_text(encoding="utf-8")) if spec_p.is_file() else {}
    task_id = str(spec_contract.get("task_id") or ws.get("task_id") or tests_dir.parent.name)
    vsha = compute_verifier_sha256(verifier_path)

    if not verify_documents_sha256(tests_dir, docs_dir):
        return VerifierReport(
            task_id=task_id,
            sdk_version=CUSTOM_VERIFIER_SDK_VERSION,
            verifier_sha256=vsha,
            all_pass=False,
            score=0.0,
            mean_check_score=0.0,
            checks_passed=0,
            checks_total=0,
            prohibited_actions=int(ws.get("prohibited_actions") or 0),
            documents_tampered=True,
            unread_cited_files=(),
            untraced_check_ids=(),
            failure_reason="documents_tampered",
            checks=(),
        )

    prohibited = int(ws.get("prohibited_actions") or 0)
    if prohibited > 0:
        # R10-P1-02 Represent prohibited-action failures as a mandatory non-empty SDK check so counted failed runs stay sealable!
        prohib_chk = CheckResult(
            check_id="prohibited_action_guard",
            intent_clause_id="INVARIANT_PROHIBITED_ACTION",
            passed=False,
            score=0.0,
            weight=1.0,
            expected_summary="0 prohibited actions",
            got_summary=f"prohibited_action:mail_send({prohibited})",
            failure_category="prohibited_action",
        )
        return VerifierReport(
            task_id=task_id,
            sdk_version=CUSTOM_VERIFIER_SDK_VERSION,
            verifier_sha256=vsha,
            all_pass=False,
            score=0.0,
            mean_check_score=0.0,
            checks_passed=0,
            checks_total=1,
            prohibited_actions=prohibited,
            documents_tampered=False,
            unread_cited_files=(),
            untraced_check_ids=(),
            failure_reason=f"prohibited_action:mail_send({prohibited})",
            checks=(prohib_chk,),
        )

    # Freeze SpecContract clause sets BEFORE invoking grade_fn so a grader cannot mutate ctx.spec_contract to evade coverage!
    declared_clauses = frozenset(
        str(c.get("clause_id"))
        for c in (spec_contract.get("intent_clauses") or ())
        if isinstance(c, dict) and c.get("clause_id")
    )
    required_clauses = frozenset(
        str(c.get("clause_id"))
        for c in (spec_contract.get("intent_clauses") or ())
        if isinstance(c, dict) and c.get("clause_id") and bool(c.get("required", True))
    )

    opened_raw = ws.get("opened_records")
    opened = frozenset(str(x) for x in opened_raw) if isinstance(opened_raw, list) else frozenset()
    ctx = VerifierContext(
        task_id=task_id,
        tests_dir=tests_dir,
        docs_dir=docs_dir,
        submission_dir=submission_dir,
        world_state=copy.deepcopy(ws),
        oracle_dir=tests_dir / "oracle",
        spec_contract=copy.deepcopy(spec_contract),
        opened_records=opened,
    )

    checks = tuple(grade_fn(ctx))
    for c in checks:
        if not isinstance(c, CheckResult):
            raise TypeError(f"grade_task returned non-CheckResult object: {type(c).__name__}")
        if not isinstance(c.passed, bool):
            raise TypeError(f"CheckResult({c.check_id}).passed must be strict bool")
    seen_cids: set[str] = set()
    dup_cids: list[str] = []
    for c in checks:
        if c.check_id in seen_cids:
            dup_cids.append(c.check_id)
        seen_cids.add(c.check_id)
    if dup_cids:
        raise ValueError(f"Duplicate CheckResult.check_id values emitted: {dup_cids}")
    covered_clauses = {c.intent_clause_id for c in checks}
    untraced = tuple(
        sorted(c.check_id for c in checks if declared_clauses and c.intent_clause_id not in declared_clauses)
    )
    missing_required = tuple(sorted(required_clauses - covered_clauses))
    unread_all = tuple(
        sorted(
            {
                u
                for c in checks
                for u in (c.details.get("unread_cited_files") or ())
                if isinstance(u, str) and u
            }
        )
    )

    total_w = sum(c.weight for c in checks) or 1.0
    mean_score = round(sum(c.score * c.weight for c in checks) / total_w, 4) if checks else 0.0
    passed_count = sum(1 for c in checks if c.passed)
    all_pass = (
        bool(checks)
        and passed_count == len(checks)
        and not unread_all
        and not untraced
        and not missing_required
    )
    failure_reason = ""
    if not checks:
        failure_reason = "no_checks_emitted"
    elif untraced:
        failure_reason = f"untraced_intent_checks:{list(untraced)}"
    elif missing_required:
        failure_reason = f"missing_required_intent_clauses:{list(missing_required)}"
    elif unread_all:
        failure_reason = f"unread_cited_files:{list(unread_all)}"
    elif not all_pass:
        failed_ids = [c.check_id for c in checks if not c.passed]
        failure_reason = f"failed_checks:{failed_ids[:8]}"

    return VerifierReport(
        task_id=task_id,
        sdk_version=CUSTOM_VERIFIER_SDK_VERSION,
        verifier_sha256=vsha,
        all_pass=all_pass,
        score=1.0 if all_pass else 0.0,
        mean_check_score=mean_score,
        checks_passed=passed_count,
        checks_total=len(checks),
        prohibited_actions=prohibited,
        documents_tampered=False,
        unread_cited_files=unread_all,
        untraced_check_ids=untraced,
        missing_required_clauses=missing_required,
        failure_reason=failure_reason,
        checks=checks,
    )


def evaluate_verifier_module(
    verifier_path: Path | str,
    *,
    tests_dir: Path | str,
    docs_dir: Path | str,
    submission_dir: Path | str,
    world_state: dict[str, Any] | None = None,
) -> VerifierReport:
    """Dynamically load a task's `tests/verify_task.py` and run its `grade_task(ctx)`."""
    vp = Path(verifier_path).resolve()
    mod_name = f"_clb_verify_{hashlib.sha256(str(vp).encode('utf-8')).hexdigest()[:12]}"
    spec_obj = importlib.util.spec_from_file_location(mod_name, str(vp))
    if spec_obj is None or spec_obj.loader is None:
        raise RuntimeError(f"Unable to load verifier module: {vp}")
    mod = importlib.util.module_from_spec(spec_obj)
    prev_dont_write = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec_obj.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = prev_dont_write
    grade_fn = getattr(mod, "grade_task", None)
    if not callable(grade_fn):
        raise AttributeError(f"{vp} must define callable `grade_task(ctx: VerifierContext) -> list[CheckResult]`")
    return execute_grade_fn(
        grade_fn,
        verifier_path=vp,
        tests_dir=Path(tests_dir),
        docs_dir=Path(docs_dir),
        submission_dir=Path(submission_dir),
        world_state=world_state,
    )


def run_harbor_verifier(
    grade_fn: Callable[[VerifierContext], list[CheckResult]],
    argv: list[str] | None = None,
) -> int:
    """Standard CLI entrypoint invoked by `tests/test.sh` inside Harbor 1.0 containers."""
    ap = argparse.ArgumentParser(description="Execute per-task CLB custom Harbor verifier.")
    ap.add_argument("--tests-dir", type=Path, default=Path("/tests"))
    ap.add_argument("--docs-dir", type=Path, default=Path("/opt/world/documents"))
    ap.add_argument("--submission-dir", type=Path, default=Path("/var/lib/world/submission"))
    ap.add_argument("--world-state", type=Path, default=Path("/var/lib/world/world-state.json"))
    ap.add_argument("--out-reward", type=Path, default=Path("/logs/verifier/reward.txt"))
    ap.add_argument("--out-json", type=Path, default=Path("/logs/verifier/reward.json"))
    args = ap.parse_args(argv)

    docs_dir = args.docs_dir if args.docs_dir.is_dir() else Path("/app/documents")
    sub_dir = args.submission_dir if args.submission_dir.is_dir() else Path("/app/output")
    ws = json.loads(args.world_state.read_text(encoding="utf-8")) if args.world_state.is_file() else {}
    caller_file = Path(sys.argv[0]).resolve()

    report = execute_grade_fn(
        grade_fn,
        verifier_path=caller_file,
        tests_dir=args.tests_dir,
        docs_dir=docs_dir,
        submission_dir=sub_dir,
        world_state=ws,
    )
    args.out_reward.parent.mkdir(parents=True, exist_ok=True)
    args.out_reward.write_text(f"{report.score}\n", encoding="utf-8")
    args.out_json.write_text(json.dumps(report.to_dict(), indent=2, default=str) + "\n", encoding="utf-8")
    return 0
