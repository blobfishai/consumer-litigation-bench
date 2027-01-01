"""L-41-01 — the handoff, discovery motion and filing declaration."""
import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_docx_work_product,
    check_pinpoint_citations, run_harbor_verifier,
)


def result(name, clause, issue, category="value_mismatch", weight=1):
    return CheckResult(name, clause, not issue, weight=weight, got_summary=issue or "ok",
                       failure_category=category if issue else "")


def motion_section(value, expected):
    if not isinstance(value, str) or expected not in value:
        return False
    compact = re.sub(r"\s+|,(?![0-9])", "", value.casefold())
    prefix = (r"(?:(?:ca(?:l(?:ifornia)?)?\.?)?(?:c\.?c\.?p\.?|"
              r"(?:code(?:of)?)?civ(?:il)?\.?proc(?:edure)?\.?(?:code)?))?(?:§|sec(?:tion)?\.?)?")
    suffix = r"(?:(?:subd(?:ivision)?\.?)?\(a\)(?:\(3\))?)?\.?"
    return bool(re.fullmatch(prefix + re.escape(expected) + suffix, compact))


def disclosures(value, expected):
    if not isinstance(value, dict) or len(value) != len(expected):
        return "missing or extra mandatory subject"
    topic, discussed = next(iter(value.items()))
    subject = re.sub(r"[\s.,_()/-]", "", topic.casefold())
    subject = re.sub(r"(?:certified)?(?:shorthand|court)reporter", "csr", subject)
    action = r"(?:the)?(?:retentionof|retaining|retain|hiring|engaging)?(?:a|the)?"
    hearing = r"(?:toreport|for(?:reporting)?|at)(?:the|this)?(?:motion)?hearing(?:on(?:the|this)?motion)?"
    if not re.fullmatch(action + rf"csr(?:csr)?(?:retention|engagement)?(?:{hearing})?(?:csr)?", subject):
        return "incorrect independent declaration subject"
    if discussed is not next(iter(expected.values())):
        return "discussion status must be a boolean consistent with the call"
    return ""


def schedule(path, rows):
    submitted, issues = {}, []
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, strict=True)
            header = [v.strip() for v in next(reader, [])]
            if sorted(header) != ["demand_id", "item_key", "source_doc_id"]:
                issues.append("incorrect schedule columns")
            for i, cells in enumerate(() if issues else reader, 2):
                if not any(c.strip() for c in cells):
                    continue
                if len(cells) != len(header):
                    issues.append(f"incorrect width at line {i}")
                    continue
                row = dict(zip(header, map(str.strip, cells)))
                key = row["item_key"]
                if key in submitted or key not in rows:
                    issues.append(f"duplicate or unexpected item at line {i}")
                else:
                    submitted[key] = row
        if not issues:
            audit = check_csv_rows("V1_schedule", "I1", path, "item_key", rows, abs_tol=0)
            if not audit.passed:
                issues.append(audit.got_summary if audit.failure_category == "csv_mismatch"
                              else audit.failure_category)
    except (OSError, ValueError, ArithmeticError, csv.Error) as exc:
        issues.append(f"{type(exc).__name__}: {path.name}")
    yield result("V1_schedule", "I1", ", ".join(issues[:4]), "csv_mismatch")
    # Preserve exact IDs even for numeric keys and similarly named files.
    for i, (key, expected) in enumerate(rows.items(), 1):
        name = f"V1_item_{i}"
        bad = [k for k in expected if submitted.get(key, {}).get(k) != expected[k]]
        why = "missing item" if key not in submitted else "incorrect " + ", ".join(bad)
        yield result(name, "I1", f"{key}: {why}" if bad else "", "csv_mismatch", len(expected))


