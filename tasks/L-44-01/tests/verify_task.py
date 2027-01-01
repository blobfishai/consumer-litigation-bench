"""Sales supervision and motion readiness, L-44-01."""
import csv
import json
import re
from dataclasses import replace
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    run_harbor_verifier,
)


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors) or "matched",
                       failure_category="value_mismatch" if errors else "")


def norm(value):
    return " ".join(value.casefold().split()) if isinstance(value, str) else ""


def objects(value):
    return value if isinstance(value, list) and all(isinstance(x, dict) for x in value) else []


def authority(value):
    text = norm(value).strip("*` .")
    text = re.sub(r"^(?:cal(?:ifornia)?[.]? )?(?:ccp|civ[.]? proc[.]? code|"
                  r"code civ[.]? proc[.]?|code of civil procedure) *", "", text)
    return re.sub(r"§|section|subd(?:ivision)?[.]?|[ ,]", "", text)


def subject(value):
    name = norm(value).replace("_", " ").replace("c.s.r.", "csr").strip("*` .")
    if name in ("issues", "discovery issues", "each issue", "each issue presented by the motion"):
        return "issues"
    if re.fullmatch(r"(?:(?:the )?(?:retention of |retaining ))?(?:a )?"
                    r"(?:certified shorthand reporter(?: [(]csr[)])?|csr)(?: retention)?"
                    r"(?: (?:to report|for) (?:the )?(?:motion )?hearing(?: on the motion)?)?", name):
        return "certified shorthand reporter"
    return name


def unique_ids(value, expected):
    return value if isinstance(value, list) and len(value) == len(expected) else None


def declarations(verdict, gold):
    rows = objects(verdict.get("declaration_subjects"))
    by_name = {subject(row.get("subject")): row for row in rows}
    errors = [key for key in ("good_cause_authority", "declaration_authority")
              if authority(verdict.get(key)) != gold[key]]
    if len(rows) != len(gold["declaration_subjects"]):
        errors.append("mandatory subject count")
    for expected in gold["declaration_subjects"]:
        name = subject(expected["subject"])
        row = by_name.get(name)
        if row is None:
            errors.append("missing " + name)
            continue
        if authority(row.get("authority")) != expected["authority"]:
            errors.append(name + " authority")
        scope = unique_ids(row.get("scope"), expected["scope"])
        if not check_id_set_match("coverage", "I4", scope, expected["scope"]).passed:
            errors.append(name + " scope")
        for key in ("must_show_attempt", "conferred"):
            if row.get(key, "missing") is not expected[key]:
                errors.append(name + " " + key)
    return result("C4", "I4", errors)


