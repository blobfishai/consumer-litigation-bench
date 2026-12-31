import csv
import json
import re
from dataclasses import replace
from decimal import Decimal
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=" | ".join(errors[:12]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def canon(value):
    words = re.findall("[a-z0-9]+", str(value).casefold())
    return " ".join(words).replace("l l c", "llc").replace("of the initial", "of initial")


def tolerance(key):
    if key in ("il_suta_usd", "suta_usd"):
        return Decimal("0.05")
    if key.endswith("_usd") and key not in ("fee_usd", "ny_fee_usd", "il_wage_base_usd"):
        return Decimal("0.01")
    return Decimal(0)


def finding(key, value, expected):
    clause = "C2" if key.startswith("ny_") else "C3" if key.startswith("il_") else "C1"
    if key.endswith("_date"):
        return check_date_equiv(key, clause, value, expected)
    if type(expected) in (float, int):
        return check_decimal_close(key, clause, value, expected, abs_tol=tolerance(key))
    if type(expected) is bool:
        ok = value is expected
    else:
        normalized = canon(value)
        if key == "waiver_authority":
            normalized = normalized.removeprefix("a ").removeprefix("the ")
        if key == "waiver_consent":
            normalized = normalized.removesuffix(" consent")
        ok = isinstance(value, str) and normalized == canon(expected)
    return result(key, clause, [] if ok else [key + " incorrect or missing"])


def schedule(key, clause, gold, data, errors):
    expected = {canon(r[key]): r for r in gold}
    ids = []
    data = data if isinstance(data, list) else []
    if len(data) != len(gold):
        errors.append(f"expected {len(gold)} records, got {len(data)}")
    for i, row in enumerate(data, 1):
        if not isinstance(row, dict) or set(row) != set(gold[0]) or not isinstance(row[key], str):
            errors.append(f"record {i} wrong fields")
            continue
        label = canon(row[key])
        if not label or label in ids:
            errors.append(f"record {i} empty or duplicate {key}")
            continue
        ids.append(label)
        for col, val in expected.get(label, {}).items():
            if col != key and not check_decimal_close(col, clause, row[col], val, abs_tol=tolerance(col)).passed:
                errors.append(f"{label} wrong {col}")
    return [result(key + "_schedule", clause, errors),
            check_id_set_match(key + "_roster", clause, ids, expected)]


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        head, *body = [r for r in csv.reader(stream, skipinitialspace=True) if any(x.strip() for x in r)]
    keys = [v.strip().casefold() for v in head]
    if len(keys) != len(set(keys)):
        raise ValueError
    return [dict(zip(keys, r, strict=True)) for r in body]


def csv_schedule(ctx, name, clause):
    gold = rows(ctx.oracle_dir / name)
    try:
        data = rows(ctx.submission_file(name))
        errors = []
    except (ValueError, OSError, csv.Error) as exc:
        data, errors = [], [f"{type(exc).__name__}: {name}"]
    return schedule(next(iter(gold[0])), clause, gold, data, errors)


def plain(text):
    text = str(text).strip()
    while text and text[0] in "*`":
        width = len(text) - len(text.lstrip(text[0]))
        if text.count(text[0]) != 2 * width or not text.endswith(text[:width]):
            break
        text = text[width:-width].strip()
    return text


def locator(text):
    token = re.sub(r"^([`*]+)(sheet|paragraph):\1", r"\2:", plain(text))
    kind, sep, address = token.partition(":")
    return plain(kind) + sep + "!".join(plain(part) for part in plain(address).split("!"))


def evidence(ctx, raw, refs):
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    seen, cleaned, errors = {}, [], []
    for i, p in enumerate(raw if isinstance(raw, list) else [], 1):
        if not isinstance(p, dict) or not all(isinstance(p.get(f), str) and p[f].strip()
                for f in ("claim_key", "file", "locator", "quote")):
            errors.append(f"invalid citation {i}")
            continue
        k, file, loc = plain(p["claim_key"]).casefold(), plain(p["file"]), locator(p["locator"])
        if not k or k in seen:
            errors.append(f"empty or duplicate claim {i}")
            continue
        seen[k] = file + "@" + loc
        syntax = ("sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]{0,6}" if file.endswith(".xlsx")
                  else "paragraph:[1-9][0-9]*")
        if file not in refs.values() or (k in refs and file != refs[k]):
            errors.append(k + " wrong exhibit")
            continue
        if not re.fullmatch(syntax, loc):
            errors.append(k + " invalid locator")
            continue
        quote = " ".join(p["quote"].casefold().split())
        if any(t.casefold() not in quote for t in anchors.get(k, [])):
            errors.append(k + " missing cited evidence")
        cleaned.append(dict(claim_key=k, file=file, locator=loc, quote=p["quote"]))
    errors.extend("missing " + k for k in sorted(refs.keys() - seen.keys()))
    check, _ = check_pinpoint_citations(
        "pinpoints", "C5", cleaned, ctx.docs_dir, required_claims=refs.keys() | seen.keys(),
        opened_records=ctx.opened_records, min_grounded=len(refs), enforce_claim_relevance=False)
    bad = check.details.get("bad_required", [])
    return seen, [result("citation_sources", "C5", errors),
                  replace(check, got_summary=" ".join([check.got_summary, *bad]))]


def tracker(ctx, seen, pins):
    fields = {"closing": "conversion", "ny_llcta": "parties", "il_suta": "salary"}
    expected = {p["claim_key"]: p["file"] + "@" + p["locator"] for p in pins}
    data = ctx.world_state.get("matter_tracker")
    data = data if isinstance(data, dict) else {}
    errors = []
    for field, claim in fields.items():
        entry = data.get(field)
        if not isinstance(entry, dict) or entry.get("matter_field") != field:
            errors.append(field + " missing or misassigned")
            continue
        if plain(entry.get("status")).casefold() != "open":
            errors.append(field + " status")
        file, sep, loc = plain(entry.get("evidence_ref")).partition("@")
        ref = plain(file) + sep + locator(loc)
        if plain(file) not in ctx.opened_records or ref != expected[claim] or ref != seen.get(claim):
            errors.append(field + " evidence_ref")
    state = dict(ctx.world_state, matter_tracker=data)
    return [check_world_state("c4_track", "C4", state, required_tracker_fields=fields),
            result("tracker_entries", "C4", errors)]


def headlines(state, amounts):
    return [state + sep + style + currency + value
            for value in amounts for sep in (" ", " - ", ": ", " — ", " – ", "** ", "* ", "` ")
            for style in ("", "**", "`", "*") for currency in ("$", "", "usd ", "usd $", "$ ", "us$")]


def memo(ctx, gold):
    ny, il = gold["ny_budget_usd"], gold["il_suta_usd"]
    ny_forms = [str(ny), f"{ny - .01:.2f}", "one hundred fifty", "one hundred and fifty"]
    il_forms = ["two thousand forty-seven", "two thousand forty seven",
                "two thousand and forty-seven", "two thousand and forty seven"]
    for cents in range(-5, 6):
        value = il + cents / 100
        il_forms.extend((f"{value:.2f}", f"{value:,.2f}"))
    path = ctx.submission_file("diligence_memo.docx")
    try:
        return check_docx_work_product(
            "c5_memo", "C5", path, min_words=120, required_headings=("Closing", "New York", "Illinois"),
            required_concept_groups=(headlines("New York", ny_forms), headlines("Illinois", il_forms)),
            forbidden_phrases=())
    except Exception as exc:
        return result("c5_memo", "C5", [f"{type(exc).__name__}: {path.name}"])


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    # Never trust a snapshot from a live submission.
    sub, tests = ctx.submission_dir, ctx.tests_dir
    if not ctx.world_state and (sub == tests.parent / "solution" or sub.parent == tests / "fixtures"):
        ws = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=ws, opened_records=frozenset(ws.get("opened_records", [])))
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    submitted = ctx.read_submission_json("verdict.json")
    sources = json.loads((ctx.oracle_dir / "sources.json").read_text())
    missing = ["unopened " + f for f in sources["funding"] if f not in ctx.opened_records]
    checks = schedule("participant", "C1", gold["funding"], submitted.get("funding"), missing)
    for k, v in gold.items():
        if k in ("citations", "funding"):
            continue
        answer = finding(k, submitted.get(k), v)
        unread = sorted(set(sources.get(k, ())) - ctx.opened_records)
        if unread:
            answer = replace(answer, passed=False, score=0, failure_category="grounding",
                             got_summary="unopened source for " + k + " " + ", ".join(unread))
        checks.append(answer)
    checks.extend(csv_schedule(ctx, "ny_llcta_entities.csv", "C2"))
    checks.extend(csv_schedule(ctx, "il_suta_2025.csv", "C3"))
    pins = gold["citations"]
    refs = {p["claim_key"]: p["file"] for p in pins}
    seen, citations = evidence(ctx, submitted.get("citations"), refs)
    return checks + tracker(ctx, seen, pins) + citations + [memo(ctx, gold)]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
