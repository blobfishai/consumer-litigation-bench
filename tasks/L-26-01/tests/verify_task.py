import csv
import json
import re
import sys
from decimal import Decimal as D
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_decimal_close, check_docx_work_product,
    check_pinpoint_citations, check_world_state, parse_decimal, run_harbor_verifier,
)


def report(name, clause, bad):
    return CheckResult(name, clause, not bad, got_summary=", ".join(bad) or "ok",
                       failure_category="mismatch" if bad else "")


def plain(x):
    if isinstance(x, str) and re.fullmatch(r"[+-]?[0-9]+(?:[.][0-9]+)?", x):
        return parse_decimal(x)


def close(got, want, tol=".01"):
    return check_decimal_close("value", "IC1", got, want, abs_tol=D(tol)).passed


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return [list(map(str.strip, r)) for r in csv.reader(stream, strict=True) if "".join(r).strip()]


def schedule(ctx, name, clause, v):
    path = ctx.submission_file(name)
    head, *ref = rows(ctx.oracle_dir / name)
    try:
        header, *data = rows(path)
    except (OSError, ValueError, csv.Error) as exc:
        return report(name, clause, [f"{type(exc).__name__}: {path.name}"])
    header = [s.lower() for s in header]
    if sorted(header) != sorted(head) or any(len(row) != len(head) for row in data):
        return report(name, clause, ["headers or row width"])
    table = {row[header.index(head[0])].upper(): dict(zip(header, row)) for row in data}
    if len(data) != len(ref) or table.keys() != {r[0] for r in ref}:
        return report(name, clause, ["missing, duplicate or extra ID"])
    bad = []
    for key, *wanted in ref:
        row = table[key]
        wide = 10 if key == "J-4" else ".02"
        tol = dict(days=0, entry_rate_pct=0, rate_pct=0, shortfall=0, interest=wide, payoff=wide)
        for k, want in zip(head[1:], wanted):
            if k == "enforceable":
                ok = row[k].lower() == want
            else:
                row[k] = plain(row[k])
                ok = close(row[k], want, tol.get(k, ".01"))
            if not ok:
                bad.append(f"{key}.{k}")
    if bad or None in v.values():
        return report(name, clause, bad)

    def total(k):
        return sum(r[k] for r in table.values())

    if clause == "IC3":
        loss = 4 * 15000 + 3 * 25000 - total("retained_goodwill")
        assets, debt = v["entity_assets"], v["entity_liabilities"]
        sums = dict(colossal_commissions=table["SD"]["pay"], goodwill_write_down=loss,
                    adjusted_assets=assets - loss, adjusted_equity=assets - loss - debt)
        if v["dc_shortfall"] != total("shortfall"):
            bad.append("total shortfall")
        write = v["goodwill_write_down"]
        if not close(v["adjusted_assets"], assets - write):
            bad.append("impairment vs assets")
        if any(not close(v["adjusted_equity"], x) for x in (v["adjusted_assets"] - debt, v["entity_equity"] - write)):
            bad.append("adjusted balance")
    else:
        sums = dict(nj_interest=total("interest"), nj_payoff=total("payoff"))
        sources = ("affiliate_revenue", "colossal_balance", "entity_liabilities", "mortgage_principal")
        for (key, *_), k in zip(ref, sources):
            row = table[key]
            sums[k] = row["principal"]
            if not close(row["payoff"], sums[k] + row["interest"]):
                bad.append(f"{key} payoff sum")
    bad += [k + " vs schedule" for k, x in sums.items() if not close(v[k], x)]
    return report(name, clause, bad)


def locator(file, raw, bounds, tracker=False):
    loc = raw.strip().strip("*`_").strip()
    if file not in bounds:
        return loc if re.fullmatch("page:[1-9][0-9]*|body|header:[A-Za-z-]+", loc) else ""
    sheet, col, last = bounds[file]
    addr = r"[$]?([A-Z])[$]?([1-9][0-9]?)"
    m = re.fullmatch(f"sheet:(?:{sheet}|'{sheet}')!{addr}(?::{addr})?", loc)
    if not m:
        return ""
    left, top, right, bottom = m.groups()
    start, end, right = int(top), int(bottom or top), right or left
    if tracker:
        area = (ord(right) - ord(left) + 1) * (end - start + 1)
        return left <= "B" <= right and start <= 3 and end >= 4 and area <= 25
    if not (left <= right <= col and start <= end <= last):
        return ""
    return loc.replace("'", "").replace("$", "")


