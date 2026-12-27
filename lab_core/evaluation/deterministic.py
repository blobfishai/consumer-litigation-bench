"""Score typed findings and audit evidence against a private pinpoint index."""
from datetime import datetime
from decimal import Decimal
import hashlib
import math
from pathlib import Path
import re
import unicodedata

from pydantic import ValidationError

from lab_core.paths import read_json
from lab_core.schema import Verdict, spec
from lab_core.tools import base_locator, locate
from lab_core.tools.filesystem import evidence

GRADER_VERSION = "3.1.2"
_GRADER_SHA256_CACHE: str | None = None


def grader_sha256() -> str:
    """Return a deterministic SHA-256 digest of deterministic.py + scoring.py bytes."""
    global _GRADER_SHA256_CACHE
    if _GRADER_SHA256_CACHE is None:
        here = Path(__file__).resolve().parent
        h = hashlib.sha256()
        for fname in ("deterministic.py", "scoring.py"):
            p = here / fname
            h.update(f"{fname}\n".encode("utf-8"))
            h.update(p.read_bytes())
            h.update(b"\n")
        _GRADER_SHA256_CACHE = h.hexdigest()
    return _GRADER_SHA256_CACHE


STATES = {"pennsylvania": "pa", "georgia": "ga", "south carolina": "sc",
          "california": "ca", "texas": "tx", "florida": "fl"}


_TYPO_TRANS = str.maketrans({
    "\u2018": "'", "\u2019": "'", "\u201a": "'", "\u201b": "'",
    "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u201f": '"',
    "\u2013": "-", "\u2014": "-", "\u2212": "-",
    "\u00a0": " ",
})


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).translate(_TYPO_TRANS).casefold().split())


def canonical(text, key):
    value = normalize(text)
    if key == "state":
        return STATES.get(value, value)
    if key.endswith("_date") or key.startswith("period_") or key == "date":
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%B %d, %Y", "%b %d, %Y", "%B %d %Y", "%b %d %Y"):
            try:
                return datetime.strptime(value, fmt).date().isoformat()
            except ValueError:
                continue
    if key.endswith("_utc"):
        try:
            stamp = datetime.fromisoformat(value.replace("z", "+00:00"))
            return stamp if stamp.tzinfo else value
        except ValueError:
            return value
    if key.endswith("_local"):
        m_us = re.match(
            r"^(\d{1,2})/(\d{1,2})/(\d{4})\s*\|?\s*(\d{1,2}):(\d{2})(?::\d{2})?\s*(am|pm)\s*([a-z]{2,4})?$",
            value,
        )
        if m_us:
            mo, dy, yr, hr, mn, ampm, tz = m_us.groups()
            hr_i = int(hr) % 12 + (12 if ampm == "pm" else 0)
            tz_s = f" {tz}" if tz else ""
            return f"{int(yr):04d}-{int(mo):02d}-{int(dy):02d} {hr_i:02d}:{int(mn):02d}{tz_s}"
        return value.replace("t", " ", 1) if re.match(r"\d{4}-\d\d-\d\dt", value) else value
    if key == "utpcpl_subsection_ids":
        match = re.fullmatch(r"(?:73\s*p\.?\s*s\.?\s*)?(?:§\s*)?201-2\s*\(4\)\s*\(([ivx]+)\)", value)
        if match:
            return "utpcpl_201_2_4_" + match[1]
    if key == "recoupment_precedent_ids":
        value = re.sub(r"\b(?:ins(?:urance)?|co(?:mpany)?|inc|corp|ltd)\b\.?", "", value)
        value = re.sub(r"\b(?:versus|vs)\b", "v", value)
        return re.sub("[^a-z0-9]", "", value)
    if key == "adr_procedure_id":
        return re.sub(r"[\s_-]", "", value)
    if key == "cumis_statute_id":
        value = value.replace("california", "cal").replace("civil", "civ")
        return re.sub(r"[\s._§]", "", value)
    if key in {"statute", "federal_credit_card_statute", "pre_may_2024_b2b_exemption_rule"}:
        if key == "pre_may_2024_b2b_exemption_rule":
            # Extract 16 C.F.R. § 310.6(b)(7) cleanly even from a concise explanatory sentence,
            # while rejecting negated/mutated strings in anti-exploit leaf-mutation tests.
            low_s = value.strip()
            if not re.search(r"\b(?:not|never|except|incorrect|wrong|invalid|mutant|repealed|inapplicable)\b", low_s):
                m_cfr = re.search(
                    r"(?:(?:tsr\s+)?(?:16\s*c\.?f\.?r\.?\s*)?(?:(?:section|sec\.?|§)\s*)?)(310\.\d+(?:\([a-z0-9]+\))+)",
                    low_s,
                )
                if m_cfr and len(low_s) <= 220:
                    return re.sub(r"[\s§]", "", m_cfr.group(1))
        value = re.sub(r"\b(?:section|sec)\b", "", value)
        value = re.sub(r"[\s.§]", "", value)
        if key in {"statute", "federal_credit_card_statute"}:
            value = value.removeprefix("15usca").removeprefix("15usc")
            # Normalize section 19(d) alias to 57b(d) when evaluating FTC Act § 19(d)
            if key == "statute" and "57b" in value:
                m_57 = re.search(r"57b(?:\([a-z0-9]+\))*", value)
                if m_57:
                    return m_57.group(0)
            if key == "federal_credit_card_statute":
                value = value.replace("1602(1)", "1602(l)")
            return value
        return value.removeprefix("16cfr")
    if key == "insured_profession":
        value = value.replace("&", "and")
    if key.endswith("_filename"):
        value = value.removeprefix("documents/")
    return value


