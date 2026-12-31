"""Grade each motion's calendar and release decision, and each offered product."""
import csv
import json
import re

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, run_harbor_verifier,
)


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="mismatch" if errors else "")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def verdict_check(key, value, expected):
    clause = {"certifiable_hearing_count": "I2", "affected_issuer_count": "I3",
              "unsupported_count": "I3"}.get(key, "I1")
    if isinstance(expected, list):
        if isinstance(value, list) and len(value) == len(expected) and all(isinstance(s, str) for s in value):
            aliases = {"phone": "telephone", "the_court": "court", "other_parties": "all_other_parties",
                       "all_the_other_parties": "all_other_parties", "in-person": "in_person"}
            terms = ["_".join(s.casefold().split()).removeprefix("by_") for s in value]
            match = check_id_set_match(key, clause, [aliases.get(t, t) for t in terms], expected)
            return result(key, clause, [] if match.passed else [f"incorrect {key} set"])
        return result(key, clause, ["missing or incorrect notice set size/type"])
    if type(value) is not type(expected):
        return result(key, clause, [f"{key} requires {type(expected).__name__}"])
    return result(key, clause, [] if value == expected else [f"incorrect {key}"])


def calendar_errors(path, expected):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = [s.strip() for s in next(reader, [])]
        if sorted(header) != sorted(next(iter(expected.values()))):
            return ["missing, extra or duplicate columns"]
        rows = [r for r in reader if any(c.strip() for c in r)]
    if len(rows) != len(expected):
        return [f"incorrect hearing count {len(rows)}"]
    for i, row in enumerate(rows, 1):
        if len(row) != len(header) or any(not row[header.index(k)].strip().isdecimal()
                                         for k in ("due", "unfinished")):
            return [f"invalid width or counts at entry {i}"]
    if {r[header.index("hearing_date")].strip() for r in rows} != set(expected):
        return ["missing, duplicate or unexpected setting"]
    return []


def hearings(ctx):
    with (ctx.oracle_dir / "hearings.csv").open(encoding="utf-8") as stream:
        expected = {r["hearing_date"]: r for r in csv.DictReader(stream)}
    path = ctx.submission_file("hearings.csv")
    try:
        errors = calendar_errors(path, expected)
    except (OSError, ValueError, csv.Error) as exc:
        errors = [f"{type(exc).__name__}: {path.name}"]
    yield result("hearings", "I2", errors)
    for day, row in expected.items():
        for topic, columns in (("calendar", ("publication_deadline", "notice_deadline")),
                               ("release", ("due", "unfinished", "can_certify"))):
            key = f"{topic}_{day}"
            if errors:
                yield result(key, "I2", errors)
                continue
            report = check_csv_rows(key, "I2", path, "hearing_date", {day: {k: row[k] for k in columns}},
                                    numeric_columns=("due", "unfinished"), abs_tol=0)
            bad = [m.get("col", "missing setting") for m in report.details.get("mismatches", [])]
            yield result(key, "I2", [] if report.passed else bad or [report.failure_category])


def label(value):
    return re.sub(r"[\s‐‑‒–—−-]+", "", value.casefold())


def products(rows):
    index, errors = {}, []
    if not isinstance(rows, list) or len(rows) > 80:
        return {}, ["expected a product array of at most 80 rows"]
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) for k in ("issuer", "product")):
            errors.append(f"entry {i} missing issuer or product")
            continue
        key = label(row["issuer"]), label(row["product"])
        months, sources = row.get("apr_months"), row.get("source_files")
        if type(months) is not int:
            errors.append(f"entry {i} needs integer months")
        if not isinstance(sources, list) or not all(isinstance(s, str) for s in sources):
            errors.append(f"entry {i} invalid sources")
            continue
        if key in index:
            errors.append(f"entry {i} duplicate issuer/product")
        index[key] = months, sorted(sources)
    return index, errors


