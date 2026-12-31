"""Collections, filing and billing review."""
import csv
import json
import re
from dataclasses import replace
from decimal import Decimal
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, check_csv_rows, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, locate,
    run_harbor_verifier,
)

TOL = Decimal("0.02")
TRACK = {"approved_invoices": "approval", "ny_authorized_llcs": "caption", "unpaired_signers": "agreement"}


def issue_result(key, clause, issues):
    return CheckResult(key, clause, not issues, got_summary=", ".join(issues[:10]) or "ok",
                       failure_category="mismatch" if issues else "")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [[v.strip() for v in r] for r in csv.reader(f) if any(v.strip() for v in r)]


def schedule(ctx, name, clause):
    path = ctx.submission_file(name)
    header, *data = rows(ctx.oracle_dir / name)
    key = header[0]
    issues = []
    try:
        titles, *records = rows(path)
        if sorted(titles) != sorted(header):
            issues.append("headers")
        if len(records) != len(data):
            issues.append("row count")
        if clause == "IC1":
            awards = [r for r in data if r[1]]
            groups = [("tranches", clause, awards, header[1:3], 0),
                      ("accruals", clause, awards, header[3:5], TOL),
                      ("alternate_payoffs", clause, awards, ["alternate_payoff_usd"], TOL),
                      ("exceptions", "IC3", [r for r in data if not r[1]], header[1:], 0)]
        else:
            groups = [("fees", clause, data, header[1:3], 0),
                      ("coverage", clause, data, ["filing_required"], 0),
                      ("scenario_filings", clause, data, ["scenario_filing"], 0),
                      ("client_shortfalls", "IC3", data, ["shortfall_usd"], 0)]
        for label, cid, subset, cols, tol in groups:
            expected = {r[0]: {c: r[header.index(c)] for c in cols} for r in subset}
            result = check_csv_rows(label, cid, path, key, expected, abs_tol=tol)
            errors = result.details.get("mismatches", [])
            if errors:
                reasons = [e["row_key"] + "/" + e.get("col", "missing") for e in errors[:6]]
                result = replace(result, got_summary=", ".join(reasons))
            yield result
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        issues.append(f"{type(exc).__name__}: {path.name}")
    yield issue_result(key + "_layout", clause, issues)


def plain(x):
    return x.strip("*` \t\r\n") if isinstance(x, str) else ""


def pins(ctx, submitted, gold, anchors, opened, refs):
    files = {r["claim_key"]: r["file"] for r in gold}
    subjects = {r["claim_key"]: r["quote"].casefold() for r in gold
                if r["claim_key"] in ("agreement", "questionnaire")}
    bounds = {files["income"]: ("G", 48), files["account"]: ("R", 241),
              files["agreement"]: ("O", 241), files["questionnaire"]: ("N", 241)}
    errors, cites = [], []
    if not isinstance(submitted, list) or not submitted:
        errors.append("missing citations array")
        submitted = []
    for i, c in enumerate(submitted):
        c = c if isinstance(c, dict) else {}
        k, f, loc = [plain(c.get(p)) for p in ("claim_key", "file", "locator")]
        q = c.get("quote")
        if not k or k in refs or not isinstance(q, str) or not q.strip():
            errors.append(f"citation {i+1} fields or duplicate")
            continue
        refs[k] = f + "@" + loc
        if f not in files.values() or f != files.get(k, f):
            errors.append(k + " exhibit")
            continue
        if f.endswith(".xlsx"):
            m = re.fullmatch(r"sheet:[^!]+!([A-R])([1-9][0-9]{0,2})(?::([A-R])([1-9][0-9]{0,2}))?", loc)
            col, last = bounds[f]
            if not m or int(m[2]) > last or not m[1] <= (m[3] or m[1]) <= col or m[4] not in (None, m[2]):
                errors.append(k + " range")
                continue
        elif not re.fullmatch(r"(?:page|paragraph):[1-9][0-9]*", loc):
            errors.append(k + " locator")
            continue
        span = locate(ctx.docs_dir / f, loc)
        quote = " ".join(q.casefold().split())
        if quote not in " ".join(span.casefold().split()):
            errors.append(k + " verbatim")
        if not all(any(t in quote for t in group.split("|")) for group in anchors.get(k, ())):
            errors.append(k + " missing claim support")
        if k in subjects and (quote != subjects[k] or quote != span.partition("\n")[0].casefold()):
            errors.append(k + " base subject")
        cites.append(dict(claim_key=k, file=f, locator=loc, quote=q))
    yield issue_result("support", "IC5", errors)
    result, _ = check_pinpoint_citations("citations", "IC5", cites, ctx.docs_dir,
        required_claims=set(files) | set(refs), opened_records=opened,
        min_grounded=len(files), enforce_claim_relevance=False)
    if not result.passed:
        bad = result.details.get("bad_required", [])
        result = replace(result, got_summary=result.got_summary + " " + ", ".join(bad[:3]))
    yield result


