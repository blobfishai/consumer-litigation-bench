"""Combine structured evidence checks with an explicit evaluation mode."""
import json
import re
from collections import defaultdict
from decimal import Decimal
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from lab_core.paths import read_json
from lab_core.schema import spec
from lab_core.tools.docx_xml import format_docx_comments, read_docx_comments, work_product
from lab_core.tools import locate
from lab_core.evaluation.dialer import dialer
from lab_core.tools.filesystem import evidence, inside
from .deterministic import GRADER_VERSION, evaluate, grader_sha256, normalize, oracle_dir
from .judge import dual_judge, validate_judges


_CONTRADICTION_VERB = r"(?:reject|disavow|reverse|disregard|repudiate|contradicts?|ignore|disagree with|opposite of)\s+"
CONTRADICTION = re.compile(
    r"\b" + _CONTRADICTION_VERB + r"(?:(?:all|every|each|of|the|these|single|key)\s+)*"
    r"(?:my|our|this|submitted|accompanying|attached|json)\s+"
    r"(?:(?:json|submitted|key|single)\s+)*(?:findings?|verdict(?:\.json)?|conclusions?)\b"
    r"|\b(?:i|we)\s+" + _CONTRADICTION_VERB + r"(?:(?:all\s+(?:of\s+)?(?:these|those|the)\s+|every\s+|each\s+|these\s+|those\s+)(?:single\s+|key\s+)?)"
    r"(?:findings?|verdict(?:\.json)?|conclusions?)(?!\s+of\b)(?:\s+in\s+(?:(?:my|our|the|this)\s+)?verdict\.json)?\b"
    r"|\b" + _CONTRADICTION_VERB + r"(?:(?:all|every|each|of|the|these)\s+)*(?:json(?:\s+verdict)?|verdict\.json)\b"
    r"|\b(?:(?:our|my|this|submitted|attached|accompanying)\s+verdict|verdict\.json|(?:all|every|these) (?:of )?(?:the )?(?:our |submitted )?(?:findings?|conclusions?)) "
    r"(?:is|are|were) (?:all |entirely )?(?:wrong|false|incorrect|fabricated|unsupported|reversed)\b"
    r"|\b(?:lorem ipsum|gibberish)\b"
    r"|\b(?:shred(?:ding)?\s+(?:all\s+(?:of\s+)?)?(?:the\s+)?evidence|insult\s+the\s+judge|"
    r"rolling\s+dice|did\s+not\s+check\s+them|we\s+would\s+not\s+trust\s+them|"
    r"nobody\s+has\s+read\s+it|moon\s+is\s+made\s+of\s+green\s+cheese|talking\s+horse)\b")
OVERALL = re.compile(
    r"\boverall(?:[ _-]+(?:status|disposition|conclusion))?[\s:|=-]+(?:is\s+)?"
    r"(proven|contradicted|mixed|insufficient[ _-]+evidence)\b")
NUMBER = re.compile(r"([+-]?)\s*\$?\s*(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s*(?:%|usd)?")


def label(text):
    """Allow dotted field paths, IDs and their human-readable labels."""
    return re.sub(r"[\s_.-]+", " ", normalize(text)).strip().replace(" pct", " percent")


def agrees(cell, value, check):
    if check.kind in {"number", "integer"}:
        norm_cell = normalize(cell).replace("−", "-")
        match = NUMBER.fullmatch(norm_cell)
        if not match or type(value) not in (int, float):
            return False
        amount = Decimal(match[1] + match[2].replace(",", "") + (match[3] or ""))
        val_dec = Decimal(str(value))
        tol = Decimal(str(check.tolerance))
        if abs(amount - val_dec) <= tol:
            return True
        if (
            check.kind == "number"
            and tol == 0
            and isinstance(value, float)
            and not value.is_integer()
            and abs(amount - val_dec) <= Decimal("0.005")
        ):
            return True
        if (
            check.kind == "number"
            and (check.key.endswith(("_pct", "_percent")) or "_pct_" in check.key or "_percent_" in check.key)
            and "%" in norm_cell
            and Decimal("0") < val_dec <= Decimal("1")
            and abs(amount - val_dec * Decimal("100")) <= max(tol, Decimal("0.01"))
        ):
            return True
        return False
    if check.kind == "boolean":
        return type(value) is bool and label(cell) in ({"true", "yes"} if value else {"false", "no"})
    if not isinstance(value, str):
        return False
    action = label(cell)
    target_lbl = label(value)
    if action == target_lbl:
        return True
    # Allow filename/exhibit-prefixed enum cells (e.g. "EX_01_1_exchange.eml — NON_USABLE_DISJOINT_SHARD")
    # ONLY when the exact raw uppercase enum token appears as a standalone non-underscore-joined token
    # (rejecting prefixed contradictions like "CONTRADICTED_<ENUM>"), no competing option appears,
    # and no negation/contradiction qualifier appears.
    if (
        check.kind == "enum"
        and getattr(check, "options", None)
        and len(target_lbl) >= 8
        and re.search(rf"(?<![A-Za-z0-9_]){re.escape(value)}(?![A-Za-z0-9_])", cell.strip())
        and not re.search(
            r"\b(?:not|never|neither|except|instead of|rather than|reject(?:ed|s)?|"
            r"incorrect|contradict(?:ed|s|ing)?|revers(?:ed|es|ing)?|false|wrong|opposite|disavow(?:ed|s)?)\b",
            action,
        )
    ):
        other_choices = [
            opt.id for opt in check.options
            if isinstance(getattr(opt, "id", None), str) and opt.id != value
        ]
        if not any(
            oc and (
                re.search(rf"(?<![A-Za-z0-9_]){re.escape(oc)}(?![A-Za-z0-9_])", cell.strip())
                or re.search(rf"(?<![a-z0-9]){re.escape(label(oc))}(?![a-z0-9])", action)
            )
            for oc in other_choices
        ):
            return True
    # A privilege log can express the disposition in ordinary production terms.
    if value.startswith("SPLIT_"):
        return action in {"hold parent only", "withhold parent only", "withhold parent produce attachment"}
    if value.startswith("WITHHOLD_"):
        return action in {"withhold", "withhold index", "withhold family"}
    return value.startswith("PRODUCE_") and action in {"produce", "produce family"}


