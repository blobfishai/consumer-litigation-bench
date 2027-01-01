import csv
import json
import re
from collections import Counter
from dataclasses import replace
from decimal import Decimal
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state,
    locate, normalize, parse_decimal, run_harbor_verifier, work_product,
)

CENT = Decimal("0.01")
STYLE = str.maketrans("", "", "*`")


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def plain(s):
    return s.strip(" *`\t\n")


def schedule(ctx, name, clause):
    path = ctx.submission_file(name)
    with (ctx.oracle_dir / name).open() as f:
        want = {r["id"]: r for r in csv.DictReader(f)}
    key = path.stem
    try:
        check = check_csv_rows(key, clause, path, "id", want)
        if not check.passed:
            if check.failure_category == "corrupt_artifact":
                return result(key, clause, ["invalid CSV " + name])
            return replace(check, got_summary=check.got_summary + str(check.details.get("mismatches", [])[:5]))
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.DictReader(f) if any(str(v or "").strip() for v in r.values())]
        errors = [] if len(rows) == len(want) else ["row count"]
        for row in rows:
            r = {k.strip(): v for k, v in row.items() if k}
            k = r["id"].strip().upper()
            if clause == "C3" and parse_decimal(r["consumers"]) != parse_decimal(want[k]["consumers"]):
                errors.append("count " + k)
        return result(key, clause, errors)
    except Exception as exc:
        return result(key, clause, [f"{type(exc).__name__}: {path.name}"])


def evidence(ctx, raw, pins):
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    entries, prose, errors = {}, [], []
    files = {p.name for p in ctx.docs_dir.iterdir() if p.is_file()}
    fields = "claim_key file locator quote".split()
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(f), str) and c[f].strip() for f in fields):
            errors.append(f"invalid citation {i}")
            continue
        key, f = c["claim_key"].strip(), c["file"]
        loc = c["locator"].translate(STYLE).strip()
        if key in entries:
            errors.append("duplicate " + key)
        if f not in files or not re.fullmatch(
                r"(?:page|paragraph|row):[1-9][0-9]*|body|header:[A-Za-z0-9-]+|sheet:[^!]+![A-Z]+[1-9][0-9]*", loc):
            errors.append("file/locator " + key)
            continue
        entries[key] = dict(c, claim_key=key, locator=loc)
        if loc.startswith("sheet:") and key not in anchors:
            span = locate(ctx.docs_dir / f, loc)
            if f not in ctx.opened_records or c["quote"].strip() != span.strip():
                errors.append("cell " + key)
        else:
            prose.append(entries[key])
    for pin in pins:
        k = pin["claim_key"]
        c = entries.get(k, {})
        if any(c.get(x) != pin[x] for x in ("file", "locator")):
            errors.append("source " + k)
        if not all(t in normalize(c.get("quote", "")) for t in anchors[k]):
            errors.append("quote scope " + k)
    grounded, _ = check_pinpoint_citations(
        "chk_pinpoint_citations", "C5", prose, ctx.docs_dir, opened_records=ctx.opened_records,
        required_claims=set(anchors) | {c["claim_key"] for c in prose},
        min_grounded=len(anchors), enforce_claim_relevance=False)
    issues = grounded.details["bad_required"]
    return [replace(grounded, got_summary=grounded.got_summary + str(issues[:4])),
            result("sources", "C5", errors)], entries


def actions(ctx, v, gold, entries):
    state = ctx.world_state
    if any(type(state.get(k, {})) != dict for k in ("matter_tracker", "litigation_holds")):
        return [result("chk_world_state_actions", "C4", ["malformed state"])]
    ids = ("PORTAL", "ENOTE_VAULT", "CAMPAIGNS")
    fields = {"transmission_fee": ("amended_fee_usd", "amended_price"),
              "audit_balance": ("audit_balance_usd", "audit_shift")}
    base = check_world_state("chk_world_state_actions", "C4", state,
                             required_hold_custodians=ids, required_tracker_fields=fields)
    scopes, errors = set(), []
    for k in ids:
        h = state.get("litigation_holds", {}).get(k, {})
        if not isinstance(h, dict) or not isinstance(h.get("scope_summary"), str):
            errors.append("missing hold " + k)
            continue
        s = normalize(h["scope_summary"])
        if h.get("custodian_id") != k or h.get("preservation_trigger_date") != "2026-02-15":
            errors.append("id/date " + k)
        if len(s) < 15 or s in scopes:
            errors.append("scope " + k)
        scopes.add(s)
    for field, (key, claim) in fields.items():
        row = state.get("matter_tracker", {}).get(field, {})
        if not isinstance(row, dict):
            row = {}
        price = parse_decimal(row.get("status"))
        if row.get("matter_field") != field or price is None or abs(price - gold[key]) > CENT:
            errors.append(field + " field/status")
        elif not check_decimal_close(key, "C4", v.get(key), price).passed:
            errors.append(field + " discrepancy")
        pin = entries.get(claim, {})
        ref = str(row.get("evidence_ref")).translate(STYLE).strip()
        if ref != f"{pin.get('file')}#{pin.get('locator')}":
            errors.append(field + " evidence_ref")
    for f in {"EX_07_workbook.xlsx", "EX_08_workbook.xlsx"} - ctx.opened_records:
        errors.append("unopened " + f)
    return [base, result("preservation_and_price", "C4", errors)]