def schedule(ctx):
    path = ctx.submission_file("activity.csv")
    with (ctx.oracle_dir / "activity.csv").open(encoding="utf-8") as src:
        expected = {row.pop("date"): row for row in csv.DictReader(src)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as src:
            rows = [[s.strip() for s in r] for r in csv.reader(src) if any(s.strip() for s in r)]
        if not rows or rows[0] != ["date", "attempts", "pitches", "signings"]:
            return result("C2", "I2", ["activity.csv header"])
        if sorted(r[0] for r in rows[1:]) != sorted(expected):
            return result("C2", "I2", ["missing, extra or repeated reporting dates"])
        check = check_csv_rows("C2", "I2", path, "date", expected, abs_tol=Decimal(0))
        misses = [m["row_key"] + " " + m.get("col", "missing") for m in check.details.get("mismatches", [])]
        return replace(check, got_summary="incorrect cells " + ", ".join(misses)) if misses else check
    except (OSError, UnicodeError, csv.Error) as exc:
        return result("C2", "I2", [f"{type(exc).__name__}: {path.name}"])


def locator(value, limits):
    loc = value.replace("*", "").replace("`", "").strip().casefold()
    if not limits:
        return loc if re.fullmatch("paragraph:[1-9][0-9]*", loc) else ""
    sheet, _, area = loc.removeprefix("sheet:").partition("!")
    sheet = next((s for s in limits if norm(s) == norm(sheet.strip("'"))), "")
    if not sheet:
        return ""
    cols, rows = limits[sheet]
    area = area.strip().upper()
    for point in area.split(":"):
        cell = re.fullmatch("[$]?([A-Z])[$]?([1-9][0-9]{0,6})", point)
        if not cell or ord(cell[1]) - 64 > cols or int(cell[2]) > rows:
            return ""
    return f"sheet:{sheet}!{area.replace('$', '')}"


def evidence(ctx, verdict, gold):
    limits = json.loads((ctx.oracle_dir / "sheet_limits.json").read_text())
    files = {r["file"] for r in gold["brief_exhibits"]}
    pins = {p["claim_key"]: p for p in gold["citations"]}
    terms = {"follow_up": ("follow up", "48 hours"), "noncontact": ("reach client", "72 hours"),
             "activity": ("redistro attempts 2 1", "redistro pitched 2 1", "redistro signed 2 0"),
             "staffing": tuple(norm(pins["staffing"]["quote"]).split())}
    citations, seen, errors = [], set(), []
    for i, raw in enumerate(objects(verdict.get("citations"))):
        if not all(norm(raw.get(k)) for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"incomplete citation {i+1}")
            continue
        key = norm(raw["claim_key"]).replace("-", "_").replace(" ", "_")
        if key in seen:
            errors.append("duplicate claim " + key)
        seen.add(key)
        file = raw["file"].strip()
        if file not in files:
            errors.append(f"unknown exhibit at citation {i+1}")
            continue
        loc = locator(raw["locator"], limits.get(file))
        citations.append(dict(raw, claim_key=key, file=file, locator=loc))
        if key in pins:
            p = pins[key]
            if file != p["file"] or loc.partition("!")[0] != p["locator"].partition("!")[0]:
                errors.append(key + " source")
            if not all(t in norm(raw["quote"]) for t in terms[key]):
                errors.append(key + " incomplete support")
    # Every supplemental claim is required for grounding. Use the explicit terms above
    # instead of inferring a quote's vocabulary from an arbitrary claim identifier.
    checked, _ = check_pinpoint_citations(
        "C5", "I5", citations, ctx.docs_dir, required_claims=seen.union(pins),
        opened_records=ctx.opened_records if ctx.world_state else None,
        min_grounded=len(pins), enforce_claim_relevance=False)
    bad = checked.details.get("bad_required", [])
    if bad:
        checked = replace(checked, got_summary=checked.got_summary + ", " + ", ".join(bad[:4]))
    errors.extend("missing " + key for key in sorted(pins.keys() - seen))
    return [checked, result("C5_support", "I5", errors)]


def table_row(label, digits, words):
    styles = ("", "**", "*", "`", "__", "_")
    forms = (digits, words, words.replace("-", " "), words.replace("-", "‑"))
    labels = {label, label.replace("-", "‑"), label.replace("-", " ")}
    return tuple(s + end + " | " + start + n for s in sorted(labels)
                 for end in styles for start in styles for n in forms)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    v = ctx.read_submission_json("verdict.json")
    checks = []
    for key, clause in (("after_pitch_hours", "I1"), ("noncontact_hours", "I1"), ("aggregate_sfa_commitments", "I3")):
        value = v.get(key)
        checks.append(check_decimal_close(key, clause, value, gold[key], abs_tol=Decimal(0)))
    gaps = gold["blank_activity_dates"]
    checks.append(check_id_set_match("blank_activity_dates", "I2", unique_ids(v.get("blank_activity_dates"), gaps), gaps))
    checks.append(schedule(ctx))
    ids = gold["manager_ids"]
    checks.append(check_id_set_match("C3", "I3", unique_ids(v.get("manager_ids"), ids), ids))
    for key, clause in (("approval_count", "I3"), ("can_finalize_declaration", "I4")):
        ok = v.get(key, "missing") is gold[key]
        checks.append(result(key, clause, [] if ok else [key + " missing or incorrect"]))
    checks.append(declarations(v, gold))
    checks.extend(evidence(ctx, v, gold))
    roles = objects(v.get("brief_exhibits"))
    pairs = [(str(x.get("file")), norm(x.get("role"))) for x in roles]
    wanted = [(x["file"], x["role"]) for x in gold["brief_exhibits"]]
    errors = [f"check role or count for {file}" for file, role in wanted if pairs.count((file, role)) != 1]
    if len(pairs) != len(wanted):
        errors.append("exhibit count")
    checks.append(result("brief_exhibits", "I6", errors))
    path = ctx.submission_file("memorandum.docx")
    try:
        memo = check_docx_work_product(
            "C6", "I6", path, min_words=120, required_headings=("Good cause", "Control evidence", "Filing readiness"),
            required_concept_groups=(table_row("Follow-up", "48", "forty-eight"),
                                     table_row("Noncontact", "72", "seventy-two"), ids),
            forbidden_phrases=(), require_table=True)
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="invalid " + path.name)
        checks.append(memo)
    except Exception as exc:
        checks.append(result("C6", "I6", [f"{type(exc).__name__}: {path.name}"]))
    return checks


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