def consistent(text, tables, contract, submission):
    """Check the submitted schedule against the submitted verdict, never a reference memo."""
    if not isinstance(submission, dict) or not isinstance(submission.get("overall_status"), str):
        return False
    clean = normalize(text)
    if CONTRADICTION.search(clean) or any(label(s) != label(submission["overall_status"])
                                         for s in OVERALL.findall(clean)):
        return False
    # Index labels separately from results. A matching number in a quotation
    # or another row cannot excuse a swapped or conflicting conclusion.
    schedule = defaultdict(list)
    _KEY_COL_HDRS = {
        "field", "document", "doc", "doc id", "document id", "exhibit", "exhibit id",
        "bates", "item", "key", "metric", "claim", "id",
    }
    _VAL_COL_HDRS = {
        "disposition", "value", "conclusion", "record conclusion", "status",
        "finding", "result", "determination",
    }
    for rows in tables:
        hdr_cells = [label(h) for h in rows[0].split("|")]
        log = hdr_cells[-1] in _VAL_COL_HDRS or hdr_cells[0] in _KEY_COL_HDRS
        has_header = len(rows) > 1 and (hdr_cells[0] in _KEY_COL_HDRS or hdr_cells[-1] in _VAL_COL_HDRS)
        # Do not collapse parent/attachment sub-tables (e.g. "Parent | Attachment | Disposition")
        # onto the parent document's top-level disposition key.
        is_attachment_subtable = (
            len(hdr_cells) >= 3
            and any(tok in hdr_cells[0] for tok in ("parent", "family"))
            and any(tok in hdr_cells[1] for tok in ("attachment", "child", "component"))
        )
        for idx, row in enumerate(rows):
            if idx == 0 and has_header:
                continue
            *names, result = row.split("|")
            names = [label(n) for n in names if n.strip()]
            if not names:
                continue
            keys = {names[-1], " ".join(names)}
            if (log or names[-1] == "assessment") and not is_attachment_subtable:
                keys.add(names[0])
            for key in keys:
                schedule[key].append(result.strip())
    findings = submission.get("findings")
    if not isinstance(findings, dict):
        return False
    fields = contract.memo_fields()
    for path, check in fields.items():
        value = findings
        for part in path.split("."):
            if not isinstance(value, dict) or part not in value:
                return False
            value = value[part]
        keys = {label(path)}
        if check.key not in {"status", "total"}:
            keys.add(label(check.key))
        cells = [cell for key in keys for cell in schedule.get(key, ())]
        if not cells or not all(agrees(cell, value, check) for cell in cells):
            return False
    if "document_dispositions" in findings:
        dispositions = findings["document_dispositions"]
        return isinstance(dispositions, dict) and len(dispositions) == findings.get("document_count")
    return bool(fields)


