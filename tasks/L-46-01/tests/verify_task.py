import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def test(key, clause, issues):
    return CheckResult(key, clause, not issues, got_summary=", ".join(issues[:15]) or "ok",
                       failure_category="mismatch" if issues else "")


def mapping(value):
    return value if isinstance(value, dict) else {}


def array(value):
    return value if isinstance(value, list) else []


def number(value):
    return value if type(value) in (int, float) else None


def clean(value):
    return str(value).strip(" *`\t\n\r")


def schedules(ctx, name, key, clause, groups):
    path = ctx.submission_file(name)
    try:
        with (ctx.oracle_dir / name).open() as f:
            rows = {r[key]: r for r in csv.DictReader(f)}
        issues, data = [], []
        if path.is_file():
            with path.open(encoding="utf-8-sig", newline="") as f:
                data = [r for r in csv.reader(f) if any(c.strip() for c in r)]
        if not data or {s.strip() for s in data[0]} != set(next(iter(rows.values()))):
            issues.append("headers")
        if len(data) != len(rows) + 1:
            issues.append("row count")
        yield test(key + "_layout", clause, issues)
        for cols, tol, intent in groups:
            expected = {k: {c: r[c] for c in cols.split()} for k, r in rows.items()}
            result = check_csv_rows(key + "_" + cols.split()[0], intent, path, key,
                                    expected, abs_tol=tol)
            if result.details.get("mismatches"):
                result = replace(result, got_summary=result.got_summary + " " + str(result.details["mismatches"][:5]))
            yield result
    except (ValueError, OSError, csv.Error) as exc:
        yield test(key + "_file", clause, [f"{type(exc).__name__}: {path.name}"])


def workspace(state, expected, refs):
    tags, log, holds, tracker = "production_tags", "privilege_log", "litigation_holds", "matter_tracker"
    tables = {k: mapping(state.get(k)) for k in (tags, log, holds, tracker)}
    yield check_world_state("workspace", "IC-04", {**state, **tables},
                            required_production_tag_ids=expected[tags], required_privilege_log_ids=expected[log],
                            required_hold_custodians=expected[holds], required_tracker_fields=expected[tracker])
    scopes = set()
    for name, table in tables.items():
        issues = ["unexpected IDs"] if table.keys() - expected[name].keys() else []
        for key, target in expected[name].items():
            entry = mapping(table.get(key))
            for field, want in target.items():
                got = entry.get(field)
                if field == "scope_summary":
                    summary = " ".join(got.casefold().split()) if isinstance(got, str) else ""
                    ok = len(summary) >= 15 and summary not in scopes
                    scopes.add(summary)
                elif field == "rationale":
                    ok = isinstance(got, str) and bool(got.strip())
                elif field == "evidence_ref":
                    claim = {"funding_release": "funding_awards", "disclosure_minimum": "enrollment",
                             "catchup_repair": "catchup"}[key]
                    file, _, loc = clean(got).partition("@")
                    ok = clean(file) + "@" + clean(loc) == refs.get(claim)
                else:
                    ok = got == want
                if not ok:
                    issues.append(f"{key}.{field}")
        yield test(name, "IC-04", issues)


def in_bounds(file, loc, bounds):
    if file not in bounds:
        return re.fullmatch(r"(?:page|row|paragraph|table:[0-9]+:row):[0-9]+|body|header:.+", loc)
    m = re.fullmatch(r"sheet:(.+)!([A-Za-z])([1-9][0-9]{0,6})(?::([A-Za-z])([1-9][0-9]{0,6}))?", loc)
    if not m:
        return False
    tab, x, y, x2, y2 = m.groups()
    cols, rows = bounds[file].get(tab, (0, 0))
    left, right = ord(x.upper()), ord((x2 or x).upper())
    top, bottom = int(y), int(y2 or y)
    return (left <= right <= 64 + cols and top <= bottom <= rows
            and (right - left + 1) * (bottom - top + 1) <= 25)


