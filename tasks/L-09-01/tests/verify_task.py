import csv
import json
import re
import sys
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state, locate,
    normalize, parse_iso_date, run_harbor_verifier, work_product,
)

HEADINGS = ("Assignment", "Witness Examination")
TRIAL = "reply_survives_hearsay_objection"


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def clean(s):
    return s.strip(" *`_\n\t\r") if isinstance(s, str) else ""


def evidence(ctx, v, gold, tokens):
    files = {c["claim_key"]: c["file"] for c in gold["citations"]}
    errors = {k: [] for k in files}
    extras, pins, seen = [], [], set()
    required = set(files)
    cites = v.get("citations")
    for i, c in enumerate(cites if isinstance(cites, list) else [], 1):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                             for k in ("claim_key", "file", "locator", "quote")):
            extras.append(f"citation {i} malformed")
            continue
        key, name = c["claim_key"].strip(), c["file"].strip()
        err = errors.get(key, extras)
        if key.casefold() in seen:
            err.append(f"duplicate claim at {i}")
            continue
        seen.add(key.casefold())
        if name not in files.values() or name != files.get(key, name):
            err.append(f"citation {i} wrong exhibit")
            continue
        loc = clean(c["locator"].replace("*", "").replace("`", ""))
        span = normalize(c["quote"])
        if any(t not in span for t in tokens.get(key, ())):
            err.append("incomplete support")
        if name.endswith(".xlsx"):
            if not re.fullmatch(r"sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]{0,6}", loc):
                err.append(f"citation {i} invalid cell")
                continue
            # Short cells require exact content.
            if span != normalize(locate(ctx.docs_dir / name, loc)):
                err.append(f"citation {i} cell mismatch")
        else:
            if not re.fullmatch(r"page:[1-9][0-9]*", loc) or len(span.split()) < 5:
                err.append(f"citation {i} invalid page or short passage")
                continue
            required.add(key)
        pins.append(dict(c, claim_key=key, file=name, locator=loc))
    grounded, unread = check_pinpoint_citations(
        "verbatim", "I4", pins, ctx.docs_dir, opened_records=ctx.opened_records,
        required_claims=required, min_grounded=len(files), enforce_claim_relevance=False)
    for k in files:
        if k in grounded.details.get("missing_claims", ()):
            errors[k].append("missing or ungrounded passage")
        if files[k] in unread:
            errors[k].append("unopened exhibit")
    if extras:
        grounded = replace(grounded, passed=False, score=0, failure_category="grounding",
                           got_summary=grounded.got_summary + " " + ", ".join(extras[:5]))

    # Pair each finding with its supporting exhibit.
    findings = {"service_reply": TRIAL, "priority": "conflict_priority_doc_id",
                "same_day_account": "books_prove_advance_collection",
                "termination_terms": "termination_amounts_usd"}
    for key, field in findings.items():
        got = v.get(field)
        if key == "termination_terms":
            ok = (isinstance(got, list) and all(type(a) in (float, int) for a in got)
                  and sorted(got) == sorted(gold[field]))
        else:
            ok = type(got) is type(gold[field]) and got == gold[field]
        if not ok:
            errors[key].append(f"{field} missing or incorrect")
    return [grounded] + [result(findings.get(k, k), "I3" if k in findings else "I4", e)
                         for k, e in errors.items()]


