import csv
import json
import sys
from dataclasses import replace
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, locate,
    run_harbor_verifier,
)


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:10]) or "matched",
                       failure_category="mismatch" if errors else "")


def require(check, errors):
    if not errors:
        return check
    notes = errors if check.passed else [*errors, check.got_summary]
    return replace(check, passed=False, score=0, got_summary=", ".join(notes[:10]),
                   failure_category=check.failure_category or "mismatch")


def pinpoints(ctx, items, gold):
    required = {c["claim_key"]: c["quote"].casefold().rsplit(" ", 1) for c in gold}
    files = {p.name: p for p in ctx.docs_dir.glob("*.eml")}
    fields = ("claim_key", "file", "locator", "quote")
    errors, cites, seen = [], [], set()
    for i, c in enumerate(items if isinstance(items, list) else [], 1):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip() for k in fields):
            errors.append(f"citation {i} missing fields")
            continue
        key, name, loc, quote = (c[k].strip() for k in fields)
        loc = loc.strip(" *`_")
        if loc.casefold() == "body":
            loc = "body"
        if key.casefold() in seen:
            errors.append(f"citation {i} duplicate claim_key")
        seen.add(key.casefold())
        if name not in files or not (loc == "body" or loc.startswith("header:")):
            errors.append(f"citation {i} filename or locator")
            continue
        if quote not in locate(files[name], loc):
            errors.append(f"citation {i} invalid span or nonverbatim quote")
        elif len(quote.split()) < 5:
            errors.append(f"citation {i} short excerpt")
        if key.casefold().startswith("shard:"):
            if key not in required or key != "shard:" + name or loc != "body":
                errors.append(f"citation {i} wrong exhibit or span")
            elif not all(token in quote.casefold() for token in required[key]):
                errors.append(f"citation {i} incomplete declaration")
        cites.append(dict(claim_key=key, file=name, locator=loc, quote=quote))
    grounded, _ = check_pinpoint_citations(
        "V1_citations", "I1", cites, ctx.docs_dir, required_claims=required,
        opened_records=ctx.opened_records, min_grounded=max(len(required), len(cites)))
    return require(grounded, errors)


def wrong_count(obj, key, expected):
    return not isinstance(obj, dict) or type(obj.get(key)) is not int or obj[key] != expected


def schedule(ctx, capacity, totals):
    path = ctx.submission_file("exceptions.csv")
    with (ctx.oracle_dir / "exceptions.csv").open() as f:
        rows = {r["left_id"]: r for r in csv.DictReader(f)}
    headers = sorted(next(iter(rows.values())))
    for r in rows.values():
        del r["rfp_now"]
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            data = [[s.strip() for s in r] for r in csv.reader(f, strict=True) if any(map(str.strip, r))]
    except (OSError, UnicodeError, csv.Error) as exc:
        err = [f"{type(exc).__name__}: {path.name}"]
        return [result("V2", "I2", err), result("V4_rfp", "I4", err)]

    errors, flags, selected = [], [], set()
    if not data or sorted(data[0]) != headers:
        errors.append("wrong or duplicate headers")
    if len(data) != len(rows) + 1:
        errors.append("incorrect row count")
    for i, values in enumerate(data[1:], 1):
        r = dict(zip(data[0], values))
        left, flag = r.get("left_id"), r.get("rfp_now", "").casefold()
        expected = rows.get(left, {})
        if not expected or r.get("right_id") != expected.get("right_id"):
            errors.append(f"pair {i} IDs")
        for k in ("first_byte", "last_byte"):
            if not r.get(k, "").isdecimal():
                errors.append(f"pair {i} {k} requires digits")
        if flag not in ("true", "false"):
            flags.append(f"pair {i} invalid rfp_now")
        if flag == "true":
            selected.add(left)
            if expected.get("kind") != "gap":
                flags.append(f"pair {i} ineligible RFP")
    if len(selected) != capacity:
        flags.append(f"selected {len(selected)} gaps, expected {capacity}")
    requested = sum(int(r["last_byte"]) - int(r["first_byte"]) + 1
                    for left, r in rows.items() if left in selected and r["kind"] == "gap")
    if wrong_count(totals, "requested_now", requested):
        flags.append("byte_totals.requested_now does not match selected gaps")
    match = check_csv_rows("V2", "I2", path, "left_id", rows, abs_tol=0,
                           numeric_columns=("first_byte", "last_byte"))
    for m in match.details.get("mismatches", []):
        errors.append(m["row_key"] + " " + m.get("col", "missing"))
    return [require(match, errors), result("V4_rfp", "I4", flags)]


