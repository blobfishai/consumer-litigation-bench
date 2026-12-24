"""Score typed findings and audit evidence against a private pinpoint index."""
from datetime import datetime
from decimal import Decimal
import math
import re
import unicodedata

from pydantic import ValidationError

from lab_core.paths import read_json
from lab_core.schema import Verdict, spec
from lab_core.tools import base_locator, locate
from lab_core.tools.filesystem import evidence

STATES = {"pennsylvania": "pa", "georgia": "ga", "south carolina": "sc",
          "california": "ca", "texas": "tx", "florida": "fl"}


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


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
            m_cfr = re.fullmatch(
                r"(?:(?:tsr\s+)?(?:16\s*c\.?f\.?r\.?\s*)?(?:(?:section|sec\.?|§)\s*)?)?(310\.\d+(?:\([a-z0-9]+\))*)\.?",
                value.strip(),
            )
            if m_cfr:
                return re.sub(r"[\s§]", "", m_cfr.group(1))
        value = re.sub(r"\b(?:section|sec)\b", "", value)
        value = re.sub(r"[\s.§]", "", value)
        if key in {"statute", "federal_credit_card_statute"}:
            value = value.removeprefix("15usca").removeprefix("15usc")
            if key == "federal_credit_card_statute" and value == "1602(1)":
                return "1602(l)"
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
        return type(actual) is int and actual == expected
    if kind == "number":
        return (type(actual) in (int, float) and
                abs(Decimal(str(actual))-Decimal(str(expected))) <= Decimal(str(check.tolerance)))
    if kind == "id_set":
        item_type = int if check.item_kind == "integer" else str
        if type(actual) is not list or any(type(a) is not item_type for a in actual):
            return False

        def identifiers(values):
            return {canonical(v, key) if item_type is str else v for v in values}

        chosen, required = identifiers(actual), identifiers(expected)
        if len(chosen) != len(actual):
            return False
        if check.options and not chosen < identifiers(o.id for o in check.options):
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
    r"|(?:\d+\s+(?:u\.?s\.?c\.?|p\.?s\.?|c\.?f\.?r\.?)\s+)?"
    r"§\s*\d+(?:[.-]\d+)*[a-z]?(?:\([\w]+\))*"
)


def is_complete_token(quote, full):
    if not STRUCTURED_QUOTE.fullmatch(quote):
        return False
    # Substrings of longer addresses, timestamps and statutory subsections do not qualify.
    return bool(re.search(r"(?<![\w@.+%-])" + re.escape(quote) + r"(?![\w@(+%-]|\.\w)", full))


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


