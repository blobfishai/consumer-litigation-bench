"""Team Lead review."""
import csv
import json
import re
from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)

ACCESS = "presumptive_access_date"
CELL = r"[A-R](?:[1-9]|[1-4][0-9]|5[0-2])"
LOCATORS = {"pdf": r"page:[1-9][0-9]*", "docx": r"paragraph:[1-9][0-9]*",
            "xlsx": rf"sheet:SFA!{CELL}(?::{CELL})?"}


def result(key, clause, problems):
    return CheckResult(key, clause, not problems, got_summary=", ".join(problems) or "ok",
                       failure_category="value_mismatch" if problems else "")


def role(name):
    name = " ".join(name.casefold().replace("/", " ").replace("vice president", "vp").split())
    return {"team lead": "customer success team lead", "sfa1": "sfa 1",
            "financial controller": "financial controller vp of finance",
            "vp of finance": "financial controller vp of finance"}.get(name, name)


def schedule(ctx, expected):
    path = ctx.submission_file("compensation.csv")
    with path.open(encoding="utf-8-sig", newline="") as f:
        read = csv.reader(f)
        headers = list(map(str.strip, next(read, [])))
        rows = [r for r in read if any(c.strip() for c in r)]
    errors = []
    if sorted(headers) != sorted(next(iter(expected.values()))):
        errors.append("missing, extra or duplicate header")
    if len(rows) != len(expected):
        errors.append(f"{len(rows)} nonblank rows, expected {len(expected)}")
    for values in rows:
        row = dict(zip(headers, map(str.strip, values)))
        key = row.get("source")
        if key not in expected:
            errors.append("unknown or blank source")
        elif role(row.get("role", "")) == role(expected[key]["role"]):
            expected[key]["role"] = row["role"]
    checked = check_csv_rows("sources", "I1", path, "source", expected, abs_tol=0)
    if checked.failure_category == "corrupt_artifact":
        raise ValueError
    if checked.failure_category == "csv_mismatch":
        issues = [m["row_key"] + "/" + m.get("col", "missing")
                  for m in checked.details["mismatches"]]
        checked = replace(checked, got_summary=", ".join(issues), details={})
    return [result("schedule_layout", "I1", errors), checked]


def evidence(ctx, raw, gold, anchors):
    files = {c["claim_key"]: c["file"] for c in gold["citations"]}
    problems, citations, keys, supported = [], [], set(), set()
    for i, c in enumerate(raw if isinstance(raw, list) else [], 1):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                for k in ("claim_key", "file", "quote", "locator")):
            problems.append(f"citation {i} incomplete")
            continue
        key, name = c["claim_key"].strip(), c["file"].strip()
        loc = c["locator"].strip(" *`\t\r\n")
        quote = " ".join(c["quote"].casefold().split())
        if len(quote.split()) < 5:
            problems.append(f"citation {i} under five words")
        if key in keys:
            problems.append(f"citation {i} duplicate claim")
        keys.add(key)
        if name not in files.values() or name != files.get(key, name):
            problems.append(f"citation {i} wrong exhibit")
            continue
        if not re.fullmatch(LOCATORS[name.split(".")[-1]], loc):
            problems.append(f"citation {i} invalid locator")
            continue
        if key not in files or any(all(t in quote for t in g) for g in anchors[key]):
            supported.add(key)
        else:
            problems.append(f"{key} lacks cited terms")
        citations.append(dict(c, locator=loc))
    problems.extend("missing " + k for k in sorted(files.keys() - keys))
    keys.update(files)
    pins, unread = check_pinpoint_citations(
        "pinpoints", "I5", citations, ctx.docs_dir, required_claims=keys,
        opened_records=ctx.opened_records if ctx.world_state else None,
        min_grounded=len(keys), enforce_claim_relevance=False)
    if bad := pins.details["bad_required"]:
        pins = replace(pins, got_summary=pins.got_summary + " " + ", ".join(bad))
    supported -= set(pins.details["missing_claims"])
    supported -= {k for k, f in files.items() if f in unread}
    return [result("citation_support", "I5", problems), pins], supported


def calendar(ctx, gold):
    state = ctx.world_state
    if state.keys() <= {"opened_records", "prohibited_actions"}:
        return []
    tracker = state.get("matter_tracker", {})
    if not isinstance(tracker, dict):
        tracker = {}
        state = dict(state, matter_tracker=tracker)
    check = check_world_state("calendar_entry", "I4", state, required_tracker_fields=(ACCESS,))
    entry = tracker.get(ACCESS)
    entry = entry if isinstance(entry, dict) else {}
    refs = {c["file"] + "@" + c["locator"] for c in gold["citations"]
            if c["claim_key"] in ("timing_13", "timing_14")}
    errors = [f"expected {k}={v}" for k, v in (("matter_field", ACCESS), ("status", gold[ACCESS]))
              if entry.get(k) != v]
    file, _, loc = str(entry.get("evidence_ref", "")).partition("@")
    if file.strip(" *`") + "@" + loc.strip(" *`") not in refs:
        errors.append("evidence_ref")
    return [check, result("calendar_values", "I4", errors)]