def actions(state, expected, refs):
    tags, holds, tracker = "production_tags", "litigation_holds", "matter_tracker"
    yield check_world_state("actions", "IC4", state, required_production_tag_ids=expected[tags],
        required_hold_custodians=expected[holds], required_tracker_fields=expected[tracker])
    scopes = set()
    for group in (tags, holds, tracker):
        actual = state[group] if isinstance(state.get(group), dict) else {}
        errors = [] if actual.keys() == expected[group].keys() else ["IDs"]
        for key, entry in expected[group].items():
            item = actual[key] if isinstance(actual.get(key), dict) else {}
            for field, value in entry.items():
                got = item.get(field)
                if field == "scope_summary":
                    scope = " ".join(str(got or "").casefold().split())
                    if len(scope) >= 15 and scope not in scopes and isinstance(got, str):
                        scopes.add(scope)
                        continue
                elif field == "evidence_ref":
                    claim = TRACK[key]
                    if "@".join(map(plain, plain(got).split("@"))) == refs.get(claim):
                        continue
                elif got == value:
                    continue
                errors.append(key + "/" + field)
        yield issue_result(group, "IC4", errors)


def headline(title, values):
    forms = sorted(set(values) | {v.replace("-", " ") for v in values})
    return tuple(title + sep + unit + value
                 for sep in (" ", ": ", " - ", " | ", "-", " (", "** ", "**: ", " **", ": **", " - **")
                 for unit in ("", "$", "usd ", "usd $", "$ ", "us$") for value in forms)


def grade_task(ctx):
    def oracle(name):
        return json.loads((ctx.oracle_dir / (name + ".json")).read_text(encoding="utf-8"))

    state, opened = ctx.world_state, ctx.opened_records
    # Live submissions cannot supply their own state.
    sub = ctx.submission_dir
    local = sub == ctx.tests_dir.parent / "solution" or sub.parent == ctx.tests_dir / "fixtures"
    if local and not state:
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(state.get("opened_records", []))
    gold, v = oracle("verdict"), ctx.read_submission_json()
    checks, refs = [], {}
    for k, value in gold.items():
        if k == "citations":
            continue
        cid = "IC3" if value is None else {"nj": "IC1", "ny": "IC2"}.get(k[:2], "IC3")
        got = v.get(k)
        if value is None:
            result = issue_result(k, cid, [] if k in v and got is None else ["expected explicit null"])
        elif k == "abstentions":
            if isinstance(got, list) and all(isinstance(x, str) and x.strip() for x in got):
                result = check_id_set_match(k, cid, got, value)
                if result.passed and len(got) != len(value):
                    result = issue_result(k, cid, ["duplicate abstention"])
            else:
                result = issue_result(k, cid, ["expected array of field names"])
        elif k == "nj_rates_pct":
            ok = isinstance(got, list) and all(type(x) in (int, float) for x in got) and sorted(got) == value
            result = issue_result(k, cid, [] if ok else ["incorrect or missing rate set"])
        else:
            number = got if type(got) in (int, float) else None
            tol = TOL if k in ("nj_interest_usd", "nj_alternate_payoff_usd") else 0
            result = check_decimal_close(k, cid, number, value, abs_tol=tol)
        checks.append(result)
    checks.extend(schedule(ctx, "nj_judgment_interest_schedule.csv", "IC1"))
    checks.extend(schedule(ctx, "ny_llc_filing_schedule.csv", "IC2"))
    checks.extend(pins(ctx, v.get("citations"), gold["citations"], oracle("anchors"), opened, refs))
    checks.extend(actions(state, oracle("world_state"), refs))
    titles = oracle("headlines")
    doc = ctx.submission_file("deliverable_markdown.docx")
    advice = check_docx_work_product("advice", "IC5", doc, min_words=120,
        required_headings=tuple(titles), forbidden_phrases=(),
        required_concept_groups=tuple(headline(h, forms) for h, forms in titles.items()))
    if advice.failure_category == "corrupt_artifact":
        advice = replace(advice, got_summary=f"Invalid DOCX: {doc.name}")
    checks.append(advice)
    return checks


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