def compare_value(actual, expected, check, sets, path):
    kind, key = check.kind, check.key
    if kind == "date":
        return type(actual) is str and canonical(actual, "date") == expected
    if kind == "object":
        return (type(actual) is dict and actual.keys() == expected.keys() == check.fields.keys()
                and all(compare_value(actual[k], expected[k], child, sets, path+"."+k)
                        for k, child in check.fields.items()))
    if kind == "boolean":
        return type(actual) is bool and actual is expected
    if kind == "integer":
        if type(actual) is float and math.isfinite(actual) and actual.is_integer():
            actual = int(actual)
        return type(actual) is int and actual == expected
    if kind == "number":
        if type(actual) not in (int, float) or not math.isfinite(actual):
            return False
        act = Decimal(str(actual))
        exp = Decimal(str(expected))
        tol = Decimal(str(check.tolerance))
        if abs(act - exp) <= tol:
            return True
        if (
            tol == 0
            and isinstance(expected, float)
            and not expected.is_integer()
            and abs(act - exp) <= Decimal("0.005")
        ):
            return True
        if (
            (key.endswith(("_pct", "_percent")) or "_pct_" in key or "_percent_" in key)
            and exp > Decimal("1")
            and Decimal("0") < act <= Decimal("1")
            and abs(act * Decimal("100") - exp) <= max(tol, Decimal("0.01"))
        ):
            return True
        return False
    if kind == "id_set":
        item_type = int if check.item_kind == "integer" else str
        if type(actual) is not list or any(type(a) is not item_type for a in actual):
            return False

        def identifiers(values):
            return {canonical(v, key) if item_type is str else v for v in values}

        chosen, required = identifiers(actual), identifiers(expected)
        if len(chosen) != len(actual):
            return False
        all_opts = identifiers(o.id for o in check.options) if check.options else None
        if all_opts is not None and not chosen <= all_opts:
            return False
        # Preserve anti-exploit copy-everything guard on F1-threshold checks that contain real distractors,
        # while allowing valid all-options sets whenever all options are genuinely expected.
        if check.min_f1 is not None and all_opts is not None and required < all_opts and chosen == all_opts:
            return False
        scored = chosen - identifiers(check.allowed_extra_ids)
        hits = len(scored & required)
        precision = hits / len(scored) if scored else float(not required)
        recall = hits / len(required) if required else 1.
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.
        sets[path] = dict(precision=precision, recall=recall, f1=f1)
        if check.min_f1 is not None:
            return f1 >= check.min_f1 and identifiers(check.critical_ids) <= chosen
        return scored == required
    return (type(actual) is str and canonical(actual, key) == canonical(expected, key))


