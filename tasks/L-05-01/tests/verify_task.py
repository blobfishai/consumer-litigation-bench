"""L-05-01 discovery and payroll review."""
import csv
import json
from decimal import Decimal as D
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, locate, parse_decimal, run_harbor_verifier,
)

HEADINGS = ("Executive Summary", "Interrogatory Scope Analysis",
            "Exchange Records and Privilege",
            "2025 Illinois Unemployment Tax Computation", "Preservation Hold and Action Plan")
LOC = {x.lower(): x for x in ("body", "header:From", "header:To", "header:Date",
                              "header:Subject", "header:Message-ID")}


def result(cid, ic, errors, **details):
    return CheckResult(cid, ic, not errors, expected_summary="all required fields",
                       got_summary=", ".join(errors) or "ok", details=details,
                       failure_category="value_mismatch" if errors else "")


def verdict_checks(v, gold):
    issues = {n: [] for n in range(1, 5)}
    for k, want in gold.items():
        if k == "citations":
            continue
        n = 2 if k.startswith("il_") else 3 if k.startswith("pst_") else 1
        if k.startswith(("withhold_", "produce_", "family_", "preservation_")):
            n = 4
        ic, got = f"IC{n}", v.get(k)
        if isinstance(want, list):
            ok = (isinstance(got, list) and len(got) == len(want)
                  and check_id_set_match(k, ic, got, want).passed)
        elif k.endswith("_date"):
            ok = check_date_equiv(k, ic, got, want).passed
        elif n == 2:
            tol = D(0) if "wage_base" in k else D(".01")
            ok = check_decimal_close(k, ic, got, want, abs_tol=tol).passed
        else:
            ok = type(got) is type(want) and got == want
        if not ok:
            issues[n].append(k)
    return [result(f"C{n}_verdict", f"IC{n}", err) for n, err in issues.items()]


def schedule(ctx, n, name, key):
    cid, ic = f"C{n}_csv", f"IC{n}"
    path = ctx.submission_file(name)
    with (ctx.oracle_dir / name).open(newline="", encoding="utf-8") as f:
        rows = {r.pop(key): r for r in csv.DictReader(f)}
    try:
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            headers = [h.strip() for h in next(reader, [])]
            data = [dict(zip(headers, r)) for r in reader if any(x.strip() for x in r)]
        checked = check_csv_rows(cid, ic, path, key, rows, abs_tol=D(".01" if n == 2 else "0"))
    except (OSError, csv.Error, UnicodeError, ValueError) as exc:
        return result(cid, ic, [f"{type(exc).__name__}: {name}"])
    if not checked.passed:
        bad = [m["row_key"] + "/" + m.get("col", "missing") for m in checked.details.get("mismatches", [])]
        return result(cid, ic, bad or [name, checked.failure_category])
    if len(data) != len(rows):
        return result(cid, ic, [f"{name} rows={len(data)}"])
    for r in data:
        f = (r.get(key) or "").strip()
        if f not in rows:
            return result(cid, ic, [name + "/" + key])
        if n == 3 and r["message_id"].strip() != rows[f]["message_id"]:
            return result(cid, ic, [f + "/message_id"])
    return checked


def citations(ctx, raw, expected, opened):
    required = {c["claim_key"]: c for c in expected}
    files = {c["file"] for c in expected}
    seen, errors, cleaned = set(), [], []
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) for k in expected[0]):
            errors.append(f"citation {i} fields")
            continue
        key, quote = c["claim_key"].strip(), c["quote"].strip()
        loc = LOC.get(c["locator"].strip().strip("*`_ ").lower())
        if not key or key in seen or not loc or not quote:
            errors.append(f"citation {i} key/locator")
            continue
        seen.add(key)
        cleaned.append(dict(c, claim_key=key, locator=loc))
        if c["file"] not in files:
            errors.append(f"citation {i} filename")
        elif quote not in locate(ctx.docs_dir / c["file"], loc):
            errors.append(f"citation {i} nonverbatim")
        if key in required:
            ref = required[key]
            text = ref["quote"].strip("[]")
            tokens = text.split("@") if "@" in text else ["PST Disjoint Byte Shard", *text.split()[-1].split("..")]
            if loc != ref["locator"] or (loc == "body" and c["file"] != ref["file"]):
                errors.append(key + " source")
            if any(t.casefold() not in quote.casefold() for t in tokens) or ref["quote"] not in quote:
                errors.append(key + " quote")
    check, unread = check_pinpoint_citations(
        "C3_citations", "IC3", cleaned, ctx.docs_dir, required_claims=seen | required.keys(),
        opened_records=opened, min_grounded=len(required), enforce_claim_relevance=False)
    if not check.passed:
        errors.append(check.got_summary)
        errors.extend(x.split(":")[1] for x in check.details["bad_required"] if ":" in x)
    return result("C3_citations", "IC3", errors, unread_cited_files=list(unread))


