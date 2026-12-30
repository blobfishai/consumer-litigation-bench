import csv
import json
import re
import sys
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def report(name, clause, problems):
    return CheckResult(name, clause, not problems, got_summary=", ".join(problems[:15]) or "ok",
                       failure_category="mismatch" if problems else "")


def schedule(ctx, name, clause):
    filename = name + ".csv"
    with (ctx.oracle_dir / filename).open() as src:
        reader = csv.DictReader(src)
        key, *cols = reader.fieldnames
        expected = {row[key]: {col: row[col] for col in cols} for row in reader}
    try:
        path = ctx.submission_file(filename)
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.reader(f) if any(x.strip() for x in r)]
        if not rows or sorted(x.strip() for x in rows[0]) != sorted([key, *cols]):
            return report(name, clause, ["missing or incorrect headers"])
        if len(rows) != len(expected) + 1:
            return report(name, clause, [f"got {len(rows)-1} rows, expected {len(expected)}"])
        check = check_csv_rows(name, clause, path, key, expected, abs_tol=Decimal(0),
                               numeric_columns=[c for c in cols if c.endswith(("_count", "_usd"))])
        if check.failure_category == "corrupt_artifact":
            return report(name, clause, ["Unreadable CSV " + path.name])
        bad = [f"{m['row_key']}.{m.get('col', 'missing')}" for m in check.details.get("mismatches", [])]
        return replace(check, got_summary=check.got_summary + " " + ", ".join(bad)) if bad else check
    except Exception as exc:
        return report(name, clause, [f"{type(exc).__name__}: {filename}"])


def locator(value):
    # Formatting is removable only on locators. Keep literal marks in the quoted evidence.
    loc = value.replace("*", "").replace("`", "").strip()
    sheet, bang, cell = loc.partition("!")
    return sheet + bang + cell.upper() if loc.startswith("sheet:") else loc


def evidence(ctx, raw, gold):
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    required = {c["claim_key"]: c for c in gold}
    refs, pins, issues = {}, [], []
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(x), str) and c[x].strip()
                                              for x in ("claim_key", "file", "locator", "quote")):
            issues.append(f"incomplete citation {i+1}")
            continue
        key, file, loc = c["claim_key"].strip(), c["file"], locator(c["locator"])
        if key in refs:
            issues.append(f"duplicate {key}")
        if "/" in file or "\\" in file:
            issues.append(f"citation {i+1} needs a bare filename")
            continue
        if file not in ctx.opened_records or file != required.get(key, c)["file"]:
            issues.append(f"{key} source")
        if not re.fullmatch(r"(?:row|page|paragraph):[1-9][0-9]*|sheet:[^!]+![A-Z]{1,3}[1-9][0-9]{0,6}|body|header:.+", loc):
            issues.append(f"{key} locator")
            continue
        # Several adjacent POST fields have identical value text.
        if key == "post" and loc != required[key]["locator"]:
            issues.append("post campaign field")
        quote = " ".join(c["quote"].casefold().split())
        if any(t.casefold() not in quote for t in anchors.get(key, ())):
            issues.append(f"{key} incomplete passage")
        refs[key] = file + "#" + loc
        pins.append(dict(c, locator=loc))
    check, _ = check_pinpoint_citations(
        "pinpoints", "IC5", pins, ctx.docs_dir, required_claims=required.keys() | refs.keys(),
        opened_records=ctx.opened_records, min_grounded=len(required), enforce_claim_relevance=False)
    if not pins:
        issues.append("missing citations")
    issues.extend(check.details.get("bad_required", []))
    return [check, report("passages", "IC5", issues)], refs