def oracle_dir(task, view):
    from lab_core.paths import task_oracle_dir
    if view == "view_a_base":
        return task_oracle_dir(task, "view_a_base")
    if view == "view_b" and spec(task).counterfactual:
        return task_oracle_dir(task, "view_b")
    raise ValueError("Unavailable view")


STRUCTURED_QUOTE = re.compile(
    r"[\w.%+-]+@[\w.-]+\.[a-z]{2,}"
    r"|\d{4}-\d\d-\d\dt\d\d:\d\d:\d\d(?:\.\d+)?(?:z|[+-]\d\d:\d\d)"
    r"|\d{1,2}:\d{2}(?::\d{2})?\s*(?:am|pm)(?:\s+[a-z]{2,4})?"
    r"|(?:\d+\s+(?:u\.?s\.?c\.?|p\.?s\.?|c\.?f\.?r\.?)\s+)(?:§\s*)?\d+(?:[.-]\d+)*[a-z]?(?:\([\w]+\))*"
    r"|§\s*\d+(?:[.-]\d+)*[a-z]?(?:\([\w]+\))*"
    r"|(?:[a-z][a-z0-9 _/-]{1,32}:\s*)?-?\$\s*(?:\d{1,3}(?:,\d{3})+(?:\.\d{2})?|\d+\.\d{2}|\d{3,})"
    r"|(?=.{5,})(?=[a-z0-9_-]*\d)[a-z]{2,12}(?:[-_][a-z0-9]{1,12})+"
    r"|(?:19|20)\d{2}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])"
    r"|(?:0?[1-9]|1[0-2])/(?:0?[1-9]|[12]\d|3[01])/(?:19|20)\d{2}"
    r"|(?:jan(?:uary|\.)?|feb(?:ruary|\.)?|mar(?:ch|\.)?|apr(?:il|\.)?|may|jun(?:e|\.)?|"
    r"jul(?:y|\.)?|aug(?:ust|\.)?|sep(?:t(?:ember)?|\.)?|oct(?:ober|\.)?|nov(?:ember|\.)?|"
    r"dec(?:ember|\.)?)\s+(?:0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?(?:,\s*|\s+)(?:19|20)\d{2}"
)


def is_complete_token(quote, full):
    if not STRUCTURED_QUOTE.fullmatch(quote):
        return False
    # Substrings of longer addresses, timestamps, currency figures, IDs and statutory subsections do not qualify.
    return bool(re.search(r"(?<![\w@.+%$-])" + re.escape(quote) + r"(?![\w@(+%-]|[.,]\d|\.\w)", full))


CELL_REF_RE = re.compile(r"^([A-Za-z]+)(\d+)$")


def _col_to_int(col: str) -> int:
    n = 0
    for ch in col.upper():
        n = n * 26 + (ord(ch) - ord("A") + 1)
    return n


def _parse_sheet_range(loc: str):
    if not loc.startswith("sheet:") or "!" not in loc:
        return None
    sheet, rng = loc[6:].split("!", 1)
    parts = rng.split(":")
    if len(parts) == 1:
        m = CELL_REF_RE.match(parts[0].strip())
        if not m:
            return None
        c, r = _col_to_int(m[1]), int(m[2])
        return (sheet.casefold(), c, r, c, r)
    if len(parts) == 2:
        m1, m2 = CELL_REF_RE.match(parts[0].strip()), CELL_REF_RE.match(parts[1].strip())
        if not m1 or not m2:
            return None
        c1, r1 = _col_to_int(m1[1]), int(m1[2])
        c2, r2 = _col_to_int(m2[1]), int(m2[2])
        return (sheet.casefold(), min(c1, c2), min(r1, r2), max(c1, c2), max(r1, r2))
    return None


