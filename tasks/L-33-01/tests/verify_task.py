"""L-33-01 closing review."""
import csv
import json
import sys
from dataclasses import replace
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, parse_decimal, run_harbor_verifier,
)

CA, IL, ESI, STATE, MEMO = ("IC-01", "IC-02", "IC-03", "IC-04", "IC-05")
TOKENS = {
    "campaign_02": ("referrer", "generate", "deliver"),
    "campaign_03": ("sofi", "generate", "deliver"),
    "fee_start": ("marketing", "june", "2022"),
    "review_topic": ("walk", "underwriter", "evaluation"),
    "application_fields": ("cell", "home", "email"),
}


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary="; ".join(errors) or "ok",
                       failure_category="mismatch" if errors else "")


def component(checks):
    # Weight by work product. All checks are mandatory.
    return [replace(c, weight=1 / len(checks)) for c in checks]


def objects(value):
    return value if isinstance(value, list) and all(isinstance(x, dict) for x in value) else []


def schedule(ctx, clause, name):
    path = ctx.submission_file(name)
    with (ctx.oracle_dir / name).open() as fh:
        reader = csv.DictReader(fh)
        headers = reader.fieldnames
        key = headers[0]
        rows = {row.pop(key): row for row in reader}
    try:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            data = [r for r in csv.reader(fh) if any(c.strip() for c in r)]
        if not data or sorted(x.strip() for x in data[0]) != sorted(headers):
            return result(name, clause, ["incorrect headers"])
        if len(data) != len(rows) + 1:
            return result(name, clause, [f"expected {len(rows)} rows, found {len(data)-1}"])
        money = [h for h in headers if h.endswith("_usd")]
        c = check_csv_rows(name, clause, path, key, rows, numeric_columns=money)
        return result(name, clause, [] if c.passed else [c.failure_category, str(c.details)[:450]])
    except (OSError, UnicodeError, csv.Error) as exc:
        return result(name, clause, [f"{type(exc).__name__}: {path.name}"])


def clean(value):
    return value.strip() if isinstance(value, str) else ""


def locator(value):
    return ":".join(x.strip(" *`_") for x in clean(value).split(":"))


def evidence(ctx, submitted, gold):
    sources = {c["claim_key"]: c["file"] for c in gold}
    pins, seen, errors = [], set(), []
    for i, c in enumerate(objects(submitted)):
        key, file, loc = clean(c.get("claim_key")), clean(c.get("file")), locator(c.get("locator"))
        q = c.get("quote")
        if not key or key in seen or not isinstance(q, str):
            errors.append(f"citation {i+1} missing fields or duplicate claim")
            continue
        seen.add(key)
        prefix = {".pdf": "page", ".docx": "paragraph", ".csv": "row"}.get(Path(file).suffix)
        kind, _, n = loc.partition(":")
        if kind != prefix or not n.isdecimal() or not n.strip("0"):
            errors.append(f"{key} invalid locator")
        if file not in ctx.opened_records or file != sources.get(key, file):
            errors.append(f"{key} wrong or unread exhibit")
        if len(q.split()) < 5 or any(token not in q.casefold() for token in TOKENS.get(key, ())):
            errors.append(f"{key} incomplete support")
        pins.append(dict(claim_key=key, file=file, locator=loc, quote=q))
    errors.extend(f"missing {k}" for k in sorted(sources.keys() - seen))
    checked, _ = check_pinpoint_citations(
        "pinpoints", ESI, pins, ctx.docs_dir, required_claims=seen.union(sources),
        opened_records=ctx.opened_records, min_grounded=len(sources), enforce_claim_relevance=False)
    bad = checked.details.get("bad_required", [])
    if bad:
        checked = replace(checked, got_summary=checked.got_summary + " " + ", ".join(bad[:4]))
    return [result("exhibit_support", ESI, errors), checked]