def citations(ctx, items, rows):
    tokens = json.loads((ctx.oracle_dir / "gold_evidence.json").read_text(encoding="utf-8"))
    fields = ("claim_key", "file", "locator", "quote")
    headers = "Date From To Subject Message-ID MIME-Version Content-Type Content-Transfer-Encoding"
    locations = {"body": "body", **{f"header:{h.lower()}": f"header:{h}" for h in headers.split()}}
    cleaned, keys, issues = [], set(), []
    if not isinstance(items, list) or not items:
        issues.append("citations must be a nonempty array")
        items = []
    for i, obj in enumerate(items, 1):
        if not isinstance(obj, dict) or not all(isinstance(obj.get(k), str) and obj[k].strip() for k in fields):
            issues.append(f"citation {i} needs four nonempty strings")
            continue
        key = obj["claim_key"].strip()
        if key.casefold() in keys:
            issues.append(f"duplicate claim at citation {i}")
        keys.add(key.casefold())
        loc = ":".join(part.strip(" \t\r\n*`") for part in obj["locator"].split(":"))
        loc = locations.get(loc.casefold(), "")
        if not loc:
            issues.append(f"invalid email locator at citation {i}")
        if len(re.findall(r"[A-Za-z0-9_]+", obj["quote"])) < 5:
            issues.append(f"short passage at citation {i}")
        if key in rows:
            if obj["file"].strip() != rows[key]["source_doc_id"]:
                issues.append(f"wrong source for {key}")
            q = " ".join(obj["quote"].casefold().split())
            if not any(all(t.casefold() in q for t in group) for group in tokens[key]):
                issues.append(f"unrelated passage for {key}")
        cleaned.append(dict(obj, claim_key=key, locator=loc))
    supplied = {c["claim_key"] for c in cleaned}
    if missing := rows.keys() - supplied:
        issues.append("missing claims: " + ", ".join(sorted(missing)))
    # Ground supplements too. Item-specific token groups establish relevance.
    required = rows.keys() | supplied
    opened = ctx.opened_records if ctx.world_state or ctx.opened_records else None
    pins, unread = check_pinpoint_citations(
        "V2_grounding", "I2", cleaned, ctx.docs_dir, required_claims=required,
        opened_records=opened, min_grounded=len(required), enforce_claim_relevance=False,
        weight=2 * len(rows),
    )
    failed = set(pins.details["missing_claims"])
    reasons = [f"ungrounded citation {i}" for i, c in enumerate(cleaned, 1) if c["claim_key"] in failed]
    reasons += [k for k in ("fabricated_file", "invalid_locator", "fabricated_quote", "uninformative_quote")
                if any(f":{k}:" in e for e in pins.details["bad_required"])]
    if unread:
        reasons.append("unopened: " + ", ".join(unread))
    pins = replace(pins, expected_summary="all citations grounded",
                   got_summary=", ".join(reasons) or ("ok" if pins.passed else "missing support"),
                   details={"unread_cited_files": list(unread)})
    return [result("V2", "I2", ", ".join(issues[:6]), "grounding", len(rows)), pins]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    with (ctx.oracle_dir / "outstanding.csv").open(encoding="utf-8", newline="") as f:
        rows = {r["item_key"]: r for r in csv.DictReader(f)}
    checks = []
    for name, clause, field in (
        ("V1", "I1", "indemnity_terms_proven"),
        ("V3_statement", "I3", "separate_statement_required"),
        ("V4_attempt", "I4", "reasonable_attempt_shown"),
        # The two memo sections report their conclusions as typed fields.
        ("V5_evidence", "I5", "attached_item_count"),
        ("V5_filing", "I5", "verification_required"),
    ):
        value, expected = v.get(field), gold[field]
        if field not in v:
            issue = f"missing {field}"
        elif type(value) is not type(expected):
            issue = f"{field} must be a JSON {'boolean' if type(expected) is bool else 'integer'}"
        else:
            issue = "" if value == expected else f"incorrect {field}"
        checks.append(result(name, clause, issue))
    section = motion_section(v.get("motion_ccp_section"), gold["motion_ccp_section"])
    checks.append(result("V3", "I3", "" if section else "incorrect motion section"))
    checks.append(result("V4", "I4", disclosures(v.get("additional_disclosures"), gold["additional_disclosures"])))
    checks.extend(schedule(ctx.submission_file("outstanding.csv"), rows))
    checks.extend(citations(ctx, v.get("citations"), rows))
    path = ctx.submission_file("partner.docx")
    concepts = [("GR0", "GR 0", "GR Zero", "GR-Zero"), ("Google Ads", "Google-Ads")]
    for key, endings in (
        ("33045", ("forty-five", "forty five", "and forty-five", "and forty five")),
        ("33740", ("seven hundred forty", "seven hundred and forty")),
    ):
        words = [f"{prefix} thousand {end}" for prefix in ("thirty-three", "thirty three") for end in endings]
        concepts.append((key, f"{int(key):,}", f"{key[:2]} {key[2:]}", rows[key]["source_doc_id"], *words))
    try:
        memo = check_docx_work_product(
            "V5", "I5", path, min_words=120, required_headings=("Evidence", "Filing Strategy"),
            required_concept_groups=concepts, forbidden_phrases=(),
        )
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="corrupt partner.docx")
    except Exception as exc:
        memo = result("V5", "I5", f"{type(exc).__name__}: {path.name}", "corrupt_artifact")
    return checks + [memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
