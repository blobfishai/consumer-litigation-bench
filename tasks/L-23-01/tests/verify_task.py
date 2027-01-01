import csv
import re
from dataclasses import replace
from datetime import date, datetime, timedelta
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, locate, run_harbor_verifier,
)

YEARS, DAYS = 3, 14  # 15 USC 57b(d) and E.D.N.C. Local Civil Rule 79.1
CUTOFF = date(2025 - YEARS, 3, 14)
COLUMNS = ["doc_id", "period_end", "core_usd", "minimum_usd", "maximum_usd", "pickup_by"]


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="mismatch" if errors else "")


def safe(check, path):
    if check.failure_category == "corrupt_artifact":
        return replace(check, got_summary=f"Unreadable: {path.name}", details={})
    return check


def statements(ctx):
    rows = {}
    for path in sorted(ctx.docs_dir.glob("*.xlsx")):
        labels = locate(path, "sheet:Cash Summary!A1:A25").splitlines()
        if labels[1] != "Entity-03A3":
            continue
        end = datetime.strptime(labels[2], "For the month ended %B %d, %Y").date()
        values = locate(path, "sheet:Cash Summary!B1:B25").splitlines()
        core = sum(Decimal(values[i]) for i in range(labels.index("Income") + 1, labels.index("Total Income"))
                   if not labels[i].startswith(("ERC-", "SGF -", "Sales")))
        # Rules 5(b)(2)(E), 6(a), 6(d). Washington's Birthday falls on Feb 16.
        pickup = date(2026, 2, {2022: 2, 2023: 6}[end.year]) + timedelta(days=DAYS)
        while pickup.weekday() >= 5 or pickup == date(2026, 2, 16):
            pickup += timedelta(days=1)
        rows[path.name] = dict(period_end=end.isoformat(), core_usd=core,
            minimum_usd=core if end.replace(day=1) >= CUTOFF else 0,
            maximum_usd=core if end >= CUTOFF else 0, pickup_by=pickup.isoformat())
    return rows


def schedule(path, rows):
    ids, errors = [], []
    try:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.reader(fh, strict=True)
            if next(reader) != COLUMNS:
                errors.append("header names or order")
            for n, row in enumerate(reader, 2):
                if not any(v.strip() for v in row):
                    continue
                if len(row) != len(COLUMNS):
                    errors.append(f"record {n}: {len(row)} fields")
                ids.append(row[0].strip())
        if sorted(ids) != sorted(rows):
            errors.append("duplicate or incorrect doc_id")
    except (OSError, csv.Error, ValueError, StopIteration) as exc:
        errors.append(f"{type(exc).__name__}: {path.name}")
    yield check_id_set_match("inventory", "I1", ids, rows.keys())
    yield result("csv_structure", "I1", errors)
    for key, clause, fields in (("C1", "I1", COLUMNS[1:3]), ("bounds", "I2", COLUMNS[3:5]),
                                ("C3", "I3", COLUMNS[5:])):
        expected = {k: {f: row[f] for f in fields} for k, row in rows.items()}
        check = check_csv_rows(key, clause, path, "doc_id", expected, abs_tol=0)
        bad = [m["row_key"] + "/" + m.get("col", "missing") for m in check.details.get("mismatches", ())]
        yield replace(check, got_summary=", ".join(bad)) if bad else safe(check, path)


def production(state, ids):
    tags = state.get("production_tags")
    tags = tags if isinstance(tags, dict) else {}
    yield check_world_state("C4", "I4", dict(state, production_tags=tags), required_production_tag_ids=ids)
    errors = [f"extra tag {k}" for k in tags.keys() - ids]
    for name in sorted(ids):
        item = tags.get(name)
        if not isinstance(item, dict):
            errors.append(f"{name}/missing tag")
            continue
        for field, expected in dict(item_id=name, responsiveness="RESPONSIVE",
                                    bates_group="PRODUCE", objection_codes=[]).items():
            value = item.get(field)
            if field in ("responsiveness", "bates_group"):
                value = str(value).strip().upper()
            if value != expected:
                errors.append(f"{name}/{field}")
    errors.extend(k for k in ("privilege_log", "litigation_holds", "matter_tracker") if state.get(k))
    yield result("dispositions", "I4", errors)


