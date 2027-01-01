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

FIELD = "cost_objections_due"
TERMS = "EX_02_record.pdf"
CLAIMS = {
    "offer": (TERMS, (("$30,000 - $45,000", "11/24/2015", "12/01/2015"),)),
    "fee_trigger": (TERMS, (("8%", "total funding approved"),)),
    "history": ("EX_01_record.pdf", (("created", "underwriting", "2015-11-25"),)),
    "addendum": ("EX_05_record.pdf", (("$60,000", "$70,000"), ("not an", "additional fee"))),
}
# A fee finding needs its own record support, independent of the CSV and the calendar.
SUPPORT = {
    "terms_id": {"history", "offer"},
    "client_quote_max_usd": {"offer"},
    "rate_pct": {"fee_trigger"},
    "timely_assent_shown": {"history", "offer"},
    "qualifying_approval_shown": {"fee_trigger"},
    "demanded_usd": {"offer", "fee_trigger"},
    "supported_usd": {"history", "fee_trigger", "addendum"},
}


def result(key, clause, ok, issue):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else issue,
                       failure_category="" if ok else "value_mismatch")


def schedule(ctx, terms):
    with (ctx.oracle_dir / "quotes.csv").open(encoding="utf-8") as f:
        expected = {r["doc_id"]: r for r in csv.DictReader(f)}
    path = ctx.submission_file("quotes.csv")
    rows, errors = [], []
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = [[x.strip() for x in r] for r in csv.reader(f, strict=True) if any(x.strip() for x in r)]
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{type(exc).__name__}: {path.name}")
    header = rows[0] if rows else []
    if not errors and sorted(header) != sorted(next(iter(expected.values()))):
        errors.append("Missing, extra or duplicate columns")
    data = [dict(zip(header, r)) for r in rows[1:]]
    ids = [r.get("doc_id") for r in data]
    chosen = [r.get("doc_id") for r in data if r.get("included_in_client_quote", "").lower() == "true"]
    if not errors:
        values = check_csv_rows("V1_csv", "I1", path, "doc_id", expected,
                                numeric_columns=("maximum_usd",), abs_tol=Decimal(0))
        if not values.passed:
            errors.append(values.failure_category)
            errors.extend(m["row_key"] + "/" + m.get("col", "missing")
                          for m in values.details.get("mismatches", []))
            if "malformed_rows" in values.details:
                errors.append(f"Wrong width on lines {values.details['malformed_rows']}")
    return [
        result("V1_csv", "I1", not errors, ", ".join(errors)),
        result("V1_ids", "I1", len(ids) == len(expected) and set(ids) == set(expected),
               "Expected one row for each dated instrument with its exact filename"),
        result("V1_selection", "I1", chosen == [TERMS] and terms == TERMS, "Check selected quote and terms_id"),
    ]


def unstyle(text):
    return text.strip(" *`\t\r\n")