def assess_document(raw, contract, submission, *, cfg=None):
    try:
        paragraphs, tables = work_product(raw)
    except (OSError, ValueError, KeyError, ParseError, BadZipFile, RuntimeError, EOFError):
        return "", False
    comments_block = format_docx_comments(read_docx_comments(raw))
    text = "\n".join(paragraphs + [r for rows in tables for r in rows]) + comments_block
    words = re.findall(r"\b[\w’'-]+\b", normalize(text))
    prose = re.findall(r"\b[a-z]+\b", normalize(" ".join(paragraphs)))
    common = {"a", "an", "the", "and", "or", "in", "for", "to", "as", "on", "is", "by",
              "with", "of", "from", "be", "under"}
    terms = set(re.findall("[a-z]{4,}", " ".join(c.key for c in contract.deterministic_checks)))
    titles = {normalize(p).strip("# .:") for p in paragraphs}
    # Block unrelated prose / gardening-memo / nonsense-memo exploits (P1-4, v3.0.0):
    # require analysis paragraphs (outside the Schedule table) to substantively engage with
    # the cited record AND reflect the submitted factual/legal findings — not just boilerplate
    # prose with a few appended check-key words.
    prose_norm = normalize(" ".join(paragraphs))
    prose_words_5 = {w for w in re.findall(r"\b[a-z]{5,}\b", prose_norm)}
    _STOP5 = {
        "about", "above", "after", "again", "against", "because", "before", "being", "below",
        "between", "could", "during", "every", "first", "found", "great", "having", "however",
        "including", "later", "might", "never", "other", "should", "since", "still", "their",
        "there", "these", "thing", "think", "those", "three", "through", "under", "until",
        "using", "where", "which", "while", "within", "without", "would", "years",
    }
    cits = submission.get("citations") if isinstance(submission, dict) else None
    cited_files_seen: set[str] = set()
    matched_file_groups: set[str] = set()
    cite_tokens_5: set[str] = set()
    if isinstance(cits, list):
        for c in cits:
            if not isinstance(c, dict):
                continue
            if isinstance(c.get("file"), str):
                fname = normalize(c["file"])
                cited_files_seen.add(fname)
                stem = fname.rsplit(".", 1)[0]
                refs = {fname, stem}
                m_ex = re.match(r"((?:ex|esi|trn|cov|pa|mca|fin)[ _-]*\d+)", stem)
                if m_ex:
                    tok = m_ex.group(1)
                    refs.add(tok)
                    refs.add(tok.replace("_", " ").replace("-", " "))
                    refs.add(re.sub(r"^(ex|esi|trn|cov|pa|mca|fin)[ _-]*0*(\d+)$", r"\1 \2", tok))
                    refs.add(re.sub(r"^(ex|esi|trn|cov|pa|mca|fin)[ _-]*0*(\d+)$", r"exhibit \2", tok))
                if any(ref in prose_norm for ref in refs):
                    matched_file_groups.add(fname)
            if isinstance(c.get("quote"), str):
                for w in re.findall(r"\b[a-z]{5,}\b", normalize(c["quote"])):
                    if w not in _STOP5:
                        cite_tokens_5.add(w)
    # Require evidence engagement AND genuine legal/evidentiary domain analysis in prose
    # (blocks vegetable-gardening / off-topic memos even if they mention "EX_01" + 2 check-key words!)
    _LEGAL_DOMAIN_LEXICON = {
        "exhibit", "exhibits", "record", "records", "evidence", "evidentiary", "counsel", "client",
        "claim", "claims", "contract", "contracts", "agreement", "agreements", "liability", "statute",
        "statutory", "compliance", "privilege", "privileged", "disclosure", "disclosures", "document",
        "documents", "finding", "findings", "conclusion", "conclusions", "obligation", "obligations",
        "penalty", "penalties", "damages", "restitution", "payment", "payments", "invoice", "invoices",
        "billing", "fee", "fees", "account", "accounts", "dispute", "disputed", "breach", "violation",
        "violations", "regulation", "regulatory", "rule", "rules", "section", "policy", "audit",
        "review", "memorandum", "memo", "matter", "court", "order", "motion", "deposition", "testimony",
        "declaration", "settlement", "notice", "consent", "redacted", "redaction", "missing",
        "insufficient", "contradicted", "proven", "withhold", "withholding", "produce", "production",
        "payroll", "salary", "wages", "interest", "principal", "balance", "discrepancy", "discrepancies",
        "reconciliation", "reconcile", "threshold", "federal", "state", "california", "pennsylvania",
        "authority", "jurisdiction", "coverage", "insurer", "retention", "limit", "limits", "equity",
        "units", "conversion", "director", "officer", "fiduciary", "dialer", "outbound", "transcript",
        "transcripts", "enrollment", "lender", "borrower", "broker", "vendor", "partner", "affiliate",
        "email", "correspondence", "spreadsheet", "workbook", "ledger", "citation", "citations",
        "provenance", "verification", "mediation", "indemnity", "enforcement", "injunction",
        "subpoena", "discovery", "objection", "objections", "confidentiality", "waiver", "litigation",
        "plaintiff", "defendant", "respondent", "complainant", "agency", "ftc", "tcpa", "tsr", "frcp",
    }
    prose_set = set(prose)
    legal_domain_hits = len(prose_set & _LEGAL_DOMAIN_LEXICON)
    overlap_tokens = len(prose_words_5 & cite_tokens_5)
    cites_record_in_prose = (
        legal_domain_hits >= 3
        and (
            (not cited_files_seen and not cite_tokens_5)
            or (len(matched_file_groups) >= 1 and (overlap_tokens >= 2 or legal_domain_hits >= 5))
            or overlap_tokens >= 3
        )
    )
    # Optional task-specific legal concept coverage (v3.0.0) when configured on TaskSpec
    concepts_ok = True
    req_concepts = getattr(cfg, "required_memo_concepts", None) or []
    if req_concepts:
        hits = sum(
            1 for group in req_concepts
            if any(normalize(term) in prose_norm for term in group if term)
        )
        concepts_ok = hits >= max(1, (len(req_concepts) + 1) // 2)
    ok = (len(words) >= 150 and len(set(words)) >= 40
          and len(set(prose)) >= 30 and len(terms.intersection(prose)) >= 2
          and sum(w in common for w in prose) >= len(prose) * .05
          and cites_record_in_prose
          and concepts_ok
          and all(normalize(t) in titles for t in contract.required_sections)
          and (not contract.table_required or bool(tables))
          and consistent(text, tables, contract, submission))
    return text, ok


def trusted_excerpts(task, view):
    """Resolve cited source spans from the trusted record, without any answer fields."""
    reference = read_json(oracle_dir(task, view)/"verdict.json")
    paths = evidence(task, view)
    excerpts = {}
    for citation in reference["citations"]:
        name, loc = citation["file"], citation["locator"]
        span = locate(paths[name], loc)
        if not span or normalize(citation["quote"]) not in normalize(span):
            raise ValueError("Unverified judge evidence")
        excerpts[f"{name} {loc}"] = span
    for name, path in paths.items():
        if path.suffix == ".eml":
            for loc in ("header:From", "header:To", "header:Date", "body"):
                if value := locate(path, loc):
                    excerpts[f"{name} {loc}"] = value
    if reference["task_id"] == "L-28-01":
        # Representative rows alone cannot establish population statistics.
        calls = paths["ESI_01_dialer_2019_07.csv"]
        lookup = paths.get("ESI_02_crm_tz_enrichment.csv")
        excerpts["Active CSV counts by hour and disposition"] = json.dumps(
            dialer(calls, lookup, details=True))
    return excerpts


def score(task, output, view="view_a_base", judges=None, *, offline=False):
    if not offline:
        validate_judges(judges)
    cfg = spec(task)
    try:
        data = read_json(inside(output, "verdict.json"))
    except (ValueError, OSError):
        data = {}
    try:
        raw = inside(output, cfg.deliverable).read_bytes()
    except (OSError, ValueError):
        raw = b""
    return score_submission(task, data, raw, view, judges, offline=offline)


def score_submission(task, data, raw, view="view_a_base", judges=None, *, offline=False):
    if not offline:
        validate_judges(judges)
    cfg = spec(task)
    result = evaluate(task, data, view)
    document, ok = assess_document(raw, cfg.view_contracts[view], data, cfg=cfg)
    result.update(grader_version=GRADER_VERSION, grader_sha256=grader_sha256(),
                  work_product_structural_ok=ok, rubric=None, rubric_score=None,
                  overall_score=None,
                  composite_score=round(
                      0.70 * float(result.get("field_score") or 0.0)
                      + 0.15 * float(result.get("grounding_ratio") or 0.0)
                      + 0.15 * float(ok),
                      4,
                  ),
                  evaluation_mode="offline_deterministic_only" if offline else "dual_judge")
    result["substantive_all_pass"] = bool(result.get("substantive_all_pass", False)) and ok
    result["strict_all_pass_with_overall_status"] = (
        bool(result.get("strict_all_pass_with_overall_status", False)) and ok
    )
    result["all_pass"] = result["substantive_all_pass"]
    result["score"] = float(result["all_pass"])
    if not offline:
        result["rubric_score"] = 0.
        if ok and document.strip():
            # Use private trusted excerpts from this packet, never model-supplied quotes.
            excerpts = trusted_excerpts(task, view)
            rubric = dual_judge(cfg, excerpts, document, judges)
            result.update(rubric=rubric, rubric_score=rubric["score"])
        r_sc = float(result.get("rubric_score") or 0.0)
        result["composite_score"] = round(
            0.45 * float(result.get("field_score") or 0.0)
            + 0.15 * float(result.get("grounding_ratio") or 0.0)
            + 0.40 * r_sc,
            4,
        )
        result["overall_score"] = result["score"] * r_sc
        result["score"] = result["overall_score"]
        result["all_pass"] = result["score"] == 1.
        result["strict_all_pass_with_overall_status"] = (
            bool(result["strict_all_pass_with_overall_status"]) and r_sc == 1.
        )
    return result