def ids(v, key):
    values = v.get(key)
    return values if isinstance(values, list) and all(isinstance(x, str) for x in values) else []


def staging(ctx, chosen, scope, capacity):
    errors = []
    names = set(chosen)
    if len(names) != capacity or len(chosen) != capacity:
        errors.append(f"need {capacity} distinct RFAs, got {len(names)} of {len(chosen)}")
    if not names <= scope:
        errors.append("ineligible RFA exhibit")
    state = ctx.world_state
    tags = state.get("production_tags") or {}
    if not isinstance(tags, dict):
        return result("V4", "I4", ["invalid production_tags"])
    if set(tags) != names:
        errors.append("tag membership differs from rfa_now_ids")
    for name, tag in tags.items():
        fields = dict(item_id=name, responsiveness="RESPONSIVE", bates_group="RFA_NOW", objection_codes=[])
        errors.extend(f"{name} {k}" for k, v in fields.items() if not isinstance(tag, dict) or tag.get(k) != v)
    return require(check_world_state("V4", "I4", state, required_production_tag_ids=chosen), errors)


def service_terms(kind, count):
    labels = ("RFAs", "requests for admission", "admissions") if kind == "rfa" else (
        "RFPs", "requests for production", "production requests")
    if count == 1:
        labels += (kind.upper(),)
    nums = (str(count), "zero one two three four five six seven eight".split()[count])
    styles = ("", "**", "*", "`", "__")
    return [f"{n}{end} {start}{label}" for label in labels for n in nums
            for end in styles for start in styles] + [
        f"{labels[0]}{suffix}{end}{sep}{start}{n}" for n in nums for suffix in (" now", "")
        for end in styles for start in styles
        for sep in (" - ", " ", ": ", " = ", " | ", "-", " -", "- ", ":")]


def grade_task(ctx: VerifierContext):
    v = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    scope = set(gold["in_scope_ids"])
    got = ids(v, "in_scope_ids")
    membership = check_id_set_match("V1", "I1", got, scope)
    exact = sorted(got) == sorted(scope)
    checks = [require(membership, [] if exact else ["need unique exact in-scope filenames"]),
              pinpoints(ctx, v.get("citations"), gold["citations"])]
    totals = v.get("byte_totals")
    checks.append(result("V2_bytes", "I2", [
        f"byte_totals.{k} missing or wrong" for k in ("gap", "overlap")
        if wrong_count(totals, k, gold["byte_totals"][k])]))
    # The brief reports this proposal. V3 and V4 independently enforce the law.
    groups, errors = [], []
    for kind in ("rfa", "rfp"):
        obj, key = v.get(kind), kind + "s_now"
        checks.append(result("V3_" + kind, "I3", [
            f"{kind}.{k} missing or wrong" for k, n in gold[kind].items() if wrong_count(obj, k, n)]))
        now = gold["brief"][key]
        if isinstance(obj, dict) and all(type(obj.get(k)) is int for k in ("demand", "defer")):
            now = obj["demand"] - obj["defer"]
        if not 0 <= now <= len(scope) or wrong_count(v.get("brief"), key, now):
            errors.append(f"brief.{key} missing or inconsistent with proposal")
            now = gold["brief"][key]
        groups.append(service_terms(kind, now))
    checks.append(result("V6_brief", "I6", errors))
    for k in ("loss_proven", "missing_message_count"):
        ok = k in v and type(v[k]) is type(gold[k]) and v[k] == gold[k]
        checks.append(result("V5_" + k, "I5", [] if ok else [k + " missing or incorrect"]))
    a, p = (min(gold[k]["demand"], gold[k]["available"]) for k in ("rfa", "rfp"))
    checks.append(staging(ctx, ids(v, "rfa_now_ids"), scope, a))
    checks += schedule(ctx, p, totals)
    path = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product(
            "V6", "I6", path, min_words=120, required_headings=("Evidence", "Service"),
            required_concept_groups=groups, forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="Invalid DOCX: partner.docx", details={})
    except (OSError, ValueError, SyntaxError) as exc:
        memo = result("V6", "I6", [f"{type(exc).__name__}: {path.name}"])
    return checks + [memo]


if __name__ == "__main__":
    # Only bundled examples may supply local snapshots.
    args = sys.argv[1:]
    if "--submission-dir" in args and not any(x.startswith("--world-state") for x in args):
        sub = Path(args[args.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    run_harbor_verifier(grade_task)