def actions(ctx, refs):
    required = json.loads((ctx.oracle_dir / "state.json").read_text())
    ws = dict(ctx.world_state)
    for table in required:
        if not isinstance(ws.get(table), dict):
            ws[table] = {}
    presence = check_world_state(
        "actions", "IC4", ws, required_production_tag_ids=required["production_tags"],
        required_hold_custodians=required["litigation_holds"], required_tracker_fields=required["matter_tracker"])
    issues, scopes = [], set()
    for table, entries in required.items():
        if ws[table].keys() - entries.keys():
            issues.append("unexpected entries in " + table)
        for key, fields in entries.items():
            rec = ws[table].get(key)
            if not isinstance(rec, dict):
                issues.append("missing " + key)
                continue
            issues.extend(f"{key}.{k}" for k, v in fields.items() if rec.get(k) != v)
            if table == "litigation_holds":
                scope = rec.get("scope_summary")
                scope = " ".join(scope.casefold().split()) if isinstance(scope, str) else ""
                if len(scope) < 15 or scope in scopes:
                    issues.append(f"{key} short or duplicate scope")
                scopes.add(scope)
            if table == "matter_tracker":
                ref = rec.get("evidence_ref")
                file, _, loc = (ref if isinstance(ref, str) else "").strip("*` ").partition("#")
                claim = {"pewc": "referrals", "affiliate_fault": "post"}[key]
                if file.strip("*` ") + "#" + locator(loc) != refs.get(claim):
                    issues.append(f"{key} evidence_ref")
    return [presence, report("matter_details", "IC4", issues)]


def headline(label, number, words):
    forms = {str(number), f"{number:,}"}
    for phrase in words:
        forms.update((phrase, phrase.replace("-", " ")))
    return tuple(label + sep + currency + form for form in sorted(forms)
                 for sep in (" — ", " - ", " ", ": ", "** — ", "—")
                 for currency in ("USD ", "USD $", "USD **", "USD `", "USD *", "**USD ", "*USD ", "`USD ", "$"))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    checks = []
    for key, clause in (("esra_remediation_principal_usd", "IC1"), ("dos_fees_usd", "IC2")):
        got = v.get(key)
        checks.append(check_decimal_close(key, clause, got if type(got) in (int, float) else None,
                                          gold[key], abs_tol=Decimal(0)))
    for name, clause, keys in (
        ("filings", "IC2", "llc_count disclosure_count attestation_count"),
        ("attribution", "IC3", "signed_rows signed_with_id_no_source affiliate_fault_established pewc_established"),
        ("recovery", "IC3", "responsible_affiliate indemnity_usd pewc_percent"),
    ):
        errors = [k + (" missing" if k not in v else " incorrect") for k in keys.split()
                  if k not in v or type(v[k]) is not type(gold[k]) or v[k] != gold[k]]
        checks.append(report(name, clause, errors))
    codes = v.get("missing_codes")
    if not isinstance(codes, list) or not all(isinstance(c, str) and c.strip() for c in codes):
        checks.append(report("missing_codes", "IC3", ["expected array of nonempty codes"]))
    elif len({c.strip().casefold() for c in codes}) != len(codes):
        checks.append(report("missing_codes", "IC3", ["duplicate collection code"]))
    else:
        checks.append(check_id_set_match("missing_codes", "IC3", codes, gold["missing_codes"]))
    checks.append(schedule(ctx, "esra_instrument_audit", "IC1"))
    checks.append(schedule(ctx, "llcta_cohort_fee_schedule", "IC2"))
    citations, refs = evidence(ctx, v.get("citations"), gold["citations"])
    checks += citations + actions(ctx, refs)
    principal = headline("Note remediation", gold["esra_remediation_principal_usd"],
                         ("one hundred forty-five thousand one hundred", "one hundred and forty-five thousand one hundred"))
    budget = headline("Filing budget", gold["dos_fees_usd"],
                      ("five thousand eight hundred fifty", "five thousand eight hundred and fifty"))
    doc = Path("memorandum.docx")
    try:
        doc = ctx.submission_file(doc.name)
        memo = check_docx_work_product(
            "memorandum", "IC5", doc, min_words=120,
            required_headings=("Note remediation", "Filing budget", "Affiliate review"),
            required_concept_groups=(principal, budget), forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = report("memorandum", "IC5", ["Unreadable DOCX " + doc.name])
        checks.append(memo)
    except Exception as exc:
        checks.append(report("memorandum", "IC5", [f"{type(exc).__name__}: {doc.name}"]))
    return checks


if __name__ == "__main__":
    # Only the local solution and fixture directories carry saved MCP state.
    if "--world-state" not in sys.argv and "--submission-dir" in sys.argv:
        sub = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    raise SystemExit(run_harbor_verifier(grade_task))
