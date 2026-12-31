"""Eighth Circuit fee review."""
import csv
import json
import sys
from dataclasses import replace
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state,
    run_harbor_verifier,
)

FILES = {
    "print_stamp": "EX_01_record.pdf",
    "net_income": "2d740238_EX_01_record.pdf",
    "operating_cash_flow": "6c3f2eb8_EX_01_record.pdf",
    "credit_example": "EX_01_structured.csv",
}
OUTSIDE = {"EX_02_record.pdf", "cd38d767_EX_02_record.pdf"}
COLS = dict(face="Total", paid="AmountPaid", credited="AmountCredited")


def result(key, clause, ok, reason):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else reason,
                       failure_category="" if ok else "value_mismatch")


def ledger(ctx):
    months, credits = {}, {}
    with (ctx.docs_dir / FILES["credit_example"]).open(encoding="utf-8-sig", newline="") as f:
        for i, row in enumerate(csv.DictReader(f), 2):
            if row["Type"] != "ACCREC" or not all(row[k].startswith("2022-") for k in ("DateString", "FullyPaidOnDate")):
                continue
            month = months.setdefault(row["DateString"][:7], dict.fromkeys(["count", *COLS], 0))
            month["count"] += 1
            for key, col in COLS.items():
                month[key] += Decimal(row[col])
            if Decimal(row["AmountCredited"]):
                credits[f"row:{i}"] = (row["FullyPaidOnDate"], row["Total"] + " | " + row["AmountDue"] + " |",
                                       row["AmountPaid"] + " | " + row["AmountCredited"])
    return months, credits


def schedule(path, months):
    try:
        check = check_csv_rows("monthly", "I2", path, "month", months,
                               numeric_columns=("count", *COLS), abs_tol=0)
        if check.failure_category == "corrupt_artifact":
            return replace(check, got_summary="invalid collections.csv")
        if not check.passed:
            errors = check.details.get("mismatches", [])
            return replace(check, got_summary=check.got_summary + (f" {errors[:3]}" if errors else ""))
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream)
            names = {v.strip() for v in next(rows)}
            n = sum(any(v.strip() for v in r) for r in rows)
        if names != {"month", "count", *COLS} or n != len(months):
            return result("monthly", "I2", False, f"unexpected columns or additional rows ({n})")
        return check
    except (OSError, UnicodeError, csv.Error, StopIteration) as exc:
        return result("monthly", "I2", False, f"{type(exc).__name__}: {path.name}")


def evidence(ctx, raw, credits, bases):
    anchors = {
        "print_stamp": ("balance sheet", "02/27/25", "2022"),
        "net_income": ("net income", f"{bases['net_income']:,.2f}"),
        "operating_cash_flow": ("net cash provided by", "operating activities",
                                f"{bases['operating_cash_flow']:,.2f}"),
    }
    pins, issues, seen = [], [], set()
    fields = ("claim_key", "file", "locator", "quote")
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip() for k in fields):
            issues.append(f"incomplete citation {i}")
            continue
        key, file, loc, quote = (c[k].strip() for k in fields)
        kind, _, num = (s.strip("*` ") for s in loc.lower().partition(":"))
        loc = f"{kind}:{num}"
        if kind != ("row" if file.endswith(".csv") else "page") or not num.isdecimal():
            issues.append(f"{key} expected page:N or row:N")
            loc = ""
        if key in seen:
            issues.append(f"duplicate {key}")
        seen.add(key)
        pins.append(dict(c, locator=loc, claim_key=key))
        if key in FILES:
            terms = credits.get(loc) if key == "credit_example" else anchors[key]
            q = " ".join(quote.casefold().split())
            if file != FILES[key]:
                issues.append(f"{key} wrong exhibit")
            elif not terms or not all(t in q for t in terms):
                issues.append(f"{key} insufficient support at {loc}")
    issues.extend(f"missing {k}" for k in FILES if k not in seen)
    yield result("support", "I4", not issues, ", ".join(issues[:6]))
    # The SDK skips nonrequired extras, so require every supplied key.
    check, _ = check_pinpoint_citations(
        "pinpoints", "I4", pins, ctx.docs_dir, required_claims=seen.union(FILES),
        opened_records=ctx.opened_records, min_grounded=len(FILES), enforce_claim_relevance=False)
    bad = check.details.get("bad_required")
    yield replace(check, got_summary=check.got_summary + f" {bad[:3]}") if bad else check