def citations(ctx, raw, opened, evidence):
    claims = evidence["claims"]
    refs, items, issues = {}, [], []
    for i, row in enumerate(array(raw)):
        if not all(isinstance(mapping(row).get(k), str) and row[k].strip()
                   for k in ("claim_key", "file", "locator", "quote")):
            issues.append(f"invalid citation {i}")
            continue
        key, file = row["claim_key"].strip(), row["file"].strip()
        loc = clean(row["locator"])
        quote = " ".join(row["quote"].casefold().split())
        if key in refs:
            issues.append("duplicate " + key)
        refs[key] = file + "@" + loc
        if not in_bounds(file, loc, evidence["bounds"]):
            issues.append("locator " + key)
            continue
        if key in claims:
            source, alternatives = claims[key]
            if file != source or not any(all(t.casefold() in quote for t in terms) for terms in alternatives):
                issues.append("evidence " + key)
        items.append(dict(row, locator=loc))
    issues.extend("missing " + k for k in sorted(claims.keys() - refs.keys()))
    result, _ = check_pinpoint_citations(
        "pinpoints", "IC-05", items, ctx.docs_dir, required_claims=set(claims) | set(refs),
        opened_records=opened, min_grounded=len(claims), enforce_claim_relevance=False)
    if not result.passed:
        result = replace(result, got_summary=result.got_summary + " " + str(result.details.get("bad_required", [])[:5]))
    return [result, test("claim_support", "IC-05", issues)], refs


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    def oracle(name):
        return json.loads((ctx.oracle_dir / name).read_text())

    state, opened = ctx.world_state, ctx.opened_records
    # Only bundled examples supply offline state.
    local = (ctx.submission_dir == ctx.tests_dir.parent / "solution" or
             ctx.submission_dir.parent == ctx.tests_dir / "fixtures")
    if local and not state:
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(array(state.get("opened_records")))

    v, gold = ctx.read_submission_json(), oracle("verdict.json")
    results = []
    for key, want in gold.items():
        if isinstance(want, list):
            continue
        clause = "IC-03" if key.startswith("ny_") else "IC-01"
        if key in ("interest_total", "payoff_total", "accrual_days"):
            clause = "IC-02"
        got = v.get(key)
        if key == "archive_minimum_end":
            results.append(check_date_equiv(key, "IC-03", got, want))
        elif isinstance(want, int):
            ok = type(got) is int and got == want
            results.append(test(key, clause, [] if ok else [f"expected {want}, got {got!r}"]))
        else:
            tol = .02 if clause == "IC-02" else .01
            results.append(check_decimal_close(key, clause, number(got), want, abs_tol=tol))

    for name, ident in (("judgments", "account"), ("consent_quotes", "version"), ("catchup_adjustments", "event")):
        lines = array(v.get(name))
        actual = {str(mapping(r).get(ident)): mapping(r) for r in lines}
        base = "adjustment_usd" if ident == "event" else "principal"
        errors = [] if len(lines) == len(gold[name]) else ["row count"]
        for row in gold[name]:
            acc = row[ident]
            charge = []
            for key, want in row.items():
                if key == ident:
                    continue
                got = number(actual.get(acc, {}).get(key))
                clause = "IC-01" if key == base else "IC-02"
                if key == base and got is None:
                    errors.append(acc + "." + base)
                tol = .02 if key in ("interest", "payoff") else 0
                if name == "judgments" and key == "principal":
                    tol = .01
                result = check_decimal_close(acc + "_" + key, clause, got, want, abs_tol=tol)
                # Grade rates with their dollar charge.
                if key.endswith("_pct") or key == "interest":
                    if not result.passed:
                        charge.append(f"{key} expected {want}, got {got}")
                else:
                    results.append(result)
            if "interest" in row:
                results.append(test(acc + "_interest", "IC-02", charge))
        results.append(test(name, "IC-01", errors))
    results.extend(schedules(ctx, "nj_payoff.csv", "account", "IC-02",
                             [("principal", .01, "IC-01"), ("rate_pct", 0, "IC-02"),
                              ("interest payoff", .02, "IC-02")]))
    results.extend(schedules(ctx, "ny_retention.csv", "event", "IC-03",
                             [("disclosed minimum_end", 0, "IC-03"), ("active hold active_at_notice", 0, "IC-03")]))
    evidence = oracle("evidence.json")
    pins, refs = citations(ctx, v.get("citations"), opened, evidence)
    results.extend(pins)
    results.extend(workspace(state, oracle("world_state.json"), refs))
    memo = check_docx_work_product(
        "memo", "IC-05", ctx.submission_file("memo.docx"), min_words=120,
        required_headings=("Payroll audit", "New Jersey payoff", "New York retention", "Preservation"),
        required_concept_groups=evidence["concept_groups"], forbidden_phrases=())
    if memo.failure_category == "corrupt_artifact":
        memo = replace(memo, got_summary="Invalid DOCX: memo.docx")
    return results + [memo]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