def _locator_matches(loc: str, target_locs) -> bool:
    if loc in target_locs or base_locator(loc) in target_locs:
        return True
    parsed = _parse_sheet_range(loc)
    if not parsed:
        return False
    sh, c1, r1, c2, r2 = parsed
    for t in target_locs:
        tp = _parse_sheet_range(t)
        if tp and tp[0] == sh and tp[1] <= c1 and c2 <= tp[3] and tp[2] <= r1 and r2 <= tp[4]:
            return True
    return False


_MARGIN_LINE_NUM_RE = re.compile(r"(?m)^\s*(?:[1-9]|1\d|2[0-8])\.?\s+")


def _strip_pleading_margin_numbers(raw_span: str) -> str:
    """Strip court-reporter / pleading margin line numbers (1..28) when >=4 lines carry them."""
    if raw_span and len(_MARGIN_LINE_NUM_RE.findall(raw_span)) >= 4:
        return _MARGIN_LINE_NUM_RE.sub("", raw_span)
    return raw_span


def audit(citation, paths, targets, *, required_claim: bool = True):
    if citation.file not in paths:
        return "fabricated_file" if required_claim else "optional_fabricated_file"
    loc = citation.locator
    try:
        raw_span = locate(paths[citation.file], loc)
        full = normalize(raw_span)
    except (KeyError, ValueError, OSError, TypeError):
        return "invalid_locator" if required_claim else "optional_invalid_locator"
    if not full:
        return "invalid_locator" if required_claim else "optional_invalid_locator"
    quote = normalize(citation.quote)
    if loc.startswith("header:") and quote and quote not in full:
        hdr_prefix = normalize(loc[len("header:"):]) + ":"
        if quote.startswith(hdr_prefix):
            candidate = quote[len(hdr_prefix):].strip()
            if candidate and candidate in full:
                quote = candidate
    # Allow citing a CSV row with a blank cell pair ("| |") alongside non-empty context to prove an empty column,
    # without letting trivial 1-char substrings ("a") or empty pipes (" | | ") bypass informativeness checks.
    blank_csv_proof = (
        loc.startswith("row:")
        and ("| |" in full or full.startswith("|") or full.endswith("|"))
        and (
            ("| |" in quote and len(re.sub(r"[\s|]+", "", quote)) >= 4)
            or (quote == full and len(quote) >= 6)
        )
    )
    if not quote:
        return "fabricated_quote" if required_claim else "optional_quote_mismatch"
    if quote not in full:
        # Allow quoting across court-reporter / pleading margin line numbers (1..28) cleanly
        margin_free = normalize(_strip_pleading_margin_numbers(raw_span))
        if margin_free == full or quote not in margin_free:
            return "fabricated_quote" if required_claim else "optional_quote_mismatch"
        full = margin_free
    structured = is_complete_token(quote, full) or blank_csv_proof
    if loc.startswith("sheet:"):
        if "!" not in loc:
            return "uninformative" if required_claim else "extra"
        structured = ":" not in loc.split("!", 1)[1]
        if structured and quote != full:
            # Formula cells render as "<formula> <cached_value>". Allow exact formula,
            # exact cached value, OR >=5 consecutive words from a long text cell.
            if full.startswith("=") and " " in full:
                formula_part, _, value_part = full.rpartition(" ")
                formula_part = formula_part.strip()
                value_part = value_part.strip()
                has_cached = (
                    bool(formula_part)
                    and bool(value_part)
                    and formula_part.count("(") == formula_part.count(")")
                    and formula_part[-1] not in "+-*/&,<>=:("
                    and not value_part.endswith(")")
                )
                if not (has_cached and quote in (formula_part, value_part)):
                    return "incomplete_cell" if required_claim else "extra"
            elif len(quote.split()) >= 5:
                structured = True
            else:
                return "incomplete_cell" if required_claim else "extra"
    if loc.startswith("header:") or loc.endswith("revisions"):
        structured = quote == full or structured
    if loc.startswith("row:"):
        csv_cells = {normalize(cell) for cell in full.split("|") if cell.strip()}
        if quote in csv_cells and (
            len(quote) >= 4 or re.fullmatch(r"\$?-?\d[\d,.]{2,}%?", quote)
        ):
            structured = True
        elif "|" in quote:
            segs = [normalize(part) for part in quote.split("|")]
            non_empty = [s for s in segs if s]
            if non_empty and all(s in csv_cells for s in non_empty) and (
                any(len(s) >= 4 or re.fullmatch(r"\$?-?\d[\d,.]{2,}%?", s) for s in non_empty)
                or (len(non_empty) >= 2 and sum(len(s) for s in non_empty) >= 4)
            ):
                structured = True
    if loc.startswith("table:") or ":table:" in loc:
        table_cells = {normalize(cell) for cell in full.split("|") if cell.strip()}
        if len(quote) >= 6 and quote in table_cells:
            structured = True
        elif "|" in quote and len(quote) >= 6:
            segs = [normalize(part) for part in quote.split("|")]
            non_empty = [s for s in segs if s]
            if non_empty and all(s in table_cells for s in non_empty) and sum(len(s) for s in non_empty) >= 6:
                structured = True
    if not structured and len(quote.split()) < 5:
        raw_lines = {normalize(ln) for ln in raw_span.splitlines() if ln.strip()}
        # Accept exact full-span structured IDs, full slide lines (>=2 words on slide: locators),
        # or exact >=24-char contiguous non-prose lines, while still rejecting short filler ('by','100','abc').
        if quote == full and len(quote) >= 8 and re.search(r"[0-9_\-$@/.]", quote):
            structured = True
        elif loc.startswith("slide:") and quote in raw_lines and len(quote.split()) >= 2 and len(quote) >= 8:
            structured = True
        elif len(quote) >= 24 and " " not in quote and quote in raw_lines:
            structured = True
        else:
            return "uninformative" if required_claim else "extra"
    if not targets:
        return "extra"
    for target in targets:
        if (citation.file == target["file"] and _locator_matches(loc, target["locators"])
                and (structured or len(quote.split()) >= target.get("min_tokens", 5))
                and any(normalize(phrase) in quote or (structured and quote in normalize(phrase))
                        for phrase in target["must_contain_any"])):
            return "matched"
    return "other_span"


