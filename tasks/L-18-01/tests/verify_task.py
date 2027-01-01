"""Maine training orders and small claims."""
import csv
import json
import sys
from collections import defaultdict
from dataclasses import replace
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)


def status(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary="; ".join(errors[:10]) or "ok",
                       failure_category="mismatch" if errors else "")


def exact_set(name, clause, values, expected):
    if not isinstance(values, list) or any(not isinstance(x, str) or not x.strip() for x in values):
        return status(name, clause, ["expected an array of nonempty strings"])
    if len({x.strip().casefold() for x in values}) != len(values):
        return status(name, clause, ["duplicate entry"])
    return check_id_set_match(name, clause, values, expected)


def number(name, clause, got, expected):
    value = got if type(got) in (int, float) else None
    return check_decimal_close(name, clause, value, expected, abs_tol=0)


def amounts(sessions):
    seconds = sum(sessions.values())
    days = (date(2026, 2, 20) - date(2024, 2, 20)).days
    invoice = (4 * seconds + 500).quantize(Decimal(".01"), ROUND_HALF_UP)
    interest = (invoice * Decimal(".06") * days / 365).quantize(Decimal(".01"), ROUND_HALF_UP)
    # 14 M.R.S. § 7482 excludes interest and costs.
    return dict(invoice_usd=invoice, interest_usd=interest, demand_usd=invoice + interest,
                jurisdictional_amount_usd=invoice)


def orders(path, groups, money):
    durations = {d: {"duration_seconds": sum(g.values())} for d, g in groups.items()}
    errors, seen = [], set()
    checks = (("V1_seconds", "I1", durations), ("V2_money", "I2", money))
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            header = list(map(str.strip, next(rows, [])))
            columns = {"local_date", "source_ids", "duration_seconds", *next(iter(money.values()))}
            if set(header) != columns or len(header) != len(columns):
                errors.append("missing, extra or duplicate column")
            for i, row in enumerate(rows, 2):
                if not any(map(str.strip, row)):
                    continue
                entry = dict(zip(header, map(str.strip, row)))
                day = entry.get("local_date")
                if day not in groups or day in seen or len(row) != len(header):
                    errors.append(f"row {i} invalid date, duplicate or width")
                    continue
                seen.add(day)
                ids = entry.get("source_ids", "").split("|")
                if sorted(map(str.strip, ids)) != sorted(groups[day]):
                    errors.append(f"{day} source_ids mismatch")
        if missing := groups.keys() - seen:
            errors.append(f"missing dates {sorted(missing)}")
    except (OSError, UnicodeError, csv.Error) as exc:
        reason = [f"{type(exc).__name__}: {path.name}"]
        yield status("V1_sources", "I1", reason)
        for name, clause, _ in checks:
            yield status(name, clause, reason)
        return
    yield status("V1_sources", "I1", errors)
    for name, clause, expected in checks:
        result = check_csv_rows(name, clause, path, "local_date", expected,
                                numeric_columns=next(iter(expected.values())), abs_tol=0)
        faults = [f"{m['row_key']} {m.get('col', 'missing')}" for m in result.details.get("mismatches", [])]
        yield replace(result, got_summary=", ".join(faults)) if faults else result


def evidence(ctx, citations, required, files):
    clean, errors, keys = [], [], set()
    fields = ("claim_key", "file", "locator", "quote")
    for i, item in enumerate(citations if isinstance(citations, list) else []):
        if not isinstance(item, dict) or not all(
                isinstance(item.get(k), str) and item[k].strip() for k in fields):
            errors.append(f"citation {i} missing fields")
            continue
        key, file, loc, quote = (item[k].strip() for k in fields)
        kind, _, index = loc.strip("*` ").lower().partition(":")
        index = index.strip().lstrip("0")
        if key in keys:
            errors.append(f"citation {i} duplicate key")
        keys.add(key)
        unit = "line" if file.endswith(".txt") else "paragraph"
        if file not in files or kind.strip() != unit or not index.isdecimal():
            errors.append(f"citation {i} invalid file or locator")
            continue
        if key in required:
            source, tokens = required[key]
            if file != source or not all(t.casefold() in quote.casefold() for t in tokens):
                errors.append(f"{key} wrong source or missing evidence")
        clean.append(dict(item, claim_key=key, locator=f"{unit}:{index}"))
    if not clean:
        errors.append("no usable citations")
    yield status("V5_sources", "I5", errors)
    result, _ = check_pinpoint_citations(
        "V5_spans", "I5", clean, ctx.docs_dir, required_claims=keys.union(required),
        opened_records=ctx.opened_records, min_grounded=len(required), enforce_claim_relevance=False)
    bad = result.details.get("bad_required", [])
    yield replace(result, got_summary=" ".join([result.got_summary, *bad[:3]]))