def schedule(ctx):
    path = ctx.submission_file("claims.csv")
    key = "account_code"
    with (ctx.oracle_dir / "claims.csv").open() as f:
        reader = csv.DictReader(f)
        headers = sorted(reader.fieldnames)
        expected = {r.pop(key): r for r in reader}
    errors = []
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            data = [[v.strip() for v in row] for row in csv.reader(f) if any(v.strip() for v in row)]
        if any("€" in v or "£" in v for r in data for v in r):
            errors.append("expected USD")
        if not data or sorted(data[0]) != headers:
            errors.append("incorrect headers")
        else:
            pos = data[0].index(key)
            codes = [r[pos] for r in data[1:] if len(r) > pos]
            if sorted(codes) != sorted(expected):
                errors.append("missing, duplicate or extra accounts")
    except (OSError, ValueError, csv.Error) as exc:
        errors.append(f"{type(exc).__name__}: {path.name}")
    checks = [result("accounts", "I2", errors)]
    for code, row in expected.items():
        name = "claim_" + code
        if errors:
            checks.append(result(name, "I2", errors))
            continue
        check = check_csv_rows(name, "I2", path, key, {code: row}, abs_tol=0,
                               numeric_columns=[k for k in row if k.endswith("_usd")])
        bad = [m.get("col", "missing row") for m in check.details.get("mismatches", [])]
        checks.append(replace(check, got_summary=", ".join(bad)) if bad else check)
    return checks


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    groups = anchors["amount_forms"]
    v = ctx.read_submission_json("verdict.json")
    amt = v.get("threshold_usd")
    deadline = v.get("assignment_deadline")
    if not isinstance(deadline, str) or re.match("[0-9]{4}-[0-9]{2}-[0-9]{2}.", deadline.strip(), re.S):
        deadline = None
    key = "assignment_account_codes"
    codes = v.get(key)
    if (isinstance(codes, list) and all(isinstance(c, str) and re.fullmatch("[0-9]{5}", c) for c in codes)
            and len(codes) == len(set(codes))):
        checks = [check_id_set_match(key, "I2", codes, gold[key])]
    else:
        checks = [result(key, "I2", ["expected distinct five-digit strings"])]
    rule = check_decimal_close("threshold_usd", "I1", amt if type(amt) in (int, float) else None,
                               gold["threshold_usd"], abs_tol=0)
    date = check_date_equiv("assignment_deadline", "I1", parse_iso_date(deadline), gold["assignment_deadline"])
    for name, check, field in (("county_rule", rule, "declaratory_exempt"),
                               ("filing_calendar", date, "assignment_window_days")):
        errors = [] if check.passed else [check.check_id + " missing or incorrect"]
        if type(v.get(field)) is not type(gold[field]) or v[field] != gold[field]:
            errors.append(field + " missing or incorrect")
        checks.append(result(name, "I1", errors))
    checks.extend(schedule(ctx))
    checks.extend(evidence(ctx, v, gold, anchors["claim_tokens"]))

    checks.append(check_world_state("tracker", "I3", ctx.world_state, required_tracker_fields=(TRIAL,)))
    tracker = ctx.world_state.get("matter_tracker", {})
    entry = tracker.get(TRIAL) if isinstance(tracker, dict) else None
    reply = next(c for c in gold["citations"] if c["claim_key"] == "service_reply")
    expected = {"matter_field": TRIAL, "status": str(gold[TRIAL]).lower(),
                "evidence_ref": reply["file"] + "#" + reply["locator"]}
    errors = []
    for k, val in expected.items():
        got = clean(entry.get(k)) if isinstance(entry, dict) else ""
        if k == "evidence_ref":
            got = "#".join(map(clean, got.split("#")))
        if (got.lower() if k == "status" else got) != val:
            errors.append(f"wrong tracker {k}")
    checks.append(result("reply_record", "I3", errors))

    path = ctx.submission_file("partner.docx")
    try:
        doc = check_docx_work_product("partner", "I4", path, min_words=120,
                                      required_headings=HEADINGS, required_concept_groups=groups,
                                      forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = replace(doc, got_summary="invalid DOCX: " + path.name)
        checks.append(doc)
        if doc.passed:
            blocks, _ = work_product(path.read_bytes())
            sections = {h.lower(): [] for h in HEADINGS}
            section = []
            for block in blocks:
                heading = normalize(block).strip("# *`_.:")
                if heading in sections:
                    section = sections[heading]
                else:
                    section.append(block)
            missing = []
            for title, amounts in zip(HEADINGS, (groups[:1], groups[1:])):
                body = normalize(" ".join(sections[title.lower()]))
                for group in amounts:
                    if not any(term in body for term in group):
                        missing.append(f"{title} missing {group[0]}")
            checks.append(result("section_amounts", "I4", missing))
    except Exception as exc:
        checks.append(result("document_read", "I4", [f"{type(exc).__name__}: {path.name}"]))
    return checks


if __name__ == "__main__":
    # Use the bundled journal only for a standalone CLI replay.
    if "--submission-dir" in sys.argv and not any(a.startswith("--world-state") for a in sys.argv):
        folder = sys.argv[sys.argv.index("--submission-dir") + 1]
        sys.argv.extend(["--world-state", folder + "/world_state.json"])
    run_harbor_verifier(grade_task)