def citations(ctx, raw, rows):
    files = {p.name: p for p in ctx.docs_dir.glob("*.xlsx")}
    entries, errors, seen, required = [], [], set(), set(rows)
    fields = ("claim_key", "file", "locator", "quote")
    if not isinstance(raw, list) or len(raw) > 80:
        raw = []
        errors.append("expected citations array of at most 80")
    for i, c in enumerate(raw):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) for k in fields):
            errors.append(f"malformed citation {i}")
            continue
        key, name, loc, q = (c[k].strip() for k in fields)
        if not key or key in seen:
            errors.append(f"empty or duplicate claim {i}")
        seen.add(key)
        while len(loc) > 1 and loc[0] in "*`" and loc[0] == loc[-1]:
            loc = loc[1:-1]
        cell = re.fullmatch("sheet:(?:Cash Summary|'Cash Summary')!([$]?[A-Za-z]{1,3}[$]?[1-9][0-9]{0,6})", loc)
        if name not in files or not cell:
            errors.append(f"citation {i} invalid file or locator")
            continue
        loc = "sheet:Cash Summary!" + cell[1].upper().replace("$", "")
        span = locate(files[name], loc)
        if not q or f" {q} " not in f" {span} " or (len(q.split()) < 5 and (key in rows or q != span)):
            errors.append(f"citation {i} ungrounded quote")
            continue
        if key in rows:
            end = date.fromisoformat(rows[key]["period_end"])
            tokens = end.strftime("%B %d, %Y").casefold().split()
            if key != name or not all(t in q.casefold().split() for t in tokens):
                errors.append(f"citation {i} wrong statement or date")
        elif len(q.split()) >= 5:
            required.add(key)
        entries.append(dict(claim_key=key, file=name, locator=loc, quote=q))
    errors.extend(f"missing citation {k}" for k in sorted(rows.keys() - seen))
    check, _ = check_pinpoint_citations("C5", "I5", entries, ctx.docs_dir, required_claims=required,
        opened_records=ctx.opened_records, enforce_claim_relevance=False, min_grounded=len(rows))
    yield check
    yield result("source_alignment", "I5", errors)


def amount_terms(label, total, words):
    forms = [words]
    for a, b in (("hundred ", "hundred and "), ("thousand seventy", "thousand and seventy"),
                 ("million ", "million, "), ("thousand ", "thousand, "), ("-", " ")):
        forms += [s.replace(a, b) for s in forms if a in s]
    marks = ("", "**", "*", "`")
    return [f"{label}{left} | {right}{unit}{n}" for n in [str(total), f"{total:,.2f}", *forms]
            for unit in ("", "$", "$ ", "USD", "USD ", "US$", "US$ ", "USD $", "USD $ ")
            for left in marks for right in marks]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    # Only repository examples use saved state.
    sub, tests = ctx.submission_dir, ctx.tests_dir
    if not ctx.world_state and (sub == tests.parent / "solution" or sub.parent == tests / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))
    rows = statements(ctx)
    v = ctx.read_submission_json("verdict.json")
    checks = list(schedule(ctx.submission_file("exhibits.csv"), rows))
    for k, clause, expected in (("limitations_years", "I2", YEARS), ("retrieval_days", "I3", DAYS),
                                ("attachments_privileged", "I4", False)):
        got = v.get(k)
        ok = type(got) is type(expected) and got == expected
        checks.append(result(k, clause, [] if ok else [f"{k}={got!r}"]))
    cutoff = v.get("cutoff_date")
    day = check_date_equiv("C2", "I2", cutoff, CUTOFF.isoformat())
    if day.passed and str(cutoff).strip() != CUTOFF.isoformat():
        day = result("C2", "I2", ["cutoff_date must be a single ISO date"])
    checks.append(day)
    checks.extend(production(ctx.world_state, rows.keys()))
    checks.extend(citations(ctx, v.get("citations"), rows))
    core, low, high = (sum(r[k] for r in rows.values()) for k in COLUMNS[2:5])
    unresolved = sum(r["core_usd"] for r in rows.values() if r["minimum_usd"] != r["maximum_usd"])
    for k, clause, total in (("admitted_core_usd", "I1", core), ("minimum_usd", "I2", low),
                             ("maximum_usd", "I2", high), ("amount_unresolved_usd", "I6", unresolved)):
        checks.append(check_decimal_close(k, clause, v.get(k), total, abs_tol=0))
    groups = [
        amount_terms("Minimum", low, "seven million nine hundred thirty-five thousand seventy dollars and fifty-two cents"),
        amount_terms("Maximum", high, "eight million seven hundred forty-six thousand six hundred twenty-two dollars and forty-four cents"),
        amount_terms("Unresolved", unresolved, "eight hundred eleven thousand five hundred fifty-one dollars and ninety-two cents"),
    ]
    path = ctx.submission_file("memorandum.docx")
    try:
        doc = check_docx_work_product("C6", "I6", path, min_words=120, require_table=True,
            required_headings=("Exposure", "Exhibit Handling"), required_concept_groups=groups, forbidden_phrases=())
    except Exception as exc:
        doc = result("C6", "I6", [f"{type(exc).__name__}: {path.name}"])
    return checks + [safe(doc, path)]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