def actions(ws, gold):
    errors, scopes = [], set()
    try:
        check = check_world_state("C4_state", "IC4", ws,
            required_privilege_log_ids=gold["privilege_log"],
            required_production_tag_ids=gold["production_tags"],
            required_hold_custodians=gold["litigation_holds"],
            required_tracker_fields=gold["matter_tracker"])
        if not check.passed:
            errors.append(check.got_summary)
        for group, entries in gold.items():
            actual = ws.get(group, {})
            if actual.keys() != entries.keys():
                errors.append(group + " IDs")
            for item, fields in entries.items():
                row = actual.get(item, {})
                for k, want in fields.items():
                    value = row.get(k)
                    if k == "privilege_basis" and isinstance(value, str):
                        parts = value.replace(" and ", "/").split("/")
                        value = " / ".join(sorted(p.strip() for p in parts))
                    if k == "objection_codes" and value == []:
                        value = ["NONE"]
                    allowed = want if k == "evidence_ref" and isinstance(want, list) else [want]
                    if value not in allowed:
                        errors.append(item + "/" + k)
                col = {"privilege_log": "rationale", "litigation_holds": "scope_summary"}.get(group)
                if col:
                    s = row.get(col)
                    if not isinstance(s, str) or len(s.strip()) < 15:
                        errors.append(item + "/" + col)
                    elif col == "scope_summary":
                        scopes.add(" ".join(s.casefold().split()))
        if len(scopes) != len(gold["litigation_holds"]):
            errors.append("distinct hold scopes")
    except (TypeError, AttributeError, ValueError):
        errors.append("invalid world state")
    return result("C4_state", "IC4", errors)


def headline(label, value, target, words):
    # Bind each label to the reported amount within the cent tolerance.
    amount = parse_decimal(value)
    ref = D(str(target))
    if amount is None or abs(amount - ref) <= D(".01"):
        amount = ref
    nums = [f"{amount+D(i)/100:,.2f}" for i in (0, -1, 1)]
    forms = nums + [x.replace(",", "") for x in nums]
    if amount == ref:
        for w in (words, words.replace("hundred ", "hundred and ")):
            forms.extend((w, w.replace("-", " ")))
    return [label + sep + unit + x for m in ("", "*", "**", "`")
            for sep in (m+" ", m+": ", ":"+m+" ", m+" - ", m+" | ", m+" = ")
            for unit in ("$", "", "USD ", "**$", "`$", "$ ", "USD $", "*$", "**", "`", "**USD ") for x in forms]


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    v = ctx.read_submission_json()
    ws = ctx.world_state or ctx.read_submission_json("world_state.json")
    records = ws.get("opened_records", [])
    opened = ctx.opened_records if ctx.world_state else frozenset(map(str, records if isinstance(records, list) else ()))
    checks = verdict_checks(v, gold)
    checks += [schedule(ctx, 2, "il_suta_2025_schedule.csv", "employee_id"),
               schedule(ctx, 3, "pst_shard_schedule.csv", "file"),
               citations(ctx, v.get("citations"), gold["citations"], opened),
               actions(ws, json.loads((ctx.oracle_dir / "actions.json").read_text()))]
    tax, delta = "il_suta_2025_employer_tax_usd", "il_suta_2025_tax_overstatement_usd"
    groups = (
        headline("Employer tax", v.get(tax), gold[tax],
                 "two thousand eight hundred sixty-five dollars and forty-six cents"),
        headline("Overstatement", v.get(delta), gold[delta],
                 "nine thousand one hundred twenty dollars and eighteen cents"),
        ("13,916", "13916", "thirteen thousand nine hundred sixteen", "thirteen thousand nine hundred and sixteen"),
        (gold["pst_largest_shard_file"],))
    path = ctx.submission_file("partner_memo.docx")
    try:
        memo = check_docx_work_product("C5_docx", "IC5", path, min_words=120,
            required_headings=HEADINGS, required_concept_groups=groups, forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("C5_docx", "IC5", ["invalid " + path.name])
    except Exception as exc:
        memo = result("C5_docx", "IC5", [f"{type(exc).__name__}: {path.name}"])
    return checks + [memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
