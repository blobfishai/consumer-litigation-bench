import csv
import json
import re
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, normalize, run_harbor_verifier,
)

BOOK, CO, NY, STATE, PINS, MEMO = ("IC-01", "IC-02", "IC-03", "IC-04", "IC-05", "IC-06")
TRACKER_SOURCE = {"lender_review": "lender_inputs", "monthly_review": "monthly_inputs",
                  "settlement_review": "msa_basis", "bid_review": "monthly_inputs"}


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors) or "ok",
                       failure_category="mismatch" if errors else "")


def tol(k):
    return Decimal("0.01" if k.endswith("_usd") else "0.0001" if k.endswith("_ratio") else "0")


def verdict_checks(data, gold):
    for k, expected in gold.items():
        if k == "citations":
            continue
        cid = CO if k.startswith("co_") else NY if k.startswith("ny_") else BOOK
        # The first figure is the partner memo's budget decision.
        if k == "budget_balance_usd":
            cid = MEMO
        v = data.get(k)
        if k.endswith("_due"):
            day = v.strip() if isinstance(v, str) else ""
            yield check_date_equiv(k, cid, day if len(day) == 10 else None, expected)
        elif isinstance(expected, list):
            ids = v if isinstance(v, list) and all(isinstance(x, str) for x in v) and len(v) == len(expected) else None
            yield check_id_set_match(k, cid, ids, expected)
        elif expected is None or isinstance(expected, str):
            ok = k in data and (v is None if expected is None else normalize(clean(v)) == normalize(expected))
            yield result(k, cid, [] if ok else [k + " missing or incorrect"])
        else:
            n = v if type(v) in (int, float) else None
            yield check_decimal_close(k, cid, n, expected, abs_tol=tol(k))


def schedule(ctx, name, cid, key):
    path = ctx.submission_file(name + "_schedule.csv")
    with (ctx.oracle_dir / path.name).open() as f:
        gold = {r[key]: r for r in csv.DictReader(f)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.reader(f) if any(x.strip() for x in r)]
    except (OSError, UnicodeError, csv.Error) as e:
        return result(name, cid, [f"{type(e).__name__}: {path.name}"])
    cols = {c.strip().casefold(): c.strip() for c in rows[0]} if rows else {}
    diff = cols.keys() ^ next(iter(gold.values())).keys()
    if not rows or diff or len(cols) != len(rows[0]):
        return result(name, cid, ["headers: " + (", ".join(sorted(diff)) or "duplicate")])
    errors = [] if len(rows) == len(gold) + 1 else [f"data rows={len(rows)-1}"]
    for t in sorted({tol(c) for c in cols}):
        target = {i: {cols[k]: v for k, v in r.items() if tol(k) == t} for i, r in gold.items()}
        chk = check_csv_rows(name, cid, path, cols[key], target, abs_tol=t)
        if not chk.passed:
            errors.extend([m["row_key"] + "/" + m.get("col", "missing")
                           for m in chk.details.get("mismatches", [])] or
                          [chk.failure_category + " " + chk.got_summary if chk.failure_category in
                           ("duplicate_key", "malformed_csv_row") else chk.failure_category])
    return result(name, cid, list(dict.fromkeys(errors)))


def clean(v):
    return v.strip(" *`\t\n\r") if isinstance(v, str) else ""


def in_bounds(file, loc):
    if file.endswith(".docx"):
        return re.fullmatch("paragraph:[1-9][0-9]*", loc)
    last, bottom = ("H", 5) if file == "EX_02_workbook.xlsx" else ("N", 15)
    cells = loc.removeprefix("sheet:Sheet1!").split(":")
    return loc.startswith("sheet:Sheet1!") and len(cells) <= 2 and all(
        re.fullmatch("[A-" + last + "][1-9][0-9]?", x) and int(x[1:]) <= bottom for x in cells)