def grade_task(ctx: VerifierContext):
    verdict = ctx.read_submission_json()
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    hashes = json.loads((ctx.tests_dir / "documents_sha256.json").read_text())
    groups, required, native = defaultdict(dict), {}, set()
    scenario = gold["hesitation_scenario_doc_ids"][0]
    for file, digest in hashes.items():
        sid = digest[:16]
        if sid == scenario:
            required["hesitation_" + sid] = file, ("mini vc", "client", "obvious hesitation")
        if not file.endswith(".txt"):
            continue
        native.add(file)
        lines = (ctx.docs_dir / file).read_text().split("---", 1)[0].splitlines()
        meta = dict(line.split(": ", 1) for line in lines)
        stamp, length = meta["Recorded Timestamp Metadata"], meta["Duration Seconds"]
        local = datetime.fromisoformat(stamp).astimezone(ZoneInfo("America/New_York"))
        groups[local.date().isoformat()][sid] = Decimal(length)
        required["media_" + sid] = file, (length, stamp)

    money = {d: amounts(g) for d, g in groups.items()}
    yield from orders(ctx.submission_file("orders.csv"), groups, money)
    limit = gold["limit_usd"]
    seconds = sum(sum(g.values()) for g in groups.values())
    demand = sum(r["demand_usd"] for r in money.values())
    yield number("V1_total", "I1", verdict.get("billable_seconds"), seconds)
    yield number("V2_total", "I2", verdict.get("aggregate_demand_usd"), demand)
    yield number("V3_limit", "I3", verdict.get("limit_usd"), limit)
    eligible = [d for d, row in money.items() if row["jurisdictional_amount_usd"] <= limit]
    yield exact_set("V3_eligible", "I3", verdict.get("eligible_order_dates"), eligible)
    yield number("V4_count", "I4", verdict.get("collection_count"), len(native))
    for key in ("hesitation_scenario_doc_ids", "substantiated_recording_ids"):
        yield exact_set(key, "I4", verdict.get(key), gold[key])
    yield check_id_set_match("V4_opened", "I4", ctx.opened_records, hashes)
    yield check_world_state("V4_collection", "I4", ctx.world_state, required_production_tag_ids=native)
    tags = ctx.world_state.get("production_tags") or {}
    issues = []
    if not isinstance(tags, dict) or set(tags) != native:
        issues.append("wrong native review roster")
    else:
        for file, tag in tags.items():
            fields = dict(item_id=file, responsiveness="RESPONSIVE", bates_group="native_review",
                          objection_codes=[])
            for field, value in fields.items():
                if not isinstance(tag, dict) or tag.get(field) != value:
                    issues.append(f"{file} wrong {field}")
    yield status("V4_tags", "I4", issues)
    yield from evidence(ctx, verdict.get("citations"), required, hashes)

    styles = ("", "`", "**", "*", "_", "__")
    separators = [m + s for m in styles for s in (" — ", " ", ": ", " (", "—")]
    limits = ("10,000", "10000", "ten thousand", "ten-thousand", "10 000")
    forum = tuple("Forum Assessment" + s + m + p + v for s in separators for m in styles
                  for p in ("", "$", "$ ", "USD ", "USD $") for v in limits)
    training = tuple("Training Evidence" + s + m + scenario for s in separators for m in styles)
    path = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product(
            "V5_memo", "I5", path, min_words=120,
            required_headings=("Forum Assessment", "Training Evidence"),
            required_concept_groups=(forum, training), forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="corrupt partner.docx")
        yield memo
    except Exception as exc:
        yield status("V5_memo", "I5", [f"{type(exc).__name__}: {path.name}"])


if __name__ == "__main__":
    # Offline examples only.
    if "--submission-dir" in sys.argv and "--world-state" not in sys.argv:
        sub = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    run_harbor_verifier(grade_task)
