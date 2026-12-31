import csv
import json
import re
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_pinpoint_citations, check_world_state,
    locate, normalize, parse_decimal, run_harbor_verifier,
)


def result(name, clause, issues):
    return CheckResult(name, clause, not issues, got_summary=", ".join(issues) or "ok",
                       failure_category="value_mismatch" if issues else "")


def clean(value):
    return value.strip(" *`\t\r\n") if isinstance(value, str) else ""


def same_ids(ids, expected):
    return isinstance(ids, list) and all(isinstance(i, str) for i in ids) and sorted(ids) == sorted(expected)


def schedule(ctx, weeks):
    path = ctx.submission_file("cohort_schedule.csv")
    with (ctx.oracle_dir / path.name).open() as f:
        rows = {r.pop("week_end"): r for r in csv.DictReader(f)}
    with path.open(encoding="utf-8-sig", newline="") as f:
        data = [r for r in csv.reader(f) if any(x.strip() for x in r)]
    errors = []
    if len(data) != len(rows) + 1:
        errors.append("expected seven data rows")
    header = [s.strip() for s in data[0]] if data else []
    if set(header) != {"week_end", *next(iter(rows.values()))}:
        errors.append("incorrect header")
    for money in (False, True):
        expected = {d: {k: v for k, v in r.items() if k.endswith("_usd") == money}
                    for d, r in rows.items()}
        check = check_csv_rows("rows", "IC2", path, "week_end", expected, abs_tol=.01 if money else 0)
        if not check.passed:
            errors.append(check.failure_category)
            errors.extend(m["row_key"] + "/" + m.get("col", "missing")
                          for m in check.details.get("mismatches", []))
    if not errors:
        submitted = [dict(zip(header, map(str.strip, line))) for line in data[1:]]
        # Two independently checked amounts can each differ by one cent.
        diffs = [r["week_end"] for r in submitted
                 if abs(parse_decimal(r["approved_usd"]) - parse_decimal(r["detail_approved_usd"])) > Decimal(".02")]
        if not same_ids(weeks, diffs):
            errors.append("approval_exception_weeks vs schedule")
    return result("C2_schedule", "IC2", errors)


def index(data, issues, label):
    out = {}
    seen = set()
    if not isinstance(data, list):
        issues.append("missing " + label)
        return out
    for i, row in enumerate(data):
        k = row.get("claim_key") if isinstance(row, dict) else None
        if not isinstance(k, str) or not k.strip() or k.strip().casefold() in seen:
            issues.append(f"{label}[{i}] missing or repeated key")
            continue
        seen.add(k.strip().casefold())
        out[k.strip()] = dict(row, claim_key=k.strip(), locator=clean(row.get("locator")))
    return out


def evidence(ctx, verdict, gold, anchors, opened):
    issues = []
    cites = index(verdict.get("citations"), issues, "citation")
    files = {c["claim_key"]: c["file"] for c in gold["citations"]}
    valid = []
    for i, (key, c) in enumerate(cites.items()):
        file, loc, quote = c.get("file"), c["locator"], c.get("quote")
        if file not in files.values() or not isinstance(quote, str) or not quote.strip():
            issues.append(f"citation[{i}] file or quote")
            continue
        pattern = {"pdf": "page:[1-9][0-9]*", "docx": "paragraph:[1-9][0-9]*",
                   "xlsx": "sheet:Sheet1![A-Z]{1,3}[1-9][0-9]{0,6}"}[file.rsplit(".", 1)[1]]
        if not re.fullmatch(pattern, loc):
            issues.append(f"citation[{i}] locator")
            continue
        valid.append(c)
        if file.endswith(".xlsx") and normalize(quote) != normalize(locate(ctx.docs_dir / file, loc)):
            issues.append(f"citation[{i}] incomplete cell")
        if key in files:
            choices = anchors[key].get(loc, [])
            if files[key] != file or not any(all(t.casefold() in normalize(quote) for t in group)
                                              for group in choices):
                issues.append(key + " evidence mismatch")
    grounded, _ = check_pinpoint_citations(
        "C3_grounding", "IC3", valid, ctx.docs_dir, required_claims=files.keys() | cites.keys(),
        opened_records=opened, min_grounded=len(files), enforce_claim_relevance=False)
    audit = index(verdict.get("script_tracker_audit"), issues, "audit")
    if len(audit) != len(gold["script_tracker_audit"]):
        issues.append("audit size")
    for row in gold["script_tracker_audit"]:
        key = row["claim_key"]
        item = audit.get(key, {})
        if item.get("classification") != row["classification"]:
            issues.append(key + " classification")
        for field in ("file", "locator"):
            if not item.get(field) or item[field] != cites.get(key, {}).get(field):
                issues.append(key + " audit " + field)
    return [grounded, result("C3_audit", "IC3", issues)]