def evidence(ctx, raw, files, anchors, bounds):
    bad, pins = [], {}
    fields = ("claim_key", "file", "locator", "quote")
    for i, item in enumerate(raw if isinstance(raw, list) else [], 1):
        if not isinstance(item, dict) or any(not isinstance(item.get(k), str) for k in fields):
            bad.append(f"citation {i} format")
            continue
        key, file = item["claim_key"].strip().casefold(), item["file"].strip(" *`")
        loc = locator(file, item["locator"], bounds)
        if not key or key in pins or file not in files.values() or not loc:
            bad.append(f"citation {i} key, file or locator")
            continue
        pins[key] = dict(zip(fields, (key, file, loc, item["quote"])))
        if key in files:
            quote = " ".join(item["quote"].casefold().split())
            if file != files[key] or not all(any(s in quote for s in a.split("|")) for a in anchors[key]):
                bad.append(f"{key} source or content")
    bad += [k + " missing" for k in files if k not in pins]
    grounding, _ = check_pinpoint_citations(
        "grounding", "IC5", list(pins.values()), ctx.docs_dir, required_claims=files.keys() | pins.keys(),
        opened_records=ctx.opened_records, min_grounded=len(files), enforce_claim_relevance=False)
    return [report("pinpoints", "IC5", bad), grounding]


def actions(ctx, files, bounds, gold, v, spec):
    state, bad = ctx.world_state, []
    holds, field = "litigation_holds", "adjusted_equity"
    base = check_world_state("actions", "IC4", state, required_production_tag_ids=spec["production_tags"],
                             required_hold_custodians=spec[holds], required_tracker_fields=[field])
    if any(state.get(k) for k in ("sent_emails", "prohibited_emails_sent", "privilege_log", "privilege_log_entries")):
        bad.append("mail or privilege log")
    scopes = set()
    for group, records in spec.items():
        actual = state.get(group) or {}
        if set(actual) != set(records):
            bad.append(group)
        for key, fields in records.items():
            row = actual.get(key) or {}
            bad.extend(f"{key} {k}" for k in fields if row.get(k) != fields[k])
            if group == holds:
                text = row.get("scope_summary")
                scope = " ".join(text.casefold().split()) if isinstance(text, str) else ""
                if len(scope) < 15 or scope in scopes:
                    bad.append(f"{key} scope")
                scopes.add(scope)
    entry = (state.get("matter_tracker") or {}).get(field) or {}
    status = plain(entry.get("status"))
    if not close(status, gold[field]) or not close(v[field], status):
        bad.append("tracker equity")
    file, _, loc = str(entry.get("evidence_ref")).partition("@")
    if file.strip(" *`") != files["entity"] or not locator(files["entity"], loc, bounds, True):
        bad.append("tracker evidence")
    return [base, report("action_values", "IC4", bad)]


def headline(label, amounts, marks, links):
    joins = {j + g for m in marks for link in links for j in (link + m, m + link) for g in (" ", "")}
    return (label + s + a for s in sorted({j + m for j in joins for m in marks}) for a in amounts)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    raw, v = ctx.read_submission_json(), {}

    def read(name):
        return json.loads((ctx.oracle_dir / (name + ".json")).read_text())

    gold, (anchors, bounds), rules = read("verdict"), read("anchors"), read("fields")
    files = {c["claim_key"]: c["file"] for c in gold.pop("citations")}
    groups = {c: [] for c in rules}
    for clause, fields in rules.items():
        for k, tol in fields.items():
            got, want = raw.get(k), gold[k]
            if type(want) is bool:
                ok = got is want
            elif isinstance(want, str):
                ok = isinstance(got, str) and got.strip().lower() == want.lower()
            else:
                v[k] = parse_decimal(got) if type(got) in (int, float) else None
                ok = close(v[k], want, tol)
            if not ok:
                groups[clause].append(k + (" needs number" if k in v and v[k] is None else ""))
    if None not in v.values() and not close(v["entity_equity"], v["entity_assets"] - v["entity_liabilities"]):
        groups["IC1"].append("book balance")
    checks = [report(c[1:], c, e) for c, e in groups.items()]
    checks += [schedule(ctx, "nj_payoffs.csv", "IC2", v), schedule(ctx, "dc_covenants.csv", "IC3", v)]
    checks += actions(ctx, files, bounds, gold, v, read("actions"))
    checks += evidence(ctx, raw.get("citations"), files, anchors, bounds)
    layout = read("headlines")
    checks.append(check_docx_work_product(
        "memo", "IC5", ctx.submission_file("memorandum.docx"), min_words=120,
        required_headings=("Record review", "New Jersey", "District of Columbia"),
        check_prose_coherence=False, forbidden_phrases=(),
        required_concept_groups=(
            *(headline(k, a, layout["marks"], layout["links"]) for k, a in layout["amounts"].items()),
            *((s, s.replace("_", "\\_")) for s in ("EX_07_workbook", "EX_05_record")))))
    return checks


if __name__ == "__main__":
    args, here = sys.argv, Path(__file__).resolve().parent
    if "--submission-dir" in args and "--world-state" not in args:
        sub = Path(args[args.index("--submission-dir") + 1]).resolve()
        if sub == here.parent / "solution" or sub.parent == here / "fixtures":
            args += ["--world-state", str(sub / "world_state.json")]
    run_harbor_verifier(grade_task)
