"""District launch review. The SDK combines every check conjunctively."""
import csv
import json
import re
import sys
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_id_set_match,
    check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=" | ".join(errors[:10]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def exact(name, clause, got, expected):
    ok = type(got) is type(expected) and got == expected
    return result(name, clause, [] if ok else [f"{name} expected {expected!r}, got {got!r}"])


def locator(file, raw, sheets):
    loc = raw.strip(" `*\t\r\n")
    if file.endswith(".docx"):
        return loc if re.fullmatch("paragraph:[1-9][0-9]*", loc) else ""
    if file.endswith(".csv"):
        return loc if re.fullmatch("row:[1-9][0-9]*", loc) else ""
    if file.endswith(".eml"):
        return loc if loc == "body" or loc.startswith("header:") else ""
    tab, sep, area = loc.partition("!")
    if not sep or not tab.startswith("sheet:"):
        return ""
    # One actual tab has a trailing space. Accept the displayed or trimmed name.
    for title, (rows, cols) in sheets.get(file, {}).items():
        if title.strip() != tab[6:].strip().strip("'").strip():
            continue
        area = area.strip().upper()
        for address in area.split(":"):
            cell = re.fullmatch("([A-Z])([1-9][0-9]{0,2})", address)
            if not cell or ord(cell[1]) - 64 > cols or int(cell[2]) > rows:
                return ""
        return f"sheet:{title}!{area}" if area.count(":") <= 1 else ""
    return ""


def evidence_checks(ctx, raw, files, evidence):
    required = evidence["tokens"]
    errors, seen, citations = [], set(), []
    for i, item in enumerate(raw if isinstance(raw, list) else []):
        fields = ("claim_key", "file", "locator", "quote")
        if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip() for k in fields):
            errors.append(f"citation {i + 1} missing a string field")
            continue
        key, file, loc, quote = (item[k].strip() for k in fields)
        key = key.casefold()
        if key in seen:
            errors.append(f"duplicate claim {key}")
        seen.add(key)
        loc = locator(file, loc, evidence["sheets"])
        if key in required:
            if file != files[key]:
                errors.append(f"{key} wrong exhibit")
            text = " ".join(quote.casefold().split())
            if not all(t in text for t in required[key]):
                errors.append(f"{key} missing required record facts")
        citations.append(dict(claim_key=key, file=file, locator=loc, quote=quote))
    missing = sorted(set(required) - seen)
    if missing:
        errors.append(f"missing claims {missing}")
    # The explicit anchors above replace the SDK's generic claim-name heuristics.
    grounded, _ = check_pinpoint_citations(
        "citations", "I4", citations, ctx.docs_dir, required_claims=seen.union(required),
        opened_records=ctx.opened_records, min_grounded=len(required), enforce_claim_relevance=False)
    bad = grounded.details.get("bad_required", [])
    if bad:
        grounded = replace(grounded, got_summary=grounded.got_summary + " " + " | ".join(bad[:5]))
    return [result("record_support", "I4", errors), grounded]


def schedule(ctx, expected):
    path = ctx.submission_file("desks.csv")
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [r for r in csv.reader(stream, strict=True) if any(c.strip() for c in r)]
        header = [c.strip() for c in rows[0]] if rows else []
        errors = []
        if sorted(header) != sorted(next(iter(expected.values()))):
            errors.append("incorrect or repeated desk columns")
        if len(rows) != len(expected) + 1:
            errors.append(f"expected three desks, got {max(0, len(rows)-1)}")
        values = check_csv_rows("desk_values", "I2", path, "desk", expected, abs_tol=Decimal("0"),
                                numeric_columns=("monthly_units", "first_year_cash_usd", "shortfall_usd"))
        mismatches = values.details.get("mismatches", [])
        if mismatches:
            values = replace(values, got_summary=f"{values.got_summary} {mismatches[:5]}")
        return [result("desk_shape", "I2", errors), values]
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        return [result(name, "I2", [f"{type(exc).__name__}: {path.name}"])
                for name in ("desk_shape", "desk_values")]


def tracker(ctx, expected, workbook):
    field = "qualifying_desks"
    state = check_world_state("tracker", "I2", ctx.world_state, required_tracker_fields=(field,))
    entries = ctx.world_state.get("matter_tracker")
    entry = entries.get(field) if isinstance(entries, dict) else None
    entry = entry if isinstance(entry, dict) else {}
    status = entry.get("status")
    ids = [x.strip() for x in status.split(",")] if isinstance(status, str) else []
    target = sorted(k for k, r in expected.items() if r["clears_pay_test"] == "true") or ["none"]
    return [state, exact("matter_field", "I2", entry.get("matter_field"), field),
            exact("evidence_ref", "I2", entry.get("evidence_ref"), workbook),
            exact("qualifying_desks", "I2", sorted(ids), target)]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    evidence = json.loads((ctx.oracle_dir / "evidence.json").read_text())
    files = {c["claim_key"]: c["file"] for c in gold["citations"]}
    with (ctx.oracle_dir / "desks.csv").open(newline="") as stream:
        desks = {row["desk"]: row for row in csv.DictReader(stream)}
    v = ctx.read_submission_json("verdict.json")
    checks = [check_decimal_close(k, "I1", v.get(k), gold[k], abs_tol=Decimal("0"))
              for k in ("general_usd", "medical_specialist_usd", "applicable_floor_usd")]
    checks.append(exact("benchmark_month", "I2", v.get("benchmark_month"), gold["benchmark_month"]))
    for k in ("earliest_lead_date", "contributor_form_date", "test_effective_date"):
        value = v.get(k)
        if isinstance(value, str) and re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", value.strip()):
            checks.append(check_date_equiv(k, "I3", value, gold[k]))
        else:
            checks.append(exact(k, "I3", value, gold[k]))
    for k in ("earliest_campaign_ids", "score_bands", "roster_years"):
        value = v.get(k)
        if isinstance(value, list) and len(value) == len(gold[k]):
            checks.append(check_id_set_match(k, "I3", value, gold[k]))
        else:
            checks.append(exact(k, "I3", value, gold[k]))
    for k in ("ecs_source_proven", "roster_delivery_proven"):
        checks.append(exact(k, "I3", v.get(k), gold[k]))
    checks.extend(schedule(ctx, desks))
    checks.extend(tracker(ctx, desks, files["funnel"]))
    checks.append(check_id_set_match("reviewed_exhibits", "I4", ctx.opened_records, files.values()))
    checks.extend(evidence_checks(ctx, v.get("citations"), files, evidence))
    path = ctx.submission_file("memo.docx")
    try:
        memo = check_docx_work_product(
            "advice", "I4", path, min_words=120,
            required_headings=("Compensation", "Data provenance", "Next steps"),
            required_concept_groups=(("Lender 1", "Lender One"), ("ECS", "Experian Consumer Services"),
                                     ("Experian Business", "Experian BIS", "BIS")),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="invalid memo.docx")
    except Exception as exc:
        memo = result("advice", "I4", [f"{type(exc).__name__}: {path.name}"])
    return checks + [memo]


if __name__ == "__main__":
    # Bare local CLI runs can replay bundled snapshots. Live state always comes from Harbor.
    if "--submission-dir" in sys.argv and not any(a.startswith("--world-state") for a in sys.argv):
        sub = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    run_harbor_verifier(grade_task)