def citations(ctx, raw, gold, opened):
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    files = {c["claim_key"]: c["file"] for c in gold}
    refs, rows, errors = {}, [], []
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not isinstance(c.get("quote"), str):
            errors.append(f"invalid citation {i}")
            continue
        k = clean(c.get("claim_key")).casefold()
        f, loc = c.get("file"), clean(c.get("locator"))
        if not k or k in refs:
            errors.append(f"empty or repeated claim {i}")
            continue
        refs[k] = f
        if f not in files.values() or f != files.get(k, f) or not in_bounds(f, loc):
            errors.append(k + " source or bounds")
            continue
        q = normalize(c["quote"])
        if len(q.split()) < 5:
            errors.append(k + " short quote")
        if any(normalize(t) not in q for t in anchors.get(k, ())):
            errors.append(k + " missing support")
        rows.append(dict(claim_key=k, file=f, locator=loc, quote=c["quote"]))
    # Include supplemental claims in the SDK's required set. Anchors above are conjunctive.
    check, _ = check_pinpoint_citations(
        "pinpoints", PINS, rows, ctx.docs_dir, required_claims=files.keys() | refs.keys(),
        opened_records=opened, min_grounded=len(files), enforce_claim_relevance=False)
    errors.extend(check.details.get("bad_required", []))
    return [check, result("sources", PINS, errors + sorted(files.keys() - refs.keys()))], refs


def actions(ctx, state, refs):
    gold = json.loads((ctx.oracle_dir / "world-state.json").read_text())
    maps = {k: v if isinstance(v, dict) else {} for k, v in state.items() if k in gold}
    yield check_world_state("actions", STATE, {**state, **maps}, required_production_tag_ids=gold["production_tags"],
                            required_hold_custodians=gold["litigation_holds"],
                            required_tracker_fields=gold["matter_tracker"])
    scopes = set()
    for section, entries in gold.items():
        live = maps.get(section, {})
        errors = [] if live.keys() == entries.keys() else [section + " ID set"]
        for name, fields in entries.items():
            row = live.get(name) if isinstance(live.get(name), dict) else {}
            for k, expected in fields.items():
                v = row.get(k)
                if k in ("status", "bates_group", "responsiveness"):
                    v = clean(v).upper()
                if k == "evidence_ref":
                    v = clean(v)
                    if v != refs.get(TRACKER_SOURCE[name]):
                        errors.append(name + "/citation file")
                if v != expected:
                    errors.append(name + "/" + k)
            if section == "litigation_holds":
                text = normalize(clean(row.get("scope_summary")))
                if len(text) < 15 or text in scopes:
                    errors.append(name + "/scope_summary")
                scopes.add(text)
        yield result(section, STATE, errors)


def headline(label, amount, words):
    forms = [str(amount), f"{amount:,}", words, words.replace("-", " "), words.replace("-", "‑")]
    forms += [v.replace("hundred ", "hundred and ") for v in forms[2:]]
    forms += [v.replace("thousand ", "thousand, ") for v in forms[2:]]
    return tuple(label + sep + prefix + v for v in forms
                 for sep in (" ", ": ", " - ", "** ", "* ", "` ", " (", " | ")
                 for prefix in ("", "$", "$ ", "USD ", "USD $", "US$", "**$", "*$", "`$", "**", "*", "`", "**USD "))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    data = ctx.read_submission_json()
    checks = list(verdict_checks(data, gold))
    checks += [schedule(ctx, "partner_reconciliation", BOOK, "key"),
               schedule(ctx, "co_exempt_classification", CO, "role"),
               schedule(ctx, "ny_esign_instrument", NY, "instrument")]
    # Only bundled offline examples have a trusted state snapshot. Live state comes from MCP.
    state, opened = ctx.world_state, ctx.opened_records
    bundled = (ctx.submission_dir == ctx.tests_dir.parent / "solution" or
               ctx.submission_dir.parent == ctx.tests_dir / "fixtures")
    if bundled and not state:
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(state.get("opened_records", []))
    pins, refs = citations(ctx, data.get("citations"), gold["citations"], opened)
    checks.extend(actions(ctx, state, refs))
    checks.extend(pins)
    groups = (headline("Budget balance", gold["budget_balance_usd"], "twenty-nine thousand five hundred fifteen"),
              headline("Compensation", gold["compensation_usd"], "forty-five thousand nine hundred sixty-seven"),
              headline("Colorado", gold["co_raise_usd"], "sixteen thousand four hundred fifty-two"))
    path = ctx.submission_file("partner_memo.docx")
    try:
        memo = check_docx_work_product(
            "memo", MEMO, path, min_words=120,
            required_headings=("Budget balance", "Compensation", "Colorado", "New York", "Controls"),
            required_concept_groups=groups, forbidden_phrases=(), check_prose_coherence=False)
        if memo.failure_category == "corrupt_artifact":
            memo = result("memo", MEMO, ["invalid " + path.name])
    except (SyntaxError, OSError, ValueError, LookupError) as e:
        memo = result("memo", MEMO, [f"{type(e).__name__}: {path.name}"])
    return checks + [memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