def workspace(ctx, ref, verdict):
    ws = ctx.world_state
    checks = [check_world_state("actions", STATE, ws, required_production_tag_ids=ref["production_tags"],
                                required_hold_custodians=ref["litigation_holds"],
                                required_tracker_fields=ref["matter_tracker"])]
    scopes = set()
    for group in ("privilege_log", "production_tags", "litigation_holds", "matter_tracker"):
        got = ws.get(group)
        if not isinstance(got, dict):
            checks.append(result(group, STATE, ["invalid collection"]))
            continue
        errors = [f"unexpected {i}" for i in got.keys() - ref[group].keys()]
        for i, entry in ref[group].items():
            row = got.get(i)
            if not isinstance(row, dict):
                errors.append(f"missing {i}")
                continue
            for field, expected in entry.items():
                value = row.get(field)
                if field == "revision":
                    continue
                if field == "scope_summary":
                    scope = " ".join(value.casefold().split()) if isinstance(value, str) else ""
                    if len(scope) < 15 or scope in scopes:
                        errors.append(f"{i} short or duplicate scope")
                    scopes.add(scope)
                    continue
                if field == "evidence_ref":
                    file, _, loc = str(value).partition("@")
                    value = clean(file) + "@" + locator(loc)
                if value != expected or (field == "status" and value != verdict.get(i)):
                    errors.append(f"{i} {field} mismatch")
        checks.append(result(group, STATE, errors))
    return checks


def headline(label, amount, expected, words):
    number = parse_decimal(amount)
    forms = [str(expected), f"{expected:,}"]
    if number is not None and abs(number - expected) <= parse_decimal("0.01"):
        forms.extend((str(number), f"{number:,}"))
    for text in (words, words.replace("-", " ")):
        for w in (text, text.replace(" and ", " ")):
            forms.extend((w, w.replace("thousand ", "thousand, ")))
    prefixes = ("",) if label == "ESI" else ("$", "", "$ ", "USD ", "USD $")
    separators = (" - ", " ", ": ", " (", " | ", " - **", " - [", " - `", "** - ", " - *", " **-** ")
    return [label + sep + p + val for sep in separators
            for p in prefixes for val in dict.fromkeys(forms)]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json()
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    ref = json.loads((ctx.oracle_dir / "world_state.json").read_text())
    checks = []
    for key, expected in gold.items():
        value = v.get(key)
        if key in ("csv_roles", "citations"):
            continue
        if key == "covered_ids":
            ids = value if isinstance(value, list) and len(value) == len(expected) else None
            checks.append(check_id_set_match(key, CA, ids, expected))
            continue
        clause = IL if key.startswith("il_") else CA
        if key == "bundle_file_count":
            clause = MEMO
        if key.startswith(("approved", "action_", "terminated", "call_", "distinct", "dummy",
                           "excluded", "application_")):
            clause = ESI
        if key.endswith("_due"):
            checks.append(check_date_equiv(key, clause, value, expected))
        elif key.endswith("_usd") and expected is not None:
            checks.append(check_decimal_close(key, clause, value, expected))
        else:
            ok = key in v and type(value) is type(expected) and value == expected
            checks.append(result(key, clause, [] if ok else [f"{key} missing or incorrect"]))
    roles = objects(v.get("csv_roles"))
    errors = [r["file"] for r in gold["csv_roles"] if r not in roles]
    if len(roles) != len(gold["csv_roles"]):
        errors.append("wrong file count")
    checks.append(result("csv_roles", ESI, errors))
    records = [check_id_set_match("opened", ESI, ctx.opened_records, ref["opened_records"])]
    records.extend(evidence(ctx, v.get("citations"), gold["citations"]))
    actions = workspace(ctx, ref, v)
    ca = schedule(ctx, CA, "ca_affiliate_schedule.csv")
    il = schedule(ctx, IL, "il_suta_schedule.csv")
    groups = (
        headline("California", v.get("admin_reserve_usd"), gold["admin_reserve_usd"],
                 "fifty-eight thousand five hundred and eighty-two"),
        headline("Illinois", v.get("il_taxable_usd"), gold["il_taxable_usd"],
                 "one hundred thousand six hundred and fifty-four"),
        headline("ESI", v.get("bundle_file_count"), gold["bundle_file_count"], "seven"),
    )
    path = ctx.submission_file("partner_memo.docx")
    try:
        doc = check_docx_work_product("memo", MEMO, path, min_words=120,
            required_headings=("Executive Summary", "California", "Illinois", "ESI"),
            required_concept_groups=groups, forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = result("memo", MEMO, ["invalid DOCX"])
    except Exception as exc:
        doc = result("memo", MEMO, [f"{type(exc).__name__}: {path.name}"])
    return component(checks) + component(records) + component(actions) + [ca, il, doc]


if __name__ == "__main__":
    # Only local runs lack the Harbor state file.
    args = sys.argv[1:]
    if "--submission-dir" in args and not any(a.startswith("--world-state") for a in args):
        sidecar = Path(args[args.index("--submission-dir") + 1]) / "world_state.json"
        if sidecar.is_file() and not Path("/var/lib/world/world-state.json").exists():
            args.extend(["--world-state", str(sidecar)])
    run_harbor_verifier(grade_task, args)