def production(ctx, v):
    state = ctx.world_state
    tags = state.get("production_tags")
    tags = tags if isinstance(tags, dict) else {}
    yield result("request", "I3", v.get("advice_request_privileged") is True, "advice request privilege")
    yield result("attachments", "I3", v.get("privileged_files") == [], "attachment privilege list")
    yield check_id_set_match("review", "I3", ctx.opened_records, set(FILES.values()) | OUTSIDE)
    yield check_world_state("release", "I3", dict(state, production_tags=tags),
                            required_production_tag_ids=FILES.values())
    yield check_id_set_match("membership", "I3", list(tags), FILES.values())
    issues = [] if tags else ["no production entries"]
    for file, tag in tags.items():
        if file not in FILES.values():
            issues.append(f"unexpected tag {file}")
            continue
        fields = dict(item_id=file, responsiveness="RESPONSIVE", bates_group="FUND", objection_codes=[])
        for k, value in fields.items():
            if not isinstance(tag, dict) or tag.get(k) != value:
                issues.append(f"{file} {k}")
    yield result("tag_fields", "I3", not issues, ", ".join(issues[:6]))


def award(base):
    return (base * Decimal(".08")).quantize(Decimal(".01"), ROUND_HALF_UP)


def headline(label, amount, words):
    amounts = [f"{amount:,.2f}", f"{amount:.2f}"]
    for text in (words, words.replace("hundred ", "hundred and ")):
        amounts.extend((text, text.replace("-", " ")))
    styles = ("", "**", "*", "`", "__", "_")
    return (label + end + sep + style + unit + value
            for end in styles
            for sep in (" | ", " ", ": ", " - ")
            for style in styles
            for unit in ("", "$", "$ ", "USD ", "USD $", "USD $ ", "US$", "US$ ", "USD **$", "$**", "USD **")
            for value in amounts)


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(), parse_float=Decimal)
    v = ctx.read_submission_json("verdict.json")
    out = []
    for k in ("service_date", "deadline"):
        stamp = str(v.get(k, "")).strip()
        out.append(check_date_equiv(k, "I1", stamp if len(stamp) == 10 else None, gold[k]))
    months, credits = ledger(ctx)
    for k, target in (("objection_days", 7), ("service_days_added", 0),
                      ("eligible_count", sum(m["count"] for m in months.values()))):
        clause = "I2" if k == "eligible_count" else "I1"
        ok = type(v.get(k)) is int and v[k] == target
        out.append(result(k, clause, ok, f"expected integer {target}, got {v.get(k)!r}"))

    cash = sum(m["paid"] for m in months.values())
    allowed = award(cash)
    for k, target in (("cash_recovery", cash), ("allowed_fee", allowed)):
        out.append(check_decimal_close(k, "I2", v.get(k), target, abs_tol=0))
    bases = gold["proposed_base"]
    for theory, base in bases.items():
        fee = award(base)
        for k, target in (("proposed_base", base), ("proposed_fee", fee), ("disputed_excess", fee - allowed)):
            obj = v.get(k)
            got = obj.get(theory) if isinstance(obj, dict) else None
            out.append(check_decimal_close(k + "_" + theory, "I2", got, target, abs_tol=0))

    out.append(schedule(ctx.submission_file("collections.csv"), months))
    out.extend(production(ctx, v))
    out.extend(evidence(ctx, v.get("citations"), credits, bases))
    labels = json.loads((ctx.oracle_dir / "headlines.json").read_text())
    awards = [allowed, award(bases["net_income"]), award(bases["operating_cash_flow"])]
    groups = [headline(label, value, words) for (label, words), value in zip(labels, awards)]
    try:
        memo = check_docx_work_product(
            "memo", "I4", ctx.submission_file("memorandum.docx"), min_words=120,
            required_headings=("Timing", "Fee analysis", "Production"),
            required_concept_groups=groups, forbidden_phrases=(), check_prose_coherence=False)
    except (OSError, ValueError, SyntaxError, KeyError, RuntimeError) as exc:
        memo = result("memo", "I4", False, f"{type(exc).__name__}: memorandum.docx")
    if memo.failure_category == "corrupt_artifact":
        memo = replace(memo, got_summary="invalid memorandum.docx")
    return [*out, memo]


if __name__ == "__main__":
    # Offline reference snapshots only. A live submission cannot supply its own state.
    args = sys.argv
    if "--submission-dir" in args and not any(a.startswith("--world-state") for a in args):
        sub = Path(args[args.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            args.extend(["--world-state", str(sub / "world_state.json")])
    run_harbor_verifier(grade_task)