def cell(s, header):
    s = normalize(plain(s))
    n = parse_decimal(s)
    if n is None:
        return s
    return round(n) if header.endswith("_usd") and abs(n - round(n)) <= CENT else n


def rows(t):
    keys = tuple(normalize(plain(s)) for s in t[0].split("|"))
    return keys, Counter(tuple(map(cell, r.split("|"), keys)) for r in t[1:])


def document(ctx, entries, pins):
    path = ctx.submission_file("partner_compliance_memo.docx")
    headings = ("Record", "New York", "California")
    try:
        doc = check_docx_work_product("chk_docx_work_product", "C6", path, min_words=120,
            required_headings=headings, require_table=True, check_prose_coherence=False,
            required_concept_groups=(("EX_13_document.docx",), ("EX_11_record.pdf",),
                ("10,000", "10000", "ten thousand")), forbidden_phrases=())
        if not doc.passed:
            if doc.failure_category == "corrupt_artifact":
                return [result(doc.check_id, "C6", ["invalid DOCX " + path.name])]
            return [doc]
        paras, tables = work_product(path.read_bytes())
        _, target = work_product((ctx.oracle_dir / path.name).read_bytes())
        titles = {normalize(plain(p)).strip("# .:") for p in paras}
        errors = ["heading " + h for h in headings if normalize(h) not in titles]
        actual = [rows(t) for t in tables]
        errors.extend("table " + t[0] for t in target if rows(t) not in actual)
        if len(actual) != 3:
            errors.append("table count")
        quotes = normalize(" ".join(p.lstrip("> ") for p in paras if p.startswith(">")))
        for pin in pins:
            k = pin["claim_key"]
            if k in entries and normalize(entries[k]["quote"]) not in quotes:
                errors.append("missing quotation " + k)
        words = sum(len(p.split()) for p in paras if not p.startswith(">")
                    and normalize(plain(p)) not in map(normalize, headings))
        if words < 120:
            errors.append(f"analysis words {words}/120")
        return [doc, result("bound_schedules", "C6", errors)]
    except Exception as exc:
        return [result("chk_docx_work_product", "C6", [f"{type(exc).__name__}: {path.name}"])]


def grade_task(ctx: VerifierContext):
    sub, root = ctx.submission_dir, ctx.tests_dir
    local = sub in (root.parent / "solution", ctx.oracle_dir) or sub.parent == root / "fixtures"
    if local and not ctx.world_state:
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))
    v = ctx.read_submission_json()
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    pins = gold.pop("citations")
    checks = []
    for key, want in gold.items():
        got = v.get(key)
        clause = "C3" if key.startswith(("private_", "admin_", "total_", "revenue_", "claims_")) else "C1"
        if isinstance(want, list):
            clause = "C3" if key == "covered_affiliates" else "C2"
            if isinstance(got, list) and len(got) == len(want):
                check = check_id_set_match(key, clause, got, want)
            else:
                check = result(key, clause, ["ID list size/type"])
        elif key.endswith("_date"):
            check = check_date_equiv(key, clause, got, want)
        elif key.endswith("_usd"):
            check = check_decimal_close(key, clause, got, want)
        else:
            ok = type(got) is type(want) and str(got).strip().upper() == str(want)
            check = result(key, clause, [] if ok else ["incorrect " + key])
        checks.append(check)
    checks.append(schedule(ctx, "ny_esig_instrument_audit.csv", "C2"))
    checks.append(schedule(ctx, "ca_privacy_exposure_schedule.csv", "C3"))
    sources, entries = evidence(ctx, v.get("citations"), pins)
    return checks + actions(ctx, v, gold, entries) + sources + document(ctx, entries, pins)


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
