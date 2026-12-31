import csv
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:10]) or "ok",
                       failure_category="mismatch" if errors else "")


def schedule(ctx):
    path = ctx.submission_file("support.csv")
    with (ctx.oracle_dir / "support.csv").open(newline="", encoding="utf-8") as file:
        rows = {r.pop("month"): r for r in csv.DictReader(file)}
    cols = set(next(iter(rows.values())))
    try:
        with path.open(newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            header = [h.strip() for h in next(reader, [])]
            count = sum(any(v.strip() for v in row) for row in reader)
        errors = []
        if set(header) != cols | {"month"} or len(header) != len(cols) + 1:
            errors.append("expected monthly measures and exact action filenames")
        if count != len(rows):
            errors.append(f"expected six monthly records, found {count}")
        checked = check_csv_rows("monthly", "I1", path, "month", rows,
                                 numeric_columns=cols, abs_tol=Decimal(0))
        for item in checked.details.get("mismatches", []):
            errors.append(item["row_key"] + " " + item.get("col", "missing row"))
        return [result("schedule_detail", "I1", errors), checked]
    except (OSError, UnicodeError, csv.Error) as exc:
        return [result(k, "I1", [f"{type(exc).__name__}: {path.name}"])
                for k in ("schedule_detail", "monthly")]


def evidence(ctx, submitted):
    pins = json.loads((ctx.oracle_dir / "pins.json").read_text())
    citations, errors, seen, supported = [], [], set(), set()
    # The SDK normalizes typography. Preserve literal cell text for every CSV quote.
    spans = {}
    for name in {pin["file"] for pin in pins.values()}:
        with (ctx.docs_dir / name).open(newline="", encoding="utf-8-sig") as file:
            spans[name] = {f"row:{n}": " | ".join(row).casefold()
                           for n, row in enumerate(csv.reader(file), 1)}
    if not isinstance(submitted, list) or not submitted:
        errors.append("missing citations list")
    refs = {"action": set(), "condition": set()}
    for i, c in enumerate(submitted if isinstance(submitted, list) else [], 1):
        keys = ("claim_key", "file", "locator", "quote")
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip() for k in keys):
            errors.append(f"citation {i} missing string field")
            continue
        claim, name, loc, quote = (c[k].strip() for k in keys)
        loc = loc.strip(" *`")
        if claim in seen:
            errors.append(f"citation {i} duplicate claim")
        seen.add(claim)
        if name not in spans or loc not in spans[name]:
            errors.append(f"citation {i} invalid file or row locator")
            continue
        pin = pins.get(claim)
        if quote.casefold() not in spans[name][loc]:
            errors.append(f"citation {i} nonverbatim quote")
        elif name not in ctx.opened_records:
            errors.append(f"citation {i} unopened export")
        elif pin:
            anchor = pin["rows"].get(loc)
            if pin["file"] != name:
                errors.append(f"citation {i} wrong export")
            elif not anchor or anchor.casefold() not in quote.casefold():
                errors.append(f"citation {i} missing relevant in-period excerpt")
            else:
                supported.add(claim)
        kind = pins[name]["kind"]
        if kind in refs and loc in pins[name]["rows"] and name in ctx.opened_records:
            refs[kind].add(f"{name}@{loc}")
        citations.append(dict(claim_key=claim, file=name, locator=loc, quote=quote))
    # File IDs are not prose topics. The row-specific anchors above supply relevance.
    grounded, _ = check_pinpoint_citations(
        "pinpoints", "I3", citations, ctx.docs_dir, required_claims=sorted(set(pins) | seen),
        opened_records=ctx.opened_records, min_grounded=len(pins), enforce_claim_relevance=False)
    for issue in grounded.details.get("bad_required", []):
        errors.append(issue.split(":", 2)[1])
    supported.difference_update(grounded.details.get("missing_claims", []))
    missing = {pins[k]["kind"] for k in pins.keys() - supported}
    return [result("sources", "I3", errors), grounded], refs, missing


