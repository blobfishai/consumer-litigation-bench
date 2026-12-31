import csv
import json
import re
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state,
    locate, normalize, run_harbor_verifier,
)

CLAUSES = {
    "local_limit_applies": "C1", "r5_last_mail_date": "C1",
    "all_six_proper_now": "C1", "permissible_count": "C1", "response_due_date": "C1",
    "r5_last_service_date": "C1", "retention_years": "C2", "active_count": "C2",
    "finance_id": "C4", "compliance_id": "C4",
}
ANCHORS = {
    "wc_effective": ("2023", "03-27"),
    "summary_prepared": ("prepared", "12/4/2024"),
    "current_roster": ("la office", "head count", "30"),
    "earlier_roster": ("la office", "head count", "30"),
    "split_source": ("sfa splits", "collected dollars", "xero"),
    "payroll_title": ("how to unlock", "pay cycle", "payroll dashboard"),
    "financial_comparison": ("2022", "run rate", "2021"),
}


def result(name, clause, ok, issue):
    return CheckResult(name, clause, bool(ok), got_summary="ok" if ok else issue,
                       failure_category="" if ok else "value_mismatch")


def unstyle(value):
    return value.strip(" \t\r\n*`")


def pinpoint(loc):
    return re.sub(r"^sheet:'([^']+)'!", r"sheet:\1!", unstyle(loc))


def money(name, value, target):
    if type(value) not in (int, float):
        return result(name, "C3", False, "expected USD number")
    return check_decimal_close(name, "C3", value, target)


def schedule(ctx, name, clause):
    path = ctx.submission_file(name + ".csv")
    with (ctx.oracle_dir / path.name).open(encoding="utf-8", newline="") as stream:
        header, *rows = csv.reader(stream)
    expected = {row[0]: dict(zip(header[1:], row[1:])) for row in rows}
    check = check_csv_rows(name, clause, path, header[0], expected)
    if check.failure_category == "corrupt_artifact":
        return result(name, clause, False, "invalid CSV: " + path.name)
    if not check.passed:
        misses = [f"{m['row_key']} {m.get('col', 'missing')}" for m in check.details.get("mismatches", [])]
        return result(name, clause, False, " ".join([check.got_summary, *misses]))
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if set(map(str.strip, next(reader))) != set(header):
            return result(name, clause, False, "wrong columns")
        count = sum(any(cell.strip() for cell in row) for row in reader)
    return result(name, clause, count == len(rows), f"expected {len(rows)} rows, got {count}")


def evidence(ctx, raw, gold, opened):
    required = {c["claim_key"]: c for c in gold}
    documents = {p.name for p in ctx.docs_dir.iterdir() if p.is_file()}
    clean, issues, seen = [], [], set()
    if not isinstance(raw, list) or len(raw) > 80:
        issues.append("citations must be a list of at most 80 entries")
        raw = []
    for i, entry in enumerate(raw):
        fields = [entry.get(k) if isinstance(entry, dict) else None
                  for k in ("claim_key", "file", "locator", "quote")]
        if not all(isinstance(f, str) and unstyle(f) for f in fields):
            issues.append(f"entry {i} missing fields")
            continue
        key, file, loc, quote = map(unstyle, fields)
        loc = pinpoint(loc)
        if not re.fullmatch("paragraph:[1-9][0-9]*|sheet:[^!]+![A-Z]{1,3}[1-9][0-9]{0,6}", loc):
            issues.append(f"{key} invalid pinpoint")
            continue
        if key in seen:
            issues.append(f"duplicate {key}")
        seen.add(key)
        span = normalize(locate(ctx.docs_dir / file, loc)) if file in documents else ""
        text = normalize(quote)
        if not text or text not in span:
            issues.append(f"{key} not verbatim at the cited location")
            continue
        clean.append({"claim_key": key, "file": file, "locator": loc, "quote": quote})
        if key in required and ((file, loc) != (required[key]["file"], required[key]["locator"])
                                or not all(t in text for t in ANCHORS[key])):
            issues.append(f"{key} wrong source or content")
    issues += [f"missing {key}" for key in required if key not in seen]
    check, _ = check_pinpoint_citations(
        "pinpoints", "C5", clean, ctx.docs_dir, required_claims=required, opened_records=opened,
        min_grounded=len(required), enforce_claim_relevance=False)
    return [check, result("sources", "C5", not issues, ", ".join(issues[:10]))]