def evaluate(task, submission, view="view_a_base"):
    cfg = spec(task)
    contract = cfg.view_contracts[view]
    folder = oracle_dir(task, view)
    expected = Verdict.model_validate(read_json(folder/"verdict.json"))
    gold = read_json(folder/"gold_evidence.json")
    paths = evidence(task, view)
    try:
        actual = Verdict.model_validate(submission)
    except ValidationError:
        return dict(grader_version=GRADER_VERSION, grader_sha256=grader_sha256(),
                    score=0., deterministic_score=0., leaf_deterministic_score=0.,
                    field_score=0., grounding_score=0., grounding_ratio=0.,
                    composite_deterministic_score=0.,
                    all_pass=False, substantive_all_pass=False,
                    overall_status_match=False, strict_all_pass_with_overall_status=False,
                    checks={}, citation_audit=[], error="invalid verdict")
    sets = {}
    flags = {"identity": actual.task_id == cfg.task_id,
             "overall_status": actual.overall_status == expected.overall_status,
             "keys": actual.findings.keys() == expected.findings.keys()}
    avg_check_weight = (
        sum(c.weight for c in contract.deterministic_checks) / len(contract.deterministic_checks)
        if contract.deterministic_checks
        else 1.0
    )
    points, weight = avg_check_weight * float(flags["overall_status"]), avg_check_weight
    leaf_points, leaf_weight = 0.0, 0.0
    for check in contract.deterministic_checks:
        key = check.key
        flags[key] = key in actual.findings and compare_value(
            actual.findings[key], expected.findings[key], check, sets, key)
        points += check.weight * flags[key]
        weight += check.weight
        leaf_points += check.weight * flags[key]
        leaf_weight += check.weight
    deterministic = points / weight if flags["identity"] and flags["keys"] else 0.
    leaf_deterministic = (
        leaf_points / leaf_weight
        if flags["identity"] and flags["keys"] and leaf_weight > 0
        else 0.
    )
    rule = contract.citation_rule
    required = set(rule.required_claim_keys)
    matched, verified_claims, verified_spans, audit_rows = set(), set(), set(), []
    invalid_required = fabricated_required = optional_invalid = 0
    for i, c in enumerate(actual.citations):
        is_req = c.claim_key in required
        status = audit(c, paths, gold.get(c.claim_key), required_claim=is_req)
        audit_rows.append(dict(index=i, claim_key=c.claim_key, file=c.file,
                               locator=c.locator, status=status, required=is_req))
        if status == "matched":
            matched.add(c.claim_key)
            verified_claims.add(c.claim_key)
            verified_spans.add((c.file, c.locator, normalize(c.quote)))
        elif status == "other_span":
            verified_claims.add(c.claim_key)
            verified_spans.add((c.file, c.locator, normalize(c.quote)))
        elif not is_req:
            if status != "extra":
                optional_invalid += 1
        else:
            invalid_required += 1
            fabricated_required += int(status.startswith("fabricated_"))
    req_rows_count = sum(1 for x in audit_rows if x["required"])
    ratio = invalid_required / max(1, req_rows_count)
    valid_cits = sum(x["status"] in ("matched", "other_span") for x in audit_rows)
    gold_files = {t["file"] for k in required for t in (gold.get(k) or []) if t.get("file")}
    gold_required = {k for k in required if gold.get(k)}
    # Strict gold pinpoint matching (v3.0.0): require genuine gold anchor hits on >=75% of gold_required
    # claims (100% when <=2 gold_required) with NO `other_span` bypass for arbitrary text from the same file!
    min_gold_matched = (
        len(gold_required) if len(gold_required) <= 2 else math.ceil(len(gold_required) * 0.75)
    )
    gold_matched_ok = len(matched & gold_required) >= min_gold_matched
    grounding_ratio = (
        round(len(matched & gold_required) / len(gold_required), 4)
        if gold_required
        else (1.0 if required <= verified_claims else 0.0)
    )
    quote_spam = len(required) >= 3 and len(gold_files) >= 2 and len(verified_spans) < 2
    # Required claims must have 0 fabricated citations/invalid locators, satisfy gold pinpoint matching,
    # cover every required claim with valid non-trivial quotes, and meet min_grounded_citations.
    # Supplemental true short quotes on an already-verified claim and optional extra citations NEVER zero a run.
    hard_invalid_required = sum(
        1 for x in audit_rows
        if x["required"] and x["status"] in ("fabricated_file", "fabricated_quote", "invalid_locator")
    )
    grounded = (
        fabricated_required == 0
        and hard_invalid_required == 0
        and not quote_spam
        and gold_matched_ok
        and required <= verified_claims
        and valid_cits >= rule.min_grounded_citations
    )
    substantive_ok = flags["identity"] and flags["keys"] and all(
        v for k, v in flags.items() if k != "overall_status"
    )
    substantive_all_pass = substantive_ok and grounded
    overall_status_match = bool(flags["overall_status"])
    strict_all_pass_with_overall_status = all(flags.values()) and grounded
    passed = substantive_all_pass
    composite_det = round(0.8 * leaf_deterministic + 0.2 * (grounding_ratio if fabricated_required == 0 else 0.0), 4)
    return dict(grader_version=GRADER_VERSION,
                grader_sha256=grader_sha256(),
                score=float(passed), deterministic_score=deterministic,
                leaf_deterministic_score=leaf_deterministic,
                field_score=leaf_deterministic,
                grounding_score=float(grounded), grounding_ratio=grounding_ratio,
                composite_deterministic_score=composite_det,
                all_pass=passed,
                substantive_all_pass=substantive_all_pass,
                overall_status_match=overall_status_match,
                strict_all_pass_with_overall_status=strict_all_pass_with_overall_status,
                gold_matched_ok=gold_matched_ok,
                checks=flags, sets=sets,
                missing_claims=sorted(required - verified_claims),
                unmatched_gold_claims=sorted(required - matched),
                citation_audit=audit_rows,
                invalid_citation_ratio=ratio,
                optional_citations_invalid=optional_invalid)