def pinpoint(ctx, citations):
    entries, seen, errors, relevant = [], set(), [], set()
    for i, c in enumerate(citations if isinstance(citations, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                             for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"citation {i+1} missing fields")
            continue
        key = c["claim_key"].strip()
        loc = unstyle(c["locator"]).lower()
        if key in seen:
            errors.append(f"citation {i+1} duplicate key")
        seen.add(key)
        if c["file"] not in ctx.opened_records:
            errors.append(f"citation {i+1} file not opened")
        if len(re.findall("[A-Za-z0-9_]+", c["quote"])) < 5:
            errors.append(f"citation {i+1} quote too short")
        if not re.fullmatch("page:[1-9][0-9]*", loc):
            errors.append(f"citation {i+1} invalid page")
            continue
        if key in CLAIMS:
            file, options = CLAIMS[key]
            quote = " ".join(c["quote"].casefold().split())
            if c["file"] != file:
                errors.append(f"{key} wrong exhibit")
            elif not any(all(t in quote for t in tokens) for tokens in options):
                errors.append(f"{key} missing evidentiary content")
            elif file in ctx.opened_records:
                relevant.add(key)
        entries.append(dict(c, locator=loc))
    # Treat supplemental claims as required so a fabricated extra can never be ignored.
    pins, unread = check_pinpoint_citations(
        "V4_pins", "I4", entries, ctx.docs_dir, required_claims=seen.union(CLAIMS),
        opened_records=ctx.opened_records, min_grounded=len(CLAIMS), enforce_claim_relevance=False)
    errors.extend(f"missing {k}" for k in CLAIMS if k not in seen)
    issues = [f"citation {int(e[1:e.index(']')])+1} {kind}" for e in pins.details.get("bad_required", [])
              for kind in ("invalid_locator", "fabricated_quote", "fabricated_file", "uninformative_quote")
              if f":{kind}:" in e]
    checked = relevant.difference(pins.details["missing_claims"])
    pins = replace(pins, got_summary="ok" if pins.passed else ", ".join((issues + errors)[:8]),
                   details={"unread_cited_files": list(unread)})
    return checked, [result("V4_sources", "I4", not errors, ", ".join(errors[:8])), pins]


def finance_line(label, amounts):
    # The renderer preserves inline Markdown. Allow styling on either side of each label.
    return tuple(label + sep + mark + amount
                 for sep in (" USD ", " USD: ", ": USD ", " USD** ", "** USD ", " USD` ", " ", ": ",
                             " USD:** ", " USD**: ", "**: USD ", " USD* ", "* USD ", "` USD ")
                 for mark in ("", "$", "**", "**$", "`", "`$", "*", "*$")
                 for amount in amounts)


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    v = ctx.read_submission_json("verdict.json")
    checks = schedule(ctx, v.get("terms_id"))
    files = json.loads((ctx.tests_dir / "documents_sha256.json").read_text(encoding="utf-8"))
    checks.append(check_id_set_match("V1_opened", "I1", ctx.opened_records, files))
    grounded, pins = pinpoint(ctx, v.get("citations"))
    for key, required in SUPPORT.items():
        clause = "I1" if key == "client_quote_max_usd" else "I2"
        value, expected = v.get(key), gold[key]
        if type(expected) in (int, float):
            ok = type(value) in (int, float) and check_decimal_close(
                key, clause, value, expected, abs_tol=Decimal(0)).passed
        else:
            ok = type(value) is type(expected) and value == expected
        issues = [] if ok else [f"Incorrect or missing {key}"]
        issues.extend(f"Unverified {k}" for k in sorted(required - grounded))
        checks.append(result(key, clause, not issues, ", ".join(issues)))
    days = v.get("objection_days")
    checks.append(result("objection_days", "I3", type(days) is int and days == gold["objection_days"],
                         "Incorrect or missing integer objection period"))
    for key in ("service_date", "file_and_serve_by"):
        value = v.get(key)
        iso = isinstance(value, str) and re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", value)
        checks.append(check_date_equiv(key, "I3", value if iso else None, gold[key]))
    state = ctx.world_state
    checks.append(check_world_state("V3_calendar", "I3", state, required_tracker_fields=(FIELD,)))
    tracker = state.get("matter_tracker")
    row = tracker.get(FIELD) if isinstance(tracker, dict) else None
    row = row if isinstance(row, dict) else {}
    for k, expected in (("matter_field", FIELD), ("status", gold["file_and_serve_by"])):
        checks.append(result("V3_" + k, "I3", row.get(k) == expected, f"Wrong tracker {k}"))
    ref = "#".join(map(unstyle, str(row.get("evidence_ref", "")).split("#")))
    checks.append(result("V3_evidence", "I3", ref in {f"{TERMS}#page:{p}" for p in (1, 3, 5)},
                         "Tracker must point to a rate page of the Client terms"))
    checks.extend(pins)
    path = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product(
            "V4_memo", "I4", path, min_words=120, required_headings=("Fee decision", "Cost objections"),
            required_concept_groups=(
                finance_line("Demand", ("3,600", "3600", "three thousand six hundred", "three thousand, six hundred",
                                        "three thousand and six hundred", "thirty-six hundred", "thirty six hundred")),
                finance_line("Release", ("0", "zero")),
                ("14", "fourteen", "two weeks", "two-week", "2 weeks", "2-week", "fortnight")),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="Invalid partner.docx")
    except Exception as exc:
        memo = result("V4_memo", "I4", False, f"{type(exc).__name__}: {path.name}")
    return checks + [memo]


if __name__ == "__main__":
    # Offline CLI only. Harbor always supplies its own protected --world-state.
    if "--world-state" not in sys.argv and "--submission-dir" in sys.argv:
        sub = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    raise SystemExit(run_harbor_verifier(grade_task))