def actions(state, target, exclusions):
    tags, holds, tracker = "production_tags", "litigation_holds", "matter_tracker"
    presence = check_world_state("C4_actions", "IC4", state,
        required_production_tag_ids=target[tags], required_hold_custodians=target[holds],
        required_tracker_fields=target[tracker])
    checks = [presence]
    scopes = set()
    for group in (tags, holds, tracker):
        errors = []
        actual = state.get(group)
        actual = actual if isinstance(actual, dict) else {}
        if actual.keys() != target[group].keys():
            errors.append("incorrect IDs")
        if group == tags:
            out = [k for k, v in actual.items() if isinstance(v, dict) and v.get("responsiveness") == "NON_RESPONSIVE"]
            if not same_ids(exclusions, out):
                errors.append("bn_exclusions vs tags")
        for key, expected in target[group].items():
            got = actual.get(key)
            if not isinstance(got, dict):
                errors.append("missing " + key)
                continue
            for field, wanted in expected.items():
                value = got.get(field)
                if field == "scope_summary":
                    scope = normalize(value) if isinstance(value, str) else ""
                    ok = len(scope) >= 15 and scope not in scopes
                    scopes.add(scope)
                elif field == "status":
                    ok = check_decimal_close(key, "IC4", value, wanted).passed
                elif field == "evidence_ref":
                    ok = "#".join(clean(x) for x in str(value).split("#")) == wanted
                else:
                    ok = value == wanted
                if not ok:
                    errors.append(key + "/" + field)
        checks.append(result("C4_" + group, "IC4", errors))
    return checks


def headline(label, number, words):
    split = "hundred " if "hundred" in words else "thousand "
    forms = [f"{number:,}", str(number)]
    for phrase in (words, words.replace(split, split + "and ")):
        forms.extend([phrase, phrase.replace("-", " ")])
    return [label + sep + mark + unit + amount
            for sep in (" ", ": ", " - ", " | ", "** ", "**: ", ":** ", "* ", "` ")
            for mark in ("", "**", "*", "`")
            for unit in ("", "$", "$ ", "USD ", "USD $", "US$") for amount in forms]


def grade_task(ctx: VerifierContext):
    def oracle(name):
        return json.loads((ctx.oracle_dir / (name + ".json")).read_text())

    gold = oracle("verdict")
    verdict = ctx.read_submission_json()
    checks = []
    for key, expected in gold.items():
        if isinstance(expected, int):
            v = verdict.get(key)
            checks.append(check_decimal_close("C1_" + key, "IC1", v if type(v) in (int, float) else None,
                          expected, abs_tol=.01 if key.endswith("_usd") else 0))
    for key, clause in (("approval_exception_weeks", "IC2"), ("bn_exclusions", "IC4")):
        checks.append(result(key, clause, [] if same_ids(verdict.get(key), gold[key]) else [key + " mismatch"]))
    try:
        checks.append(schedule(ctx, verdict.get("approval_exception_weeks")))
    except Exception as exc:
        checks.append(result("C2_schedule", "IC2", [f"{type(exc).__name__}: cohort_schedule.csv"]))

    state = ctx.world_state
    # Only local reference directories can supply a saved state.
    sub, tests = ctx.submission_dir.resolve(), ctx.tests_dir.resolve()
    opened = ctx.opened_records
    if not state and (sub == tests.parent / "solution" or sub.parent == tests / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(state.get("opened_records", []))
    checks.extend(evidence(ctx, verdict, gold, oracle("anchors"), opened))
    checks.extend(actions(state, oracle("world_state"), verdict.get("bn_exclusions")))
    path = ctx.submission_file("memorandum.docx")
    concepts = (
        headline("TSR refunds", gold["tsr_refund_usd"], "forty-three thousand five hundred sixty"),
        headline("New York fees", gold["ny_fees_usd"], "three thousand five hundred twenty-five"),
        headline("Combined reserve", gold["combined_reserve_usd"], "forty-seven thousand eighty-five"),
    )
    try:
        memo = check_docx_work_product("C3_memo", "IC3", path, min_words=120,
            required_headings=("TSR refunds", "New York fees", "Combined reserve", "Reconciliation", "Controls"),
            required_concept_groups=concepts, forbidden_phrases=(), check_prose_coherence=False)
        if memo.failure_category == "corrupt_artifact":
            memo = result("C3_memo", "IC3", ["invalid " + path.name])
    except Exception as exc:
        memo = result("C3_memo", "IC3", [f"{type(exc).__name__}: {path.name}"])
    return checks + [memo]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