def audit(citation, paths, targets):
    if citation.file not in paths:
        return "fabricated_file"
    loc = citation.locator
    try:
        raw_span = locate(paths[citation.file], loc)
        full = normalize(raw_span)
    except (KeyError, ValueError, OSError, TypeError):
        return "invalid_locator"
    if not full:
        return "invalid_locator"
    quote = normalize(citation.quote)
    if loc.startswith("header:") and quote and quote not in full:
        hdr_prefix = normalize(loc[len("header:"):]) + ":"
        if quote.startswith(hdr_prefix):
            candidate = quote[len(hdr_prefix):].strip()
            if candidate and candidate in full:
                quote = candidate
    if not quote:
        return "fabricated_quote"
    if quote not in full:
        # Allow quoting across court-reporter / pleading margin line numbers (1..28) cleanly
        margin_free = normalize(_strip_pleading_margin_numbers(raw_span))
        if margin_free == full or quote not in margin_free:
            return "fabricated_quote"
        full = margin_free
    structured = is_complete_token(quote, full)
    if loc.startswith("sheet:"):
        if "!" not in loc:
            return "uninformative"
        structured = ":" not in loc.split("!", 1)[1]
        if structured and quote != full:
            # Formula cells render as "<formula> <cached_value>". Allow exact formula
            # or exact cached value as well as the combined "<formula> <value>" string,
            # while still rejecting partial substrings of text cells or formulas.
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
                    return "incomplete_cell"
            else:
                return "incomplete_cell"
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
    if not structured and len(quote.split()) < 5:
        # Allow exact full-span matches on short structured identifier spans (e.g., 'Party-454DC87F')
        # or exact contiguous >=24-char non-prose lines (e.g., PST base64 shard lines), while strictly
        # rejecting short words ('by', '100', 'abc') and partial <5-word excerpts of prose.
        raw_lines = {normalize(ln) for ln in raw_span.splitlines() if ln.strip()}
        if quote == full and len(quote) >= 8 and re.search(r"[0-9_\-$@/.]", quote):
            structured = True
        elif len(quote) >= 24 and " " not in quote and quote in raw_lines:
            structured = True
        else:
            return "uninformative"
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
        return dict(score=0., deterministic_score=0., grounding_score=0., all_pass=False,
                    checks={}, citation_audit=[], error="invalid verdict")
    sets = {}
    flags = {"identity": actual.task_id == cfg.task_id,
             "overall_status": actual.overall_status == expected.overall_status,
             "keys": actual.findings.keys() == expected.findings.keys()}
    # Weight overall_status as one average substantive check so normalized-weight tasks
    # (where deterministic_checks sum to 1.0) are not distorted to 50% weight on overall_status.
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
    invalid = fabricated = 0
    for i, c in enumerate(actual.citations):
        status = audit(c, paths, gold.get(c.claim_key))
        audit_rows.append(dict(index=i, claim_key=c.claim_key, file=c.file,
                               locator=c.locator, status=status))
        if status == "matched":
            matched.add(c.claim_key)
            verified_claims.add(c.claim_key)
            verified_spans.add((c.file, c.locator, normalize(c.quote)))
        elif status == "other_span":
            verified_claims.add(c.claim_key)
            verified_spans.add((c.file, c.locator, normalize(c.quote)))
        elif status != "extra":
            invalid += 1
            fabricated += int(status.startswith("fabricated_"))
    ratio = invalid / max(1, len(audit_rows))
    valid_cits = sum(x["status"] in ("matched", "other_span") for x in audit_rows)
    gold_files = {t["file"] for k in required for t in (gold.get(k) or []) if t.get("file")}
    gold_required = {k for k in required if gold.get(k)}
    min_gold_matched = math.ceil(len(gold_required) * 0.5) if gold_required else 0
    cited_gold_files = {
        x["file"]
        for x in audit_rows
        if x["status"] in ("matched", "other_span") and x["file"] in gold_files
    }
    min_gold_files = math.ceil(len(gold_files) * 0.5) if gold_files else 0
    # Accept either >=50% exact gold-span matches OR >=50% distinct gold exhibit files
    # backed by >=max(2, len(required)) distinct verified verbatim spans (prevents brittle
    # single-paragraph false failures on multi-exhibit tasks while rejecting unrelated-file
    # and quote-spam gaming).
    gold_matched_ok = (
        len(matched & gold_required) >= min_gold_matched
        or (
            bool(gold_files)
            and len(cited_gold_files) >= min_gold_files
            and len(verified_spans) >= max(2, len(required))
        )
    )
    quote_spam = len(required) >= 3 and len(gold_files) >= 2 and len(verified_spans) < 2
    grounded = (not fabricated and not quote_spam and gold_matched_ok and ratio <= .25
                and required <= verified_claims and valid_cits >= rule.min_grounded_citations)
    substantive_ok = flags["identity"] and flags["keys"] and all(
        v for k, v in flags.items() if k != "overall_status"
    )
    substantive_all_pass = substantive_ok and grounded
    passed = all(flags.values()) and grounded
    return dict(score=float(passed), deterministic_score=deterministic,
                leaf_deterministic_score=leaf_deterministic,
                grounding_score=float(grounded), all_pass=passed,
                substantive_all_pass=substantive_all_pass,
                gold_matched_ok=gold_matched_ok,
                checks=flags, sets=sets,
                missing_claims=sorted(required - verified_claims),
                unmatched_gold_claims=sorted(required - matched),
                citation_audit=audit_rows, invalid_citation_ratio=ratio)