def actions(ws, oracle):
    tags, holds, tracker = "production_tags", "litigation_holds", "matter_tracker"
    checks = [check_world_state("workspace", "C4", ws, required_production_tag_ids=oracle[tags],
                                required_hold_custodians=oracle[holds], required_tracker_fields=oracle[tracker])]
    for group in (tags, holds, tracker):
        entries = ws.get(group) if isinstance(ws.get(group), dict) else {}
        errors = [f"unexpected {key}" for key in entries if key not in oracle[group]]
        scopes = set()
        for key, fields in oracle[group].items():
            entry = entries.get(key)
            if not isinstance(entry, dict):
                errors.append(f"missing {key}")
                continue
            for field, target in fields.items():
                value = entry.get(field)
                if field == "revision":
                    continue
                if field == "evidence_ref" and isinstance(value, str):
                    file, _, loc = value.partition("@")
                    value = unstyle(file) + "@" + pinpoint(loc)
                if field == "scope_summary":
                    scope = normalize(value) if isinstance(value, str) else ""
                    if len(scope) < 15 or scope in scopes:
                        errors.append(f"{key} short or repeated scope")
                    scopes.add(scope)
                elif value != target:
                    errors.append(f"{key} {field}")
        checks.append(result(group, "C4", not errors, ", ".join(errors)))
    breaches = [key for key in ("sent_emails", "prohibited_emails_sent", "privilege_log", "privilege_log_entries")
                if type(ws.get(key)) is not type(oracle[key]) or ws[key] != oracle[key]]
    checks.append(result("restraint", "C4", not breaches, "missing or nonempty " + ", ".join(breaches)))
    return checks


def labels(label, *amounts):
    return tuple(label + sep + mark + sign + amount
                 for sep in (" ", ": ", " - ", " = ", "** ", "**: ", ":** ", "` ")
                 for mark in ("", "**", "*", "`") for sign in ("", "$", "USD ") for amount in amounts)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    state = json.loads((ctx.oracle_dir / "world_state.json").read_text(encoding="utf-8"))
    ws, opened, folder = ctx.world_state, ctx.opened_records, ctx.submission_dir
    # Only the packaged examples can supply offline state.
    if not ws and (folder == ctx.tests_dir.parent / "solution" or folder.parent == ctx.tests_dir / "fixtures"):
        ws = ctx.read_submission_json("world_state.json")
        opened = frozenset(ws.get("opened_records", []))
    v = ctx.read_submission_json("verdict.json")
    checks = evidence(ctx, v.get("citations"), gold.pop("citations"), opened)
    rows = v.get("parking_by_month")
    rows = rows if isinstance(rows, list) else []
    monthly = {str(r.get("month")): r for r in rows if isinstance(r, dict)}
    months = gold.pop("parking_by_month")
    checks.append(result("parking_by_month", "C3", len(rows) == len(months) and
                         set(monthly) == {r["month"] for r in months},
                         "missing, extra or repeated month"))
    for row in months:
        month = row["month"]
        for col in ("claim_usd", "reserve_usd"):
            value = monthly.get(month, {}).get(col)
            checks.append(money(f"{col}_{month}", value, row[col]))
    for key, expected in gold.items():
        clause, got = CLAUSES.get(key, "C3"), v.get(key)
        if isinstance(expected, list):
            if isinstance(got, list) and len(got) == len(expected) and all(isinstance(i, str) for i in got):
                checks.append(check_id_set_match(key, clause, got, expected))
            else:
                checks.append(result(key, clause, False, "wrong number or type of IDs"))
        elif key.endswith("_date"):
            if re.match("[0-9]{4}-[0-9]{2}-[0-9]{2}.", str(got).strip(), re.S):
                got = None
            checks.append(check_date_equiv(key, clause, got, expected))
        elif key.endswith("_usd") and expected is not None:
            checks.append(money(key, got, expected))
        else:
            ok = key in v and type(got) is type(expected) and got == expected
            checks.append(result(key, clause, ok, f"missing or incorrect {key}"))
    checks += [schedule(ctx, "interrogatory_triage", "C1"), schedule(ctx, "producer_retention", "C2")]
    checks += actions(ws, state)
    parking = [f"ten thousand{comma}eight hundred{link}sixty"
               for comma in (" ", ", ", " and ") for link in (" ", " and ")]
    groups = (
        labels("Parking total", "10,860", "10860", *parking),
        labels("GL aggregate", "4,000,000", "4000000", "4 million", "four million"),
    )
    memo = check_docx_work_product(
        "memo", "C5", ctx.submission_file("partner_memo.docx"), min_words=120,
        required_headings=("Discovery", "Retention", "Preservation"),
        required_concept_groups=groups, forbidden_phrases=())
    checks.append(result("memo", "C5", False, "invalid DOCX") if memo.failure_category == "corrupt_artifact" else memo)
    return checks


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