def exceptions(ctx):
    expected, _ = products(read(ctx.oracle_dir / "exceptions.json"))
    path = ctx.submission_file("exceptions.json")
    try:
        actual, errors = products(read(path))
    except (OSError, ValueError, RecursionError) as exc:
        actual, errors = {}, [f"{type(exc).__name__}: {path.name}"]
    if actual.keys() != expected.keys():
        errors.append("missing or unexpected issuer/product")
    yield result("exceptions", "I3", errors)
    for key, (months, sources) in expected.items():
        bad = []
        if key not in actual:
            bad.append("missing issuer/product")
        else:
            if type(actual[key][0]) is not int or actual[key][0] != months:
                bad.append("apr_months")
            if actual[key][1] != sources:
                bad.append("source_files")
        yield result("offer_" + key[1].replace("+", "_plus"), "I3", bad)


# Bound ranges to the table headers and last data row, excluding empty formatting.
BOUNDS = {"EX_02_workbook.xlsx": ("F", 16), "232004ce_EX_02_workbook.xlsx": ("G", 20),
          "d244e4e9_EX_02_workbook.xlsx": ("I", 2)}


def valid_locator(file, loc):
    if file.endswith(".docx"):
        return bool(re.fullmatch(r"paragraph:[1-9][0-9]{0,2}", loc))
    match = re.fullmatch(r"sheet:[^!]+!([A-I])([1-9][0-9]?)(?::([A-I])([1-9][0-9]?))?", loc)
    if not match or file not in BOUNDS:
        return False
    first, row, end, last = match.groups()
    col, limit = BOUNDS[file]
    return first <= (end or first) <= col and int(row) <= limit and (last or row) == row


def evidence(ctx, citations, gold):
    files = {c["claim_key"]: c["file"] for c in gold}
    anchors = read(ctx.oracle_dir / "evidence.json")
    seen, clean, errors = set(), [], []
    for i, c in enumerate(citations if isinstance(citations, list) else [], 1):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                              for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"citation {i} incomplete")
            continue
        key, file = c["claim_key"].strip().casefold(), c["file"]
        loc = c["locator"].strip().strip("*`").strip()
        if key in seen or file not in files.values() or files.get(key, file) != file:
            errors.append(f"citation {i} duplicate key or wrong exhibit")
            continue
        if not valid_locator(file, loc):
            errors.append(f"citation {i} invalid locator")
            continue
        seen.add(key)
        quote = " ".join(c["quote"].casefold().split())
        if not all(t in quote for t in anchors.get(key, [])):
            errors.append(f"citation {i} lacks requested passage")
        clean.append(dict(c, claim_key=key, locator=loc))
    errors.extend(f"missing {k}" for k in sorted(files.keys() - seen))
    # Include supplemental claims so the SDK verifies every excerpt.
    grounded, unread = check_pinpoint_citations(
        "pinpoints", "I4", clean, ctx.docs_dir, required_claims=seen.union(files),
        opened_records=ctx.opened_records if ctx.world_state else None,
        enforce_claim_relevance=False, min_grounded=len(files))
    if unread:
        errors.append("unopened exhibits")
    return [result("evidence_scope", "I4", errors), grounded]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = read(ctx.oracle_dir / "verdict.json")
    verdict = ctx.read_submission_json("verdict.json")
    checks = [verdict_check(k, verdict.get(k), v) for k, v in gold.items() if k != "citations"]
    checks.extend(hearings(ctx))
    checks.extend(exceptions(ctx))
    checks.extend(evidence(ctx, verdict.get("citations"), gold["citations"]))
    memo = check_docx_work_product(
        "partner", "I4", ctx.submission_file("partner.docx"), min_words=120,
        required_headings=("Release Decision", "Motion Protocol"),
        required_concept_groups=(
            tuple(n + gap + unit for n in ("19", "nineteen") for gap in (" ", "** ", " **", "* ", " *", "` ", " `")
                  for unit in ("cards", "offered cards", "unsupported cards", "inventory cards")),
            tuple(n + gap + unit for n in ("6", "six") for gap in (" ", "** ", " **", "* ", " *", "` ", " `")
                  for unit in ("tasks", "VC tasks", "unfinished tasks", "unfinished VC tasks",
                               "open tasks", "open VC tasks", "outstanding tasks", "outstanding VC tasks")),
            ("3.1308", "three point one three zero eight")),
        forbidden_phrases=())
    if memo.failure_category == "corrupt_artifact":
        memo = result("partner", "I4", ["invalid partner.docx"])
    return checks + [memo]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
