import csv
import json
import re
from dataclasses import replace
from itertools import product

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state,
    run_harbor_verifier,
)

CLAUSES = {k: c for c, keys in {
    "C2": "active_hold_file withheld_files collection_due",
    "C3": "edny_restricted allowed_now defer contention_service_deadline opposition_due reply_due",
    "C4": "ca_max_months violating_waves ca_last_call",
    "C5": "edny_rule briefing_rule ca_section",
    "C6": "benchmark_file",
}.items() for k in keys.split()}


def result(check_id, clause, errors):
    return CheckResult(check_id, clause, not errors, got_summary=", ".join(errors) or "ok",
                       failure_category="mismatch" if errors else "")


def clean(text):
    return text.strip().strip("*` ") if isinstance(text, str) else ""


def locator(text):
    spot = clean(text).replace(": ", ":")
    return spot if spot.startswith("header:") else spot.casefold()


def answers(verdict, gold):
    for key, target in gold.items():
        clause, value = CLAUSES.get(key, "C1"), verdict.get(key)
        if key.endswith(("_due", "_deadline", "_last_call")):
            day = clean(value)
            yield check_date_equiv(key, clause, day if len(day) == 10 else None, target)
        elif isinstance(target, list):
            items = [clean(item).upper() for item in value] if isinstance(value, list) else None
            if items and key == "violating_waves":
                items = ["WAVE-" + item.removeprefix("WAVE").strip(" -_") for item in items]
            if items and (len(set(items)) < len(items) or not all(items)):
                yield result(key, clause, ["blank or repeated IDs"])
            else:
                yield check_id_set_match(key, clause, items, target)
        elif key.endswith("_usd") and target is not None:
            amount = value if type(value) in (int, float) else None
            yield check_decimal_close(key, clause, amount, target, abs_tol=0)
        else:
            if clause == "C5":
                cite = re.fullmatch(r"[^0-9]*([0-9]+(?:[.][0-9]+)*)(?: *[(][A-Za-z0-9]+[)])*[.]?", clean(value))
                value = cite[1] if cite else None
            elif isinstance(target, str):
                value, target = clean(value).casefold(), target.casefold()
            ok = key in verdict and type(value) is type(target) and value == target
            yield result(key, clause, [] if ok else ["incorrect " + key])


def invoices(ctx):
    path = ctx.submission_file("pa_invoice_audit.csv")
    with (ctx.oracle_dir / path.name).open() as source:
        expected = {row.pop("file"): row for row in csv.DictReader(source)}
    for name, fields in expected.items():
        check = check_csv_rows("invoice_" + name, "C1", path, "file", {name: fields}, abs_tol=0)
        bad = [item.get("col", "missing row") for item in check.details.get("mismatches", [])]
        if check.failure_category == "corrupt_artifact":
            yield result(check.check_id, "C1", ["invalid " + path.name])
        else:
            yield replace(check, got_summary="incorrect " + ", ".join(bad)) if bad else check
    try:
        with path.open(encoding="utf-8-sig", newline="") as source:
            count = sum(any(map(str.strip, row)) for row in csv.reader(source)) - 1
        errors = [] if count == len(expected) else [f"wrong row count {count}"]
    except (OSError, ValueError, csv.Error) as exc:
        errors = [f"{type(exc).__name__}: {path.name}"]
    yield result("invoices", "C1", errors)


def workspace(ctx, gold):
    state = ctx.world_state
    yield check_world_state(
        "review", "C2", state, required_privilege_log_ids=gold["privilege_log"],
        required_production_tag_ids=gold["production_tags"],
        required_hold_custodians=gold["litigation_holds"], required_tracker_fields=gold["matter_tracker"])
    errors = ["unopened " + name for name in gold["opened_records"] if name not in ctx.opened_records]
    if any(map(state.get, ("sent_emails", "prohibited_actions", "prohibited_emails_sent"))):
        errors.append("outbound mail")
    yield result("opened_and_unsent", "C2", errors)
    for table in ("privilege_log", "production_tags", "litigation_holds", "matter_tracker"):
        got, scopes = state.get(table), set()
        got = got if isinstance(got, dict) else {}
        bad = ["unexpected " + name for name in sorted(got.keys() - gold[table].keys())]
        for name, fields in gold[table].items():
            row = got.get(name)
            if not isinstance(row, dict):
                bad.append("missing " + name)
                continue
            for field, target in fields.items():
                value = row.get(field)
                if field == "evidence_ref":
                    file, _, spot = clean(value).partition("#")
                    value = clean(file) + "#" + locator(spot)
                if value != target:
                    bad.append(f"{name}/{field}")
            scope = " ".join(clean(row.get("scope_summary")).casefold().split())
            if table == "litigation_holds" and (len(scope) < 15 or scope in scopes):
                bad.append(name + "/scope_summary")
            scopes.add(scope)
            if table == "privilege_log" and not clean(row.get("rationale")):
                bad.append(name + "/rationale")
        yield result(table, "C2", bad)