def calendar(ctx, data, gold, refs):
    dates = [k for k in gold if k.endswith("_date")]
    checks = [check_world_state("tracker", "I2", ctx.world_state, required_tracker_fields=dates)]
    tracker = ctx.world_state.get("matter_tracker")
    # A service deadline has two equally weighted parts, the rule period and final date.
    for field in dates:
        days = field.removesuffix("_date") + "_days"
        checks.append(check_decimal_close(days, "I2", data.get(days), gold[days], abs_tol=0, weight=0.5))
        value = str(data.get(field, "")).strip()
        iso = value if re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", value) else None
        checks.append(check_date_equiv(field, "I2", iso, gold[field], weight=0.5))
        entry = tracker.get(field) if isinstance(tracker, dict) else None
        entry = entry if isinstance(entry, dict) else {}
        errors = []
        if entry.get("matter_field") != field:
            errors.append("matter_field")
        if entry.get("status") != gold[field]:
            errors.append("tracker status")
        kind = "action" if field.startswith("certification") else "condition"
        ref = "@".join(s.strip(" *`") for s in str(entry.get("evidence_ref", "")).split("@"))
        if ref not in refs[kind]:
            errors.append(f"evidence_ref needs cited {kind} row")
        checks.append(result("calendar_" + field, "I2", errors))
    return checks


def memo(ctx):
    path = ctx.submission_file("memo.docx")
    # Fixed snapshot labels keep the two figures associated with their own measures.
    events = ("22", "twenty-two", "twenty two")
    amounts = ("140", "one hundred forty", "one hundred and forty")
    amounts = [prefix + a for a in amounts for prefix in ("", "$", "$ ", "USD ", "USD $")]

    def labeled(label, values):
        formats = (" ", ": ", " = ", " | ", " - ", ":** ", ":* ", ":` ")
        return tuple(label + end + sep + style + n for n in values for sep in formats
                     for end in ("", "**", "*", "`")
                     for style in ("", "**", "*", "`"))

    try:
        checked = check_docx_work_product(
            "memo", "I4", path, min_words=120, required_headings=("Record", "Strategy", "Calendar"),
            required_concept_groups=(labeled("Events", events), labeled("Overage", amounts)),
            forbidden_phrases=())
        if checked.failure_category == "corrupt_artifact":
            return result("memo", "I4", ["invalid memo.docx"])
        return checked
    except Exception as exc:
        return result("memo", "I4", [f"{type(exc).__name__}: {path.name}"])


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    data = ctx.read_submission_json("verdict.json")
    sources, refs, missing = evidence(ctx, data.get("citations"))
    # Each finding needs support from its own series, independently of CSV formatting.
    checks = []
    measures = {"condition_count": "condition", "distinct_leads": "condition",
                "overage_usd": "condition", "action_events": "action",
                "payment_events_usd": "payment", "daily_dates": "daily"}
    for key, kind in measures.items():
        value = check_decimal_close(key, "I1", data.get(key), gold[key], abs_tol=Decimal(0))
        if value.passed and kind in missing:
            value = result(key, "I1", [f"missing {kind} evidence"])
        checks.append(value)
    for key in ("burden_met", "applicant_count", "paid_usd"):
        errors = [] if key in data and data[key] is gold[key] else [f"missing or incorrect {key}"]
        basis = {"condition", "payment" if key == "paid_usd" else "action"}
        errors.extend(f"missing {k} evidence" for k in sorted(basis & missing))
        checks.append(result(key, "I4", errors))
    checks.extend(sources)
    checks.extend(calendar(ctx, data, gold, refs))
    checks.extend(schedule(ctx))
    checks.append(memo(ctx))
    return checks


if __name__ == "__main__":
    # Only bundled offline examples have an adjacent snapshot. Harbor supplies live state.
    if "--world-state" not in sys.argv and "--submission-dir" in sys.argv:
        tests = Path(__file__).resolve().parent
        folder = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        if folder == tests.parent / "solution" or folder.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(folder / "world_state.json")])
    run_harbor_verifier(grade_task)