def headline(section, *amounts):
    styles = ("", "*", "**", "`", "_", "__")
    gaps = [a + " - " + b for a in styles for b in styles]
    return tuple(section + sep + unit + amount for amount in amounts
                 for sep in gaps + [" ", ": ", " **- ", "-", " -", "- ", " ("]
                 for unit in ("$", "", "USD ", "$ ", "US$", "USD $"))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    oracle = ctx.oracle_dir
    gold = json.loads((oracle / "verdict.json").read_text())
    with (oracle / "compensation.csv").open(encoding="utf-8") as f:
        rows = {r["source"]: r for r in csv.DictReader(f)}
    bases = {p: Decimal(rows["EX_11_workbook.xlsx#" + p]["base_usd"])
             for p in ("current", "recommended")}
    gold["annual_base_change_usd"] = bases["recommended"] - bases["current"]
    for plan, base in bases.items():
        gold[plan + "_annual_raise_usd"] = max(0, 52 * gold["weekly_floor_usd"] - base)
    gold["both_within_authority"] = all(gold[p + "_annual_raise_usd"] <= 20000 for p in bases)
    # Rule 79-5(g)(3) says "more than".
    day = timedelta(days=1)
    close = date.fromisoformat(max(r["final_due"] for r in rows.values())) + day
    while close.weekday() >= 5:
        close += day
    gold["closure_date"] = close.isoformat()
    gold[ACCESS] = (close.replace(year=close.year + gold["presumption_years"]) + day).isoformat()
    verdict = ctx.read_submission_json()
    anchors = json.loads((oracle / "anchors.json").read_text())
    checks, supported = evidence(ctx, verdict.get("citations"), gold, anchors["citations"])
    for clause, claims, fields in (
        ("I1", "sfa_bases", "annual_base_change_usd"),
        ("I2", "offer_base", "offered_annual_base_usd salary_basis_proven"),
        ("I2", "lead_duty role_b622eeae", "executive_duties_proven"),
        ("I2", "offer_base lead_duty role_fda8c479", "defense_supported"),
        ("I3", "", "weekly_floor_usd"),
        ("I3", "sfa_bases", "current_annual_raise_usd recommended_annual_raise_usd both_within_authority"),
        ("I4", "", "presumption_years automatic_release"),
        ("I4", "timing_13 timing_14", f"closure_date {ACCESS} protected_through_2030"),
    ):
        missing = sorted(set(claims.split()) - supported)
        for key in fields.split():
            got, want = verdict.get(key), gold[key]
            if key.endswith("_usd"):
                got = got if type(got) in (int, float) else None
                check = check_decimal_close(key, clause, got, want, abs_tol=0)
            elif key.endswith("_date"):
                check = check_date_equiv(key, clause, got, want)
                if check.passed and str(got).strip() != want:
                    check = result(key, clause, ["expected a single ISO date"])
            else:
                ok = type(got) is type(want) and got == want
                check = result(key, clause, [] if ok else [f"expected {want} ({type(want).__name__})"])
            if check.passed and missing:
                check = result(key, clause, ["unsupported by " + ", ".join(missing)])
            checks.append(check)
    checks.extend(calendar(ctx, gold))
    try:
        checks.extend(schedule(ctx, rows))
    except (OSError, csv.Error, ValueError) as exc:
        for key in ("schedule_layout", "sources"):
            checks.append(result(key, "I1", [f"{type(exc).__name__}: compensation.csv"]))
    # I4 grades the date. I5 checks the memo carries a year.
    words = anchors["headings"]
    year = str(verdict.get(ACCESS, ""))[:4]
    if re.fullmatch("[0-9]{4}", year):
        words["access_year"].append(year)
    memo = ctx.submission_file("memorandum.docx")
    try:
        doc = check_docx_work_product(
            "memorandum", "I5", memo, min_words=120,
            required_headings=("Exemption", "Compensation", "Confidentiality"),
            required_concept_groups=(
                headline("Exemption", *words["Exemption"]),
                headline("Compensation", *words["Compensation"]),
                words["access_year"],
            ), forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = replace(doc, got_summary="invalid memorandum.docx")
    except Exception as exc:
        doc = result("memorandum", "I5", [f"{type(exc).__name__}: {memo.name}"])
    return checks + [doc]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