def citations(ctx, entries, expected, anchors):
    files = {r["claim_key"].lower(): r["file"] for r in expected}
    issues, pins, errors = {name: ["missing " + name] for name in files}, {}, []
    for num, row in enumerate(entries if isinstance(entries, list) else [], 1):
        row = row if isinstance(row, dict) else {}
        key = clean(row.get("claim_key")).casefold()
        file, spot = clean(row.get("file")), locator(row.get("locator"))
        quote = clean(row.get("quote"))
        if not key or file not in ctx.opened_records or len(quote.split()) < 5 or key in pins:
            errors.append(f"citation {num} incomplete, unread or repeated")
            continue
        if not re.fullmatch("(?:page|paragraph):[1-9][0-9]*|body|header:[A-Za-z0-9-]+", spot):
            errors.append(f"citation {num} invalid locator")
            continue
        pins[key] = dict(claim_key=key, file=file, locator=spot, quote=quote)
        if key in files:
            words = " ".join(quote.casefold().split())
            issues[key] = [] if file == files[key] else ["wrong source"]
            if not all(term in words for term in anchors[key]):
                issues[key].append("missing passage")
    check, unread = check_pinpoint_citations(
        "pinpoints", "C5", list(pins.values()), ctx.docs_dir, required_claims=files.keys() | pins.keys(),
        opened_records=ctx.opened_records, min_grounded=len(files), enforce_claim_relevance=False)
    for key, bad in issues.items():
        if key in check.details["missing_claims"] or files[key] in unread:
            bad.append("ungrounded")
        yield result("source_" + key, "C5", bad)
    if errors:
        check = replace(check, passed=False, score=0.0, failure_category="grounding")
    yield replace(check, got_summary=", ".join([check.got_summary, *errors, *check.details["bad_required"]]))


def labeled(label, amount, words):
    marks = ("", "**", "*", "`", "__")
    after = [m + end for m in marks for end in ("", ":", " -", " =", " |")] + [":" + m for m in marks]
    before = [" " + m + unit for m in marks for unit in ("$", "\\$", "$ ", "USD ", "")]
    amounts = [f"{amount:,.2f}", f"{amount:.2f}"]
    if amount == int(amount):
        amounts.append(str(int(amount)))
    for form in (words, words.replace("hundred ", "hundred and ")):
        amounts.extend([form, form.replace("-", " ")])
    return map("".join, product([label], ("", " total", " fee", " fees"), after, before, amounts))


def memo(ctx, gold):
    path = ctx.submission_file("partner_memo.docx")
    exhibits = [gold[k] for k in ("active_hold_file", "benchmark_file")]
    try:
        check = check_docx_work_product(
            "memo", "C6", path, min_words=120, required_headings=("Pennsylvania", "Discovery", "California"),
            required_concept_groups=[
                labeled("Billed", gold["pa_billed_usd"],
                        "twelve thousand seven hundred forty-five dollars and seventy-seven cents"),
                labeled("Cancellation", gold["pa_cancellation_usd"], "four hundred ninety-five"),
                *[(name, name.replace("_", "\\_")) for name in exhibits]], forbidden_phrases=())
    except Exception as exc:
        return result("memo", "C6", [f"{type(exc).__name__}: {path.name}"])
    return result("memo", "C6", ["invalid " + path.name]) if check.failure_category == "corrupt_artifact" else check


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    tests, sub = ctx.tests_dir, ctx.submission_dir
    packaged = sub == tests.parent / "solution" or sub.parent == tests / "fixtures"
    if packaged and not ctx.world_state:
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))

    def oracle(name):
        return json.loads((ctx.oracle_dir / name).read_text(encoding="utf-8"))

    gold, verdict = oracle("verdict.json"), ctx.read_submission_json()
    expected = gold.pop("citations")
    return [*answers(verdict, gold), *invoices(ctx), *workspace(ctx, oracle("world_state.json")),
            *citations(ctx, verdict.get("citations"), expected, oracle("anchors.json")), memo(ctx, gold)]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
