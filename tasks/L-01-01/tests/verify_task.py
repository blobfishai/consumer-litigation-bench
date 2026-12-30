"""Binary Harbor grading for the initial discovery and billing review."""
import csv
import json
import re
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)


def result(key, clause, ok, reason):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else reason,
                       failure_category="" if ok else "value_mismatch")


def values(actual, gold):
    for key, expected in gold.items():
        if key == "citations":
            continue
        if key in ("object_now", "local_subject_limit_applies"):
            clause = "ic1"
        elif key.startswith("workflow_"):
            clause = "ic2"
        elif key in ("responsive_count", "contact_pii_files"):
            clause = "ic4"
        else:
            clause = "ic3"
        got = actual.get(key)
        if key.endswith(("_usd", "_pct")):
            number = got if type(got) in (float, int) else None
            yield check_decimal_close(key, clause, number, expected, abs_tol=Decimal("0.01"))
        elif isinstance(expected, list):
            valid = (isinstance(got, list) and len(got) == len(expected)
                     and all(type(x) is type(expected[0]) for x in got))
            yield check_id_set_match(key, clause, got if valid else None, expected)
        else:
            if isinstance(got, str):
                got = got.strip().upper()
            ok = type(got) is type(expected) and got == expected
            yield result(key, clause, ok, f"{key} missing or incorrect, expected {expected}")


def schedule(ctx, checks, clause, name, key):
    with (ctx.oracle_dir / name).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        expected = {row.pop(key): row for row in reader}
    path = ctx.submission_file(name)
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [r for r in csv.reader(stream) if any(c.strip() for c in r)]
        header = [h.strip() for h in rows[0]] if rows else []
        if sorted(header) != sorted(fields) or len(rows) != len(expected) + 1:
            checks.append(result(key, clause, False, f"{name} headers or row count"))
        else:
            check = check_csv_rows(key, clause, path, key, expected)
            if not check.passed:
                diff = check.details.get("mismatches", [])
                issues = [d["row_key"] + "/" + d.get("col", "missing") for d in diff]
                check = result(key, clause, False, f"{check.failure_category} {issues}")
            checks.append(check)
    except (OSError, UnicodeError, csv.Error) as exc:
        checks.append(result(key, clause, False, f"{type(exc).__name__}: {path.name}"))
    return expected


def production(state, opened, rows):
    tags = state.get("production_tags") or {}
    if not isinstance(tags, dict):
        tags = {}
    yield check_world_state("tags", "ic4", dict(state, production_tags=tags),
                            required_production_tag_ids=rows)
    yield result("inventory", "ic4", set(tags) == set(rows) and set(rows) <= opened,
                 f"unopened={sorted(set(rows)-opened)}, unexpected tags={len(set(tags)-set(rows))}")
    for i, (file, row) in enumerate(rows.items()):
        tag = tags.get(file)
        tag = tag if isinstance(tag, dict) else {}
        wrong = [k for k in ("responsiveness", "bates_group") if tag.get(k) != row[k]]
        if tag.get("item_id") != file:
            wrong.append("item_id")
        codes = tag.get("objection_codes")
        options = [[]]
        if row["contact_pii"] == "Y":
            options = [["CONFIDENTIAL", "PII"], ["PII", "CONFIDENTIAL"]]
        elif row["responsiveness"] == "RESPONSIVE":
            options.append(["CONFIDENTIAL"])
        if codes not in options:
            wrong.append("objection_codes")
        yield result(f"tag_{i}", "ic4", not wrong, f"{file} incorrect {wrong}")


ANCHORS = {
    "repair_sales": ("not sell", "credit", "repair"),
    "repair_payment": ("payment", "directly", "vip4u"),
    "inquiry_entry": ("inquiries", "8", "months"),
    "vc_quota": ("90%", "4 weeks"),
    "package_conversion": ("monitoring", "package", "conversion"),
    "volume_basis": ("verification", "call", "paid"),
}


def citations(ctx, submitted, expected, opened):
    sources = {c["claim_key"]: c["file"] for c in expected}
    clean, seen, errors = [], set(), []
    for i, c in enumerate(submitted if isinstance(submitted, list) else []):
        c = c if isinstance(c, dict) else {}
        names = [c[k] for k in ("file", "rel_path", "doc_id") if k in c]
        file = names[0] if names else None
        key, loc, quote = (c.get(k) for k in ("claim_key", "locator", "quote"))
        if not all(isinstance(v, str) and v.strip() for v in (key, file, loc, quote)):
            errors.append(f"{i} incomplete")
            continue
        key, loc = key.strip(), loc.strip().strip("*`").strip()
        if key in seen or any(n != file for n in names):
            errors.append(f"{i} duplicate key or inconsistent file")
        seen.add(key)
        if file not in opened:
            errors.append(f"{i} unknown or unopened file")
            if "/" in file or "\\" in file:
                continue
        if not re.fullmatch(r"(?:paragraph|page):[1-9][0-9]*|sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]*", loc):
            errors.append(f"{i} invalid locator")
            continue
        if key in sources:
            words = " ".join(quote.casefold().split())
            if file != sources[key] or not all(t in words for t in ANCHORS[key]):
                errors.append(f"{key} wrong source or incomplete support")
        clean.append(dict(claim_key=key, file=file, locator=loc, quote=quote))
    if sources.keys() - seen:
        errors.append(f"missing {sorted(sources.keys() - seen)}")
    yield result("claim_support", "ic5", not errors, ", ".join(errors))
    check, _ = check_pinpoint_citations(
        "grounding", "ic5", clean, ctx.docs_dir, required_claims=seen | sources.keys(),
        opened_records=opened, min_grounded=len(sources), enforce_claim_relevance=False)
    yield check


def count_labels(numbers, labels):
    # The renderer preserves inline Markdown around numbers and labels.
    return tuple(form for n in numbers for label in labels for mark in ("", "*", "**", "`")
                 for form in (f"{n}{mark} {label}", f"{n} {mark}{label}",
                              f"{n}{mark} {mark}{label}", f"{label}: {mark}{n}"))


def grade_task(ctx: VerifierContext):
    data = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    checks = list(values(data, gold))
    schedule(ctx, checks, "ic1", "interrogatory_objections.csv", "rog")
    rows = schedule(ctx, checks, "ic4", "rfp_responsiveness_schedule.csv", "file")
    state, opened = ctx.world_state, ctx.opened_records
    # Only bundled offline examples carry snapshots. Live tags always come from the server.
    if not state and (ctx.submission_dir == ctx.tests_dir.parent / "solution"
                      or ctx.submission_dir.parent == ctx.tests_dir / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(state.get("opened_records", []))
    checks.extend(production(state, opened, rows))
    checks.extend(citations(ctx, data.get("citations"), gold["citations"], opened))
    path = ctx.submission_file("memorandum.docx")
    try:
        memo = check_docx_work_product(
            "memorandum", "ic5", path, min_words=120,
            required_headings=("Discovery", "Billing", "Credit repair"),
            required_concept_groups=(
                count_labels(("8", "eight"), ("responsive",)),
                count_labels(("2", "two"), ("nonresponsive", "non-responsive", "non responsive")),
                ("Calculator",), ("VIP4U", "VIP 4 U")),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("memorandum", "ic5", False, "corrupt memorandum.docx")
    except Exception as exc:
        memo = result("memorandum", "ic5", False, f"{type(exc).__name__}: {path.name}")
    return checks + [memo]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
