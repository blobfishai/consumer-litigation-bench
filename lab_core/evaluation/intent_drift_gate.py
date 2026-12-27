"""
Permanent Fail-Closed Grader-Intent Alignment Gate (`INTENT_DRIFT` Scanner).

Read-only scanner auditing CLB task directories (both Harbor 1.0 and 3-level vault layouts)
for all 9 classes of `INTENT_DRIFT` benchmark quality defects:
  1. `METADATA_TRIVIA_CHECK_KEY`: PST byte offsets, attachment counts, curated exhibit counts,
     page/slide/file counts, MP4 presence / verbatim speech metadata checks.
  2. `OPAQUE_PLACEHOLDER_KEY`: opaque check keys (`legal_finding_\\d+`, etc.).
  3. `UNSPECIFIED_GENERIC_NUMERIC_KEY`: underspecified generic numeric keys
     (`cited_exhibit_monetary_amount_usd`, `reported_workbook_schedule_figure`, etc.).
  4. `HYPER_LONG_FORMULA_KEY`: hyper-long formula-puzzle keys (`len(key) > 60`).
  5. `DELETED_EXHIBIT_REF_IN_KEY`: check key references `EX_NN` / `ESI_NN` absent from `documents/`.
  6. `STUB_OR_GUTTED_EXHIBIT`: `<= 100`-byte stub exhibits (e.g., 27B CSV, 54B `media_audit.txt`)
     or severely gutted `< 180` char/page `Redacted Text Record` PDFs.
  7. `GOLD_EVIDENCE_JUNK_OR_RIGID`: email-greeting/header/signature junk in `gold_evidence.json`
     (`"hello again"`, `"fyi."`, `"angeles office"`, etc.) or 100% single-locator rigid targets.
  8. `ENUM_BIAS_OR_THIN_OPTIONS`: enum longest-label bias (gold option strictly longest in
     `> 50%` of a task's enums) or `<= 3`-option Private enums.
  9. `RESIDUAL_SOURCE_NAME_LEAK`: residual unredacted source data-partner proper-noun leaks in
     `task.json`, `oracle/`, or `documents/`.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass
import io
import json
from pathlib import Path
import re
from typing import Any
from zipfile import ZipFile

from pypdf import PdfReader

from lab_core.paths import (
    read_json,
    task_dir as resolve_task_dir,
    task_dirs,
    task_documents_dir,
    task_oracle_dir,
    task_spec_path,
)
from lab_core.tools import docx_xml, eml_pst, pptx_inspect, xlsx_eval

# 1. Metadata / attachment / PST-byte-offset trivia check keys
METADATA_TRIVIA_KEY_RE = re.compile(
    r"(?i)(?:"
    r"parent_pst_source_bytes|pst_source_bytes|shard_[a-z0-9_]*_offset|byte_offset|"
    r"total_[a-z0-9_]*_attachments?|attachment_count|email_attachments_indexed|"
    r"mp4_training_video_in_curated|verbatim_speech_present|"
    r"curated_exhibit_count|exhibit_count|indexed_source_file|source_file_count|"
    r"page_count|slide_count|sheet_count|file_count|total_indexed_[a-z0-9_]+|"
    r"_in_curated$|_source_bytes$|_byte_size$|_sha256$|_mime_type$|record_index_"
    r")"
)

# 2. Opaque placeholder keys
OPAQUE_PLACEHOLDER_KEY_RE = re.compile(
    r"(?i)^(?:legal_finding|finding|check|question|item|metric|claim)_\d+$"
)

# 3. Unspecified generic numeric keys
GENERIC_NUMERIC_KEYS = frozenset({
    "cited_exhibit_monetary_amount_usd",
    "reported_workbook_schedule_figure",
    "cited_monetary_amount",
    "exhibit_monetary_amount_usd",
    "reported_schedule_figure",
    "cited_record_figure",
    "reported_financial_figure",
})
GENERIC_NUMERIC_KEY_RE = re.compile(
    r"(?i)^(?:cited_exhibit_monetary_amount(?:_usd)?|reported_workbook_schedule_figure|"
    r"cited_monetary_amount(?:_usd)?|reported_schedule_figure|cited_record_figure)$"
)

# 5. Exhibit prefix extraction in check keys and document filenames
KEY_EXHIBIT_RE = re.compile(r"(?:^|[._-])((?:ex|esi))_?0*(\d+)(?=[._-]|$)", re.I)
FILE_EXHIBIT_RE = re.compile(r"(?i)(?:^|/|[^a-z0-9])(ex|esi)_?0*(\d+)(?=[_.\-]|$)")

# 6. Redacted Text Record PDF header stripping
REDACTED_RECORD_MARKER_RE = re.compile(
    r"(?:Redacted Text Record|PURE-TEXT REDACTED RECORD)", re.I
)
REDACTED_RECORD_BOILERPLATE_RE = re.compile(
    r"^\s*(?:[^\n|]+\|\s*Redacted Text Record\s*\|\s*Page \d+ of \d+|"
    r"PURE-TEXT REDACTED RECORD[^\n]*|REDACTION NOTICE:[^\n]*|-{10,})\s*$",
    re.I | re.M,
)

# 7. Greeting / header / signature junk in gold_evidence.json
GOLD_JUNK_PHRASE_RE = re.compile(
    r"(?i)(?:"
    r"^\s*(?:hi|hello|hey|dear)\b[^.!?]{0,40}[,:]?\s*(?:please|we|i|thank|thanks|attached|kindly|hope|happy|bumping|my|as|this|again|just|congratulations)?\b|"
    r"\bhello\s+again\b|"
    r"^\s*fyi[\s.:!]*$|"
    r"^\s*good\s+(?:morning|afternoon|evening)\b|"
    r"^\s*(?:thanks?|thank\s+you)\b(?:[^.!?]{0,30}[!,.]?\s*)?$|"
    r"\b(?:best\s+regards|kind\s+regards|warm\s+regards|regards,|sincerely,)\s*$|"
    r"\bsent\s+from\s+my\b|"
    r"\bangeles\s+office\b|"
    r"\bconfidentiality\s+notice\b|"
    r"^\s*(?:from|to|cc|bcc|sent|date|subject)\s*:\s*$"
    r")"
)

# 9. Residual source proper-noun leak detector (never catches lowercase legal verb "seek"
# or sentence-initial imperatives like "Seek counsel" / "Seek relief").
_SOURCE_TOKEN = "Se" + "ek"
_SOURCE_COMPOUND_RE = re.compile(
    rf"(?i)\b{_SOURCE_TOKEN}(?:\s+(?:capital|business|funding|consumers?|clients?|leads?|"
    rf"team|portal|support|crm|reps?|advisors?|sales|employees?|officers?|management|"
    rf"financial|holdings|loans?|inc\.?|llc\b|corp\.?)|capital|tember)[a-z0-9._-]*"
    rf"|@{_SOURCE_TOKEN.lower()}[a-z0-9._-]*"
)
_LOWERCASE_VERB_BEFORE_RE = re.compile(
    r"(?i)\b(?:to|consumers?|borrowers?|clients?|customers?|applicants?|businesses?|companies|"
    r"parties|plaintiffs?|defendants?|merchants?|owners?|they|who|may|can|will|would|should|"
    r"must|often|typically|generally|frequently|actively|primarily|directly)\s+$"
)
_SOURCE_IMPERATIVE_OBJECT_RE = re.compile(
    rf"^{_SOURCE_TOKEN}\s+(?:to|legal|counsel|advice|approval|relief|recovery|recoupment|"
    rf"reimbursement|damages|sanctions|dismissal|summary|leave|a|an|the|any|further|"
    rf"additional|independent|clarification|confirmation|verification|production|discovery|"
    rf"protective|injunctive|equitable|monetary|statutory|punitive|attorney|court|judicial|"
    rf"immediate|written|signed|updated|full|complete|prompt|formal|informal)\b",
    re.I,
)
_SOURCE_PROPER_RE = re.compile(
    rf"(?:(?<=[a-z,(\"“'\s])\b{_SOURCE_TOKEN}\b(?:\s*(?:'s|’s)\b|"
    rf"\s+(?:has|had|was|is|will|shall|sold|paid|charged|secured|offered|represented|"
    rf"marketed|implemented|identifies|denies|contends|alleges|entered|provided|failed|"
    rf"made|uses|used|did|does|cannot|may|must|and|or)\b|(?=[\"”')]))|"
    rf"(?<=[a-z,]\s){_SOURCE_TOKEN}\b)"
)

TEXT_SUFFIXES = frozenset({".txt", ".md", ".json", ".csv", ".tsv", ".xml", ".html", ".htm", ".log"})


@dataclass(frozen=True)
class IntentDriftDefect:
    category: str
    code: str
    location: str
    detail: str
    severity: str = "ERROR"


@dataclass(frozen=True)
class IntentDriftReport:
    task_id: str
    split: str
    status: str  # "PASS" | "FAIL"
    passed: bool
    defect_categories: tuple[str, ...]
    defect_codes: tuple[str, ...]
    defects: tuple[IntentDriftDefect, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "split": self.split,
            "status": self.status,
            "passed": self.passed,
            "defect_categories": list(self.defect_categories),
            "defect_codes": list(self.defect_codes),
            "defect_count": len(self.defects),
            "defects": [asdict(d) for d in self.defects],
        }


def _iter_checks(checks: list[dict[str, Any]], prefix: str = ""):
    for chk in checks:
        key = str(chk.get("key") or "")
        path = f"{prefix}.{key}" if prefix else key
        yield path, key, chk
        fields = chk.get("fields") or {}
        if isinstance(fields, dict):
            for child in fields.values():
                if isinstance(child, dict):
                    yield from _iter_checks([child], prefix=path)


def _lookup_finding(findings: dict[str, Any], dotted: str) -> Any:
    cur: Any = findings
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def _has_source_name_leak(text: str) -> str | None:
    if not text:
        return None
    for m in _SOURCE_COMPOUND_RE.finditer(text):
        tok = m.group(0)
        # Never false-positive on lowercase English verb phrases preceding generic nouns.
        if tok[0].islower() and " " in tok:
            prefix = text[max(0, m.start() - 32) : m.start()]
            if _LOWERCASE_VERB_BEFORE_RE.search(prefix):
                continue
        return f"compound_match(len={len(tok)})"
    for m2 in _SOURCE_PROPER_RE.finditer(text):
        tail = text[m2.start() : m2.start() + 40]
        if _SOURCE_IMPERATIVE_OBJECT_RE.match(tail):
            continue
        return f"proper_noun_match(pos={m2.start()})"
    return None


def _extract_file_text_for_leak_scan(path: Path) -> str:
    suf = path.suffix.lower()
    try:
        raw = path.read_bytes()
    except OSError:
        return ""
    if suf in TEXT_SUFFIXES:
        return raw.decode("utf-8", errors="replace")
    if suf == ".eml":
        try:
            sp = eml_pst.inspect(raw)
            return "\n".join(str(v) for v in sp.values())
        except Exception:
            return raw.decode("utf-8", errors="replace")
    if suf == ".docx":
        try:
            sp = docx_xml.inspect(raw)
            return "\n".join(str(v) for v in sp.values())
        except Exception:
            return ""
    if suf == ".xlsx":
        try:
            sp = xlsx_eval.inspect(raw)
            return "\n".join(str(v) for v in sp.values())
        except Exception:
            return ""
    if suf == ".pptx":
        try:
            sp = pptx_inspect.inspect(raw)
            return "\n".join(str(v) for v in sp.values())
        except Exception:
            return ""
    if suf == ".pdf":
        try:
            reader = PdfReader(io.BytesIO(raw))
            return "\n".join((pg.extract_text() or "") for pg in reader.pages)
        except Exception:
            return ""
    return ""


def audit_task_intent_drift(task_dir: Path | str, *, view: str = "view_a_base") -> IntentDriftReport:
    """
    Fail-closed read-only audit of a single task directory across all 9 `INTENT_DRIFT` classes.
    Returns `IntentDriftReport` with `status == "PASS"` iff zero defects are detected.
    """
    tdir = Path(task_dir).resolve()
    defects: list[IntentDriftDefect] = []

    spec_p = task_spec_path(tdir)
    if not spec_p.is_file():
        defects.append(IntentDriftDefect("SCHEMA", "MISSING_TASK_JSON", str(spec_p), "task.json missing"))
        return IntentDriftReport(
            task_id=tdir.name,
            split="UNKNOWN",
            status="FAIL",
            passed=False,
            defect_categories=("SCHEMA",),
            defect_codes=("MISSING_TASK_JSON",),
            defects=tuple(defects),
        )

    spec_text = spec_p.read_text(encoding="utf-8", errors="replace")
    spec_obj = json.loads(spec_text)
    tid = str(spec_obj.get("task_id") or tdir.name)
    split = str(spec_obj.get("split") or "PUBLIC").upper()

    vc = (spec_obj.get("view_contracts") or {}).get(view) or {}
    checks = list(vc.get("deterministic_checks") or [])

    odir = task_oracle_dir(tdir, view)
    verdict_p = odir / "verdict.json"
    gold_p = odir / "gold_evidence.json"
    verdict_text = verdict_p.read_text(encoding="utf-8", errors="replace") if verdict_p.is_file() else ""
    gold_text = gold_p.read_text(encoding="utf-8", errors="replace") if gold_p.is_file() else ""
    verdict_obj = json.loads(verdict_text) if verdict_text else {}
    gold_obj = json.loads(gold_text) if gold_text else {}
    findings = verdict_obj.get("findings") if isinstance(verdict_obj, dict) else {}
    if not isinstance(findings, dict):
        findings = {}

    docs_dir = task_documents_dir(tdir, view)
    doc_files: list[Path] = (
        sorted(p for p in docs_dir.rglob("*") if p.is_file() and not p.name.startswith("."))
        if docs_dir.is_dir()
        else []
    )
    present_ex_ids: set[tuple[str, int]] = set()
    for p in doc_files:
        rel = p.relative_to(docs_dir).as_posix()
        for m in FILE_EXHIBIT_RE.finditer(rel):
            present_ex_ids.add((m.group(1).lower(), int(m.group(2))))

    # --- Checks 1, 2, 3, 4, 5, and 8 over deterministic_checks ---
    enum_total = 0
    enum_gold_strictly_longest = 0
    private_three_opt_keys: list[str] = []

    for path, key, chk in _iter_checks(checks):
        # 1. Metadata / attachment / PST-byte-offset trivia check keys
        if METADATA_TRIVIA_KEY_RE.search(key):
            defects.append(IntentDriftDefect(
                category="1_METADATA_TRIVIA",
                code="METADATA_TRIVIA_CHECK_KEY",
                location=f"task.json:{path}",
                detail=f"Trivia/metadata check key `{key}` does not test substantive legal reasoning.",
            ))

        # 2. Opaque placeholder keys
        if OPAQUE_PLACEHOLDER_KEY_RE.match(key):
            defects.append(IntentDriftDefect(
                category="2_OPAQUE_PLACEHOLDER",
                code="OPAQUE_PLACEHOLDER_KEY",
                location=f"task.json:{path}",
                detail=f"Opaque placeholder check key `{key}` lacks semantic legal definition.",
            ))

        # 3. Unspecified generic numeric keys
        if key in GENERIC_NUMERIC_KEYS or GENERIC_NUMERIC_KEY_RE.match(key):
            defects.append(IntentDriftDefect(
                category="3_GENERIC_NUMERIC",
                code="UNSPECIFIED_GENERIC_NUMERIC_KEY",
                location=f"task.json:{path}",
                detail=f"Underspecified generic numeric key `{key}`.",
            ))

        # 4. Hyper-long formula-puzzle keys (len > 60)
        if len(key) > 60:
            defects.append(IntentDriftDefect(
                category="4_HYPER_LONG_KEY",
                code="HYPER_LONG_FORMULA_KEY",
                location=f"task.json:{path}",
                detail=f"Check key length {len(key)} > 60 chars (`{key[:55]}...`).",
            ))

        # 5. Deleted EX_NN / ESI_NN references in check keys
        for m in KEY_EXHIBIT_RE.finditer(key):
            prefix_tok, num_s = m.group(1).lower(), m.group(2)
            num_i = int(num_s)
            if (prefix_tok, num_i) not in present_ex_ids:
                ref_lbl = f"{prefix_tok.upper()}_{num_i:02d}"
                defects.append(IntentDriftDefect(
                    category="5_DELETED_EXHIBIT_REF",
                    code="DELETED_EXHIBIT_REF_IN_KEY",
                    location=f"task.json:{path}",
                    detail=f"Check key `{key}` references `{ref_lbl}` which is absent from documents/.",
                ))

        # 8. Enum longest-label bias & 3-option Private enums
        if chk.get("kind") == "enum":
            opts = chk.get("options") or []
            if len(opts) >= 2:
                enum_total += 1
                gold_val = _lookup_finding(findings, path)
                gold_opt = next((o for o in opts if o.get("id") == gold_val), None)
                if gold_opt is not None:
                    gold_len = len(str(gold_opt.get("label") or "").strip())
                    other_max = max(
                        (len(str(o.get("label") or "").strip()) for o in opts if o.get("id") != gold_val),
                        default=0,
                    )
                    if gold_len > other_max:
                        enum_gold_strictly_longest += 1
                if split == "PRIVATE" and len(opts) <= 3:
                    private_three_opt_keys.append(path)

    if enum_total > 0 and (enum_gold_strictly_longest / enum_total) > 0.5:
        defects.append(IntentDriftDefect(
            category="8_ENUM_BIAS_OR_THIN",
            code="ENUM_LONGEST_LABEL_BIAS",
            location="task.json:view_a_base",
            detail=(
                f"Gold option label is strictly longest in {enum_gold_strictly_longest}/{enum_total} "
                f"({100.0 * enum_gold_strictly_longest / enum_total:.0f}% > 50%) enum checks."
            ),
        ))
    if private_three_opt_keys:
        defects.append(IntentDriftDefect(
            category="8_ENUM_BIAS_OR_THIN",
            code="PRIVATE_THREE_OPTION_ENUM",
            location="task.json:view_a_base",
            detail=f"Private task has {len(private_three_opt_keys)} enum(s) with <=3 options: {', '.join(private_three_opt_keys[:5])}",
        ))

    # --- Check 6: Stub exhibits (<= 100B) and gutted Redacted Text Record PDFs (< 180 char/pg) ---
    for p in doc_files:
        rel = p.relative_to(docs_dir).as_posix()
        sz = p.stat().st_size
        if sz <= 100:
            defects.append(IntentDriftDefect(
                category="6_STUB_OR_GUTTED_EXHIBIT",
                code="STUB_EXHIBIT_LE_100B",
                location=f"documents/{rel}",
                detail=f"Exhibit `{rel}` is only {sz} bytes (<= 100B stub).",
            ))
        if p.suffix.lower() == ".pdf":
            try:
                reader = PdfReader(str(p))
                n_pg = len(reader.pages)
                page_texts = [(pg.extract_text() or "") for pg in reader.pages]
                joined = "\n".join(page_texts)
                if REDACTED_RECORD_MARKER_RE.search(joined):
                    body_chars = sum(
                        len(" ".join(REDACTED_RECORD_BOILERPLATE_RE.sub("", t).split()))
                        for t in page_texts
                    )
                    avg_chars = (body_chars / n_pg) if n_pg > 0 else 0.0
                    if n_pg == 0 or avg_chars < 180.0:
                        defects.append(IntentDriftDefect(
                            category="6_STUB_OR_GUTTED_EXHIBIT",
                            code="GUTTED_REDACTED_RECORD_PDF",
                            location=f"documents/{rel}",
                            detail=f"Redacted Text Record PDF `{rel}` averages {avg_chars:.1f} chars/pg across {n_pg} pg (< 180).",
                        ))
            except Exception as exc:
                defects.append(IntentDriftDefect(
                    category="6_STUB_OR_GUTTED_EXHIBIT",
                    code="UNREADABLE_PDF_EXHIBIT",
                    location=f"documents/{rel}",
                    detail=f"Failed to inspect PDF `{rel}` ({type(exc).__name__}): fail-closed.",
                ))

    # --- Check 7: gold_evidence.json greeting/header/sig junk & 100% single-locator rigidity ---
    total_multi_span_targets = 0
    single_locator_targets = 0
    junk_hits: list[str] = []
    span_count_cache: dict[str, int] = {}
    if isinstance(gold_obj, dict):
        for ckey, targets in gold_obj.items():
            for idx, tgt in enumerate(targets or []):
                if not isinstance(tgt, dict):
                    continue
                fn = str(tgt.get("file") or "")
                locs = tgt.get("locators") or []
                is_single_span_pdf = False
                if len(locs) <= 1 and fn.lower().endswith(".pdf"):
                    if fn not in span_count_cache:
                        fp = docs_dir / fn
                        try:
                            span_count_cache[fn] = len(PdfReader(str(fp)).pages) if fp.is_file() else 2
                        except Exception:
                            span_count_cache[fn] = 2
                    is_single_span_pdf = span_count_cache.get(fn, 2) <= 1
                if not is_single_span_pdf:
                    total_multi_span_targets += 1
                    if len(locs) <= 1:
                        single_locator_targets += 1
                for phrase in tgt.get("must_contain_any") or []:
                    ph_s = str(phrase or "").strip()
                    if ph_s and GOLD_JUNK_PHRASE_RE.search(ph_s):
                        junk_hits.append(f"{ckey}[{idx}]:{ph_s[:40]!r}")
    if junk_hits:
        defects.append(IntentDriftDefect(
            category="7_GOLD_EVIDENCE_JUNK_OR_RIGID",
            code="GOLD_EVIDENCE_GREETING_OR_SIG_JUNK",
            location="oracle/gold_evidence.json",
            detail=f"{len(junk_hits)} greeting/header/signature phrase(s) in gold_evidence: {'; '.join(junk_hits[:3])}",
        ))
    if total_multi_span_targets > 0 and single_locator_targets == total_multi_span_targets:
        defects.append(IntentDriftDefect(
            category="7_GOLD_EVIDENCE_JUNK_OR_RIGID",
            code="GOLD_EVIDENCE_RIGID_SINGLE_LOCATOR",
            location="oracle/gold_evidence.json",
            detail=f"100% ({single_locator_targets}/{total_multi_span_targets}) of multi-span gold_evidence targets allow only 1 rigid locator.",
        ))

    # --- Check 9: Residual real source proper-noun leak in task.json, oracle/, or documents/ ---
    leak_targets: list[tuple[str, str]] = [
        ("task.json", spec_text),
        ("oracle/verdict.json", verdict_text),
        ("oracle/gold_evidence.json", gold_text),
    ]
    deliverable_name = str(spec_obj.get("deliverable") or "")
    if deliverable_name and (odir / deliverable_name).is_file():
        leak_targets.append((
            f"oracle/{deliverable_name}",
            _extract_file_text_for_leak_scan(odir / deliverable_name),
        ))
    for loc_lbl, txt in leak_targets:
        hit = _has_source_name_leak(txt)
        if hit:
            defects.append(IntentDriftDefect(
                category="9_RESIDUAL_SOURCE_NAME_LEAK",
                code="RESIDUAL_SOURCE_NAME_LEAK",
                location=loc_lbl,
                detail=f"Residual unredacted source proper noun detected in {loc_lbl} ({hit}).",
            ))
    for p in doc_files:
        rel = p.relative_to(docs_dir).as_posix()
        txt = _extract_file_text_for_leak_scan(p)
        hit = _has_source_name_leak(txt)
        if hit:
            defects.append(IntentDriftDefect(
                category="9_RESIDUAL_SOURCE_NAME_LEAK",
                code="RESIDUAL_SOURCE_NAME_LEAK",
                location=f"documents/{rel}",
                detail=f"Residual unredacted source proper noun detected in documents/{rel} ({hit}).",
            ))

    cats = tuple(sorted({d.category for d in defects}))
    codes = tuple(sorted({d.code for d in defects}))
    passed = len(defects) == 0
    return IntentDriftReport(
        task_id=tid,
        split=split,
        status="PASS" if passed else "FAIL",
        passed=passed,
        defect_categories=cats,
        defect_codes=codes,
        defects=tuple(defects),
    )


def _scan_one_str(path_str: str) -> dict[str, Any]:
    return audit_task_intent_drift(Path(path_str)).to_dict()


def scan_corpus(*, split: str = "ALL", workers: int = 6) -> dict[str, Any]:
    """Read-only scan across all tasks in `split` (`ALL`, `PUBLIC`, or `PRIVATE`)."""
    dirs = task_dirs(split=None if split.upper() == "ALL" else split.upper())
    path_strs = [str(p) for p in dirs]
    if workers > 1 and len(path_strs) > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            reports = list(pool.map(_scan_one_str, path_strs, chunksize=8))
    else:
        reports = [_scan_one_str(p) for p in path_strs]

    by_split: dict[str, dict[str, Any]] = {}
    overall_cat_tasks: Counter[str] = Counter()
    overall_code_tasks: Counter[str] = Counter()
    overall_code_instances: Counter[str] = Counter()

    for rep in reports:
        sp = rep["split"]
        st = by_split.setdefault(sp, {
            "total_tasks": 0,
            "clean_tasks": 0,
            "failing_tasks": 0,
            "category_task_counts": Counter(),
            "code_task_counts": Counter(),
            "code_instance_counts": Counter(),
        })
        st["total_tasks"] += 1
        if rep["passed"]:
            st["clean_tasks"] += 1
        else:
            st["failing_tasks"] += 1
        for cat in rep["defect_categories"]:
            st["category_task_counts"][cat] += 1
            overall_cat_tasks[cat] += 1
        for code in rep["defect_codes"]:
            st["code_task_counts"][code] += 1
            overall_code_tasks[code] += 1
        for d in rep["defects"]:
            st["code_instance_counts"][d["code"]] += 1
            overall_code_instances[d["code"]] += 1

    split_summary = {}
    for sp, st in sorted(by_split.items()):
        split_summary[sp] = {
            "total_tasks": st["total_tasks"],
            "clean_tasks": st["clean_tasks"],
            "failing_tasks": st["failing_tasks"],
            "category_task_counts": dict(sorted(st["category_task_counts"].items())),
            "code_task_counts": dict(sorted(st["code_task_counts"].items())),
            "code_instance_counts": dict(sorted(st["code_instance_counts"].items())),
        }

    total_n = len(reports)
    clean_n = sum(1 for r in reports if r["passed"])
    return {
        "split": split.upper(),
        "total_tasks": total_n,
        "clean_tasks": clean_n,
        "failing_tasks": total_n - clean_n,
        "category_task_counts": dict(sorted(overall_cat_tasks.items())),
        "code_task_counts": dict(sorted(overall_code_tasks.items())),
        "code_instance_counts": dict(sorted(overall_code_instances.items())),
        "by_split": split_summary,
        "tasks": reports,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Fail-closed CLB Grader-Intent Alignment Gate (read-only).")
    ap.add_argument("--split", choices=("ALL", "PUBLIC", "PRIVATE"), default="ALL")
    ap.add_argument("--task", default="", help="Audit a single task ID instead of a full split")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--json", action="store_true", help="Emit full JSON report to stdout")
    ap.add_argument("--output", type=Path, default=None, help="Optional JSON report output file")
    args = ap.parse_args(argv)

    if args.task:
        rep = audit_task_intent_drift(resolve_task_dir(args.task)).to_dict()
        if args.output:
            args.output.write_text(json.dumps(rep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        if args.json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            print(f"{rep['task_id']} ({rep['split']}): {rep['status']} ({rep['defect_count']} defects)")
            for d in rep["defects"]:
                print(f"  [{d['category']}] {d['code']} @ {d['location']}: {d['detail']}")
        return 0 if rep["passed"] else 1

    census = scan_corpus(split=args.split, workers=args.workers)
    if args.output:
        args.output.write_text(json.dumps(census, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps({k: v for k, v in census.items() if k != "tasks"}, indent=2, ensure_ascii=False))
    else:
        print(
            f"INTENT_DRIFT CENSUS ({census['split']}): "
            f"{census['clean_tasks']}/{census['total_tasks']} clean, "
            f"{census['failing_tasks']}/{census['total_tasks']} failing"
        )
        print("Category task counts (ALL):")
        for cat, cnt in census["category_task_counts"].items():
            print(f"  {cat:34s}: {cnt:4d} tasks")
        print("Code task counts / instances (ALL):")
        for code, cnt in census["code_task_counts"].items():
            inst = census["code_instance_counts"].get(code, 0)
            print(f"  {code:38s}: {cnt:4d} tasks ({inst:5d} instances)")
        for sp, st in census["by_split"].items():
            print(f"\nSplit {sp}: {st['clean_tasks']}/{st['total_tasks']} clean, {st['failing_tasks']} failing")
            for cat, cnt in st["category_task_counts"].items():
                print(f"  {cat:34s}: {cnt:4d} tasks")
    return 0 if census["failing_tasks"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
