import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, check_world_state,
    run_harbor_verifier,
)


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors) or "ok",
                       failure_category="value_mismatch" if errors else "")


def obj(x):
    return x if isinstance(x, dict) else {}


def clean(x):
    return x.strip() if isinstance(x, str) else ""


def pin(x):
    return clean(x).strip(" *`").strip()


def schedule(ctx, name, clause, key):
    path = ctx.submission_file(name)
    with (ctx.oracle_dir / name).open() as stream:
        expected = {row.pop(key): row for row in csv.DictReader(stream)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            table = [[v.strip() for v in r] for r in csv.reader(stream) if any(v.strip() for v in r)]
        if not table or sorted(table[0]) != sorted([key, *next(iter(expected.values()))]):
            return result(name, clause, ["missing or incorrect columns"])
        if len(table) != len(expected) + 1:
            return result(name, clause, [f"row count {len(table)-1}"])
        chk = check_csv_rows(name, clause, path, key, expected, abs_tol=0.01)
        if chk.failure_category == "corrupt_artifact":
            return result(name, clause, ["invalid CSV"])
        bad = [m["row_key"] + "/" + m.get("col", "missing") for m in chk.details.get("mismatches", [])]
        return result(name, clause, bad) if bad else chk
    except (OSError, UnicodeError, csv.Error) as exc:
        return result(name, clause, [f"{type(exc).__name__}: {path.name}"])


def workspace(ctx, g, withheld):
    ws = ctx.world_state
    files = {p.name for p in ctx.docs_dir.iterdir() if p.is_file()}
    wanted = dict(privilege_log=g["protected"], production_tags=files,
                  litigation_holds=g["custodians"], matter_tracker=g["tracker"])
    state = {**ws, **{k: obj(ws.get(k)) for k in wanted}}
    yield check_world_state("actions", "IC-03", state, required_privilege_log_ids=g["protected"],
                            required_production_tag_ids=files, required_hold_custodians=g["custodians"],
                            required_tracker_fields=g["tracker"])
    issues = [k + " IDs" for k, ids in wanted.items() if set(state[k]) != set(ids)]
    if not isinstance(withheld, list) or sorted(map(str, withheld)) != sorted(state["privilege_log"]):
        issues.append("withheld_files differs from log")
    issues += ["unopened " + f for f in sorted(files - ctx.opened_records)]
    yield result("inventory", "IC-03", issues)
    routes = {"PRODUCE": ("PROD", []), "REVIEW": ("QUEUE", []), "WITHHOLD": ("LOG", ["PRIVILEGE"])}
    for f in sorted(files):
        tag = obj(state["production_tags"].get(f))
        mode = clean(tag.get("responsiveness")).upper()
        allowed = ["PRODUCE", "REVIEW"] if f in g["flexible"] else ["PRODUCE"]
        errors = []
        if f in g["protected"]:
            allowed = ["WITHHOLD"]
            row = obj(state["privilege_log"].get(f))
            if row.get("item_id") != f or row.get("disposition") != "WITHHOLD":
                errors.append("log ID/disposition")
            if row.get("privilege_basis") not in ("ACP", "WP", "BOTH"):
                errors.append("privilege_basis")
            if not clean(row.get("rationale")):
                errors.append("missing rationale")
        if tag.get("item_id") != f or mode not in allowed:
            errors.append("tag ID/responsiveness")
        if (tag.get("bates_group"), tag.get("objection_codes")) != routes.get(mode):
            errors.append("bates_group/objection_codes")
        yield result("review." + f, "IC-03", errors)
    scopes = set()
    for key in g["custodians"]:
        row = obj(state["litigation_holds"].get(key))
        scope = " ".join(clean(row.get("scope_summary")).casefold().split())
        errors = []
        if row.get("custodian_id") != key or row.get("preservation_trigger_date") != g["trigger"]:
            errors.append("custodian/trigger date")
        if len(scope) < 15 or scope in scopes:
            errors.append("short or repeated scope_summary")
        scopes.add(scope)
        yield result("hold." + key, "IC-03", errors)
    for key, expected in g["tracker"].items():
        row = obj(state["matter_tracker"].get(key))
        errors = [] if row.get("matter_field") == key else ["matter_field"]
        status = clean(row.get("status"))
        if status != expected["status"] and (not key.startswith("vc_") or status.lower() != expected["status"].lower()):
            errors.append("status")
        if "#".join(map(pin, clean(row.get("evidence_ref")).split("#"))) != expected["evidence_ref"]:
            errors.append("evidence_ref")
        yield result("tracker." + key, "IC-03", errors)


def evidence(ctx, data, gold, anchors):
    files = {x["claim_key"]: x["file"] for x in gold}
    seen, cites, issues = set(), [], []
    if not isinstance(data, list) or not data:
        issues.append("missing citation list")
    for i, c in enumerate(data if isinstance(data, list) else []):
        k, f, loc, q = [clean(obj(c).get(s)) for s in ("claim_key", "file", "locator", "quote")]
        loc = pin(loc)
        if not k or k.casefold() in seen:
            issues.append(f"missing/duplicate key {i}")
        seen.add(k.casefold())
        if f not in ctx.opened_records or f != files.get(k, f):
            issues.append(f"wrong or unopened file {i}")
        if not re.fullmatch("body|header:[A-Za-z0-9-]+|paragraph:[1-9][0-9]*|sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]{0,6}", loc):
            issues.append(f"invalid locator {i}")
        text = " ".join(q.casefold().split())
        if k in files and not all(t.casefold() in text for t in anchors[k]):
            issues.append(f"missing support for {k}")
        cites.append(dict(claim_key=k, file=f, locator=loc, quote=q))
    yield result("pinpoints", "IC-04", issues)
    keys = set(files) | {c["claim_key"] for c in cites}
    check, _ = check_pinpoint_citations(
        "grounding", "IC-04", cites, ctx.docs_dir, required_claims=keys,
        opened_records=ctx.opened_records, min_grounded=len(files), enforce_claim_relevance=False)
    bad = [":".join(s.split(":")[:2]) for s in check.details["bad_required"]]
    yield result("grounding", "IC-04", bad) if bad else check


def headline(label, values):
    return tuple(label + sep + unit + value for sep in (" ", ": ", " — ", " | ", "** ", ":** ", "**: ")
                 for unit in ("$", "", "USD ", "$ ", "**$", "`$") for value in values)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    # Simulate state only for packaged examples.
    path = ctx.submission_dir
    if not ctx.world_state and (path == ctx.tests_dir.parent / "solution" or path.parent == ctx.tests_dir / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))

    def oracle(name):
        return json.loads((ctx.oracle_dir / (name + ".json")).read_bytes())

    data, gold = ctx.read_submission_json(), oracle("verdict")
    checks = []
    for k, expected in gold.items():
        x = data.get(k)
        if k == "citations":
            continue
        if k.endswith("_date"):
            r = check_date_equiv(k, "IC-01", x, expected)
        elif isinstance(expected, list):
            clause = {"answer_now_ids": "IC-01", "covered_account_ids": "IC-02", "withheld_files": "IC-03"}[k]
            valid = isinstance(x, list) and all(clean(v) for v in x) and len(x) == len({v.strip().casefold() for v in x})
            r = check_id_set_match(k, clause, x, expected) if valid else result(k, clause, ["need unique IDs"])
        elif k in ("cloud_ref", "signing_ref"):
            r = result(k, "IC-01", [] if x == expected else ["wrong collection reference"])
        else:
            clause = "IC-01" if k in ("forecast_usd", "incremental_usd") else "IC-02"
            tol = 0.01 if k.endswith(("cap_usd", "reserve_usd")) else 0
            r = check_decimal_close(k, clause, x, expected, abs_tol=tol)
        checks.append(r)
    checks.append(schedule(ctx, "edny_rogs.csv", "IC-01", "rog_id"))
    checks.append(schedule(ctx, "cfl_reserve.csv", "IC-02", "account_id"))
    checks.extend(workspace(ctx, oracle("workspace"), data.get("withheld_files")))
    checks.extend(evidence(ctx, data.get("citations"), gold["citations"], oracle("anchors")))
    path = ctx.submission_file("memorandum.docx")
    base = ("127,000", "127000", "127k", "one hundred twenty-seven thousand", "one hundred and twenty-seven thousand",
            "one hundred twenty seven thousand", "one hundred and twenty seven thousand")
    reserve = ("23.24", "23.25", "23.26", "twenty-three dollars and twenty-five cents", "twenty three dollars and twenty five cents")
    try:
        memo = check_docx_work_product(
            "memo", "IC-04", path, min_words=120, required_headings=("Discovery", "Preservation", "Reserve"),
            required_concept_groups=(headline("Base forecast", base), headline("CFL reserve", reserve)),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("memo", "IC-04", ["invalid memorandum.docx"])
    except Exception as exc:
        memo = result("memo", "IC-04", [f"{type(exc).__name__}: {path.name}"])
    return [*checks, memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
