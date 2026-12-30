import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, parse_decimal, run_harbor_verifier,
)

FIELDS = {
    "C1": ("credits_usd", "allocated_usd", "approved_count", "approved_usd", "state_farm_approved_usd",
           "overlap_clients", "state_farm_pct", "coverage_afforded", "fraud_status"),
    "C2": ("advisor_threshold_usd", "specialist_threshold_usd"),
    "C3": ("allowed_rog_ids",),
    "C4": ("asserted_privilege_files",),
}


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors[:10]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def finding(clause, k, x, exp):
    if isinstance(exp, list):
        valid = isinstance(x, list) and all(isinstance(i, str) and i.strip() for i in x)
        check = check_id_set_match(k, clause, x if valid else None, exp)
        if check.passed and len(x) != len(exp):
            return result(k, clause, ["duplicate IDs"])
        return check
    if k.endswith(("_usd", "_pct")):
        return check_decimal_close(k, clause, x if type(x) in (float, int) else None, exp)
    ok = type(x) is type(exp) and str(x).strip().casefold() == str(exp).casefold()
    return result(k, clause, [] if ok else [f"{k} incorrect or missing"])


def schedule(ctx, name, clause, key, rows):
    path = ctx.submission_file(name + ".csv")
    check = check_csv_rows(name, clause, path, key, rows)
    if not check.passed:
        if check.failure_category == "corrupt_artifact":
            return result(name, clause, ["invalid or empty " + path.name])
        bad = check.details.get("mismatches", [])
        cells = [v["row_key"] + "/" + v.get("col", "missing") for v in bad]
        return replace(check, got_summary=check.got_summary + " " + ", ".join(cells[:8]))
    with path.open(encoding="utf-8-sig", newline="") as fp:
        header, *data = csv.reader(fp)
    cols = [h.strip() for h in header]
    data = [r for r in data if any(x.strip() for x in r)]
    errors = []
    if len(data) != len(rows) or set(cols) != {key, *next(iter(rows.values()))}:
        errors.append("extra rows or columns")
    for r in data:
        for col, x in zip(cols, r):
            if col.endswith("_count") and (parse_decimal(x) is None or parse_decimal(x) % 1):
                errors.append(f"{r[cols.index(key)]}/{col} fractional")
    return result(name, clause, errors)


def clean(value):
    return value.strip(" *`\t\r\n")


def valid_locator(f, loc, sheets):
    if f in sheets:
        sheet, last, size = sheets[f]
        m = re.fullmatch(r"sheet:(.+)!([A-Z])([1-9][0-9]{0,6})(?::([A-Z])([1-9][0-9]{0,6}))?", loc)
        if not m:
            return False
        tab, a, n, b, end = m.groups()
        return tab == sheet and a <= (b or a) <= last and n == (end or n) and int(n) <= size
    prefix = "page" if f.endswith(".pdf") else "paragraph"
    return bool(re.fullmatch(prefix + ":[1-9][0-9]*", loc))


def evidence(ctx, raw, gold, review, opened):
    required = {c["claim_key"]: c["file"] for c in gold["citations"]}
    cites, refs, errors = [], {}, []
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                              for k in ("file", "locator", "claim_key", "quote")):
            errors.append(f"citation {i} incomplete")
            continue
        k, f, loc = clean(c["claim_key"]), c["file"], clean(c["locator"])
        if not k or k.casefold() in {name.casefold() for name in refs}:
            errors.append(f"duplicate or empty key {i}")
            continue
        if f != required.get(k, f) or f not in opened or not valid_locator(f, loc, review["sheets"]):
            errors.append(f"citation {i} source or locator")
            continue
        q = " ".join(c["quote"].casefold().split())
        if not all(token in q for token in review["anchors"].get(k, [])):
            errors.append(k + " lacks supporting passage")
        refs[k] = f + "@" + loc
        cites.append(dict(c, claim_key=k, file=f, locator=loc))
    check, _ = check_pinpoint_citations(
        "pinpoints", "C5", cites, ctx.docs_dir, required_claims=set(required) | set(refs),
        opened_records=opened, min_grounded=len(required), enforce_claim_relevance=False)
    return [check, result("citation_scope", "C5", errors or ([] if refs else ["no sources"]))], refs


def actions(ws, gold, review, refs, opened):
    fields = ("privilege_log", "production_tags", "litigation_holds", "matter_tracker")
    for field in fields:
        entries = ws.get(field, {})
        if not isinstance(entries, dict) or any(not isinstance(r, dict) for r in entries.values()):
            return [result("workspace", "C4", ["invalid " + field])]
    priv = gold["asserted_privilege_files"]
    prod = review["production"]
    names = ("retaliation", "fraud", "coverage")
    tracker = ws.get("matter_tracker", {})
    combined = "related_matters" in tracker
    links = {k: [k] for k in names if not combined or k in tracker}
    if combined:
        links["related_matters"] = names
    check = check_world_state("workspace", "C4", ws, required_privilege_log_ids=priv,
                              required_production_tag_ids=prod, required_hold_custodians=["Party-19D6"],
                              required_tracker_fields=links)
    errors = []
    log, tags = ws.get("privilege_log", {}), ws.get("production_tags", {})
    allowed = {**prod, review["optional"]: "DOCKET"}
    if set(log) != set(priv):
        errors.append("privilege inventory")
    if not set(tags) <= allowed.keys():
        errors.append("unauthorized production")
    if not (set(priv) | set(allowed)) <= opened:
        errors.append("unreviewed exhibits")
    for f, row in log.items():
        if (row.get("item_id") != f or row.get("disposition") != "WITHHOLD"
                or row.get("privilege_basis") not in ("ATTORNEY_CLIENT", "WORK_PRODUCT", "BOTH")
                or not isinstance(row.get("rationale"), str) or not row["rationale"].strip()):
            errors.append("log " + f)
    for f, row in tags.items():
        if (row.get("item_id") != f or row.get("responsiveness") != "RESPONSIVE"
                or row.get("bates_group") != allowed.get(f) or row.get("objection_codes") != []):
            errors.append("tag " + f)
    scopes = set()
    for k, row in ws.get("litigation_holds", {}).items():
        scope = row.get("scope_summary")
        s = " ".join(scope.casefold().split()) if isinstance(scope, str) else ""
        if (row.get("custodian_id") != k or row.get("preservation_trigger_date") != review["trigger"]
                or len(s) < 15 or s in scopes):
            errors.append("hold " + k)
        scopes.add(s)
    for k, group in links.items():
        row = tracker.get(k, {})
        got = []
        for ref in str(row.get("evidence_ref", "")).split("|"):
            got.append("@".join(clean(part) for part in ref.split("@")))
        if (row.get("matter_field") != k or row.get("status") != "LINKED"
                or not set(group) <= refs.keys() or sorted(got) != sorted(refs[n] for n in group)):
            errors.append("tracker " + k)
    return [check, result("review_actions", "C4", errors)]


def grade_task(ctx: VerifierContext):
    def oracle(name):
        return json.loads((ctx.oracle_dir / (name + ".json")).read_text())

    ws, opened = ctx.world_state, ctx.opened_records
    # Only bundled references can provide offline state.
    if not ws and (ctx.submission_dir == ctx.tests_dir.parent / "solution" or
                   ctx.submission_dir.parent == ctx.tests_dir / "fixtures"):
        ws = ctx.read_submission_json("world_state.json")
        opened = frozenset(ws.get("opened_records", []))
    gold, review = oracle("verdict"), oracle("review")
    v = ctx.read_submission_json("verdict.json")
    checks = [finding(clause, k, v.get(k), gold[k]) for clause, keys in FIELDS.items() for k in keys]
    for name, spec in oracle("schedules").items():
        try:
            checks.append(schedule(ctx, name, *spec))
        except (OSError, UnicodeError, csv.Error, ArithmeticError) as exc:
            checks.append(result(name, spec[0], [f"{type(exc).__name__}: {name}.csv"]))
    citations, refs = evidence(ctx, v.get("citations"), gold, review, opened)
    checks.extend(citations)
    checks.extend(actions(ws, gold, review, refs, opened))
    groups = review["concepts"]
    for labels, values in review["captions"]:
        groups.append([label + sep + unit + val for label in labels for val in values
                       for sep in (" ", ": ", " — ", " - ", " | ", "** ", "` ", " **", " `",
                                   "** **", "**: ", ":** ", "` `", "* ", " *", " = ", "` **", ": **", ": `", ":")
                       for unit in ("$", "", "USD ", "$ ", "USD $")])
    path = ctx.submission_file("partner_memo.docx")
    try:
        doc = check_docx_work_product(
            "partner_memo", "C5", path, min_words=120,
            required_headings=("Reconciliation", "Hiring", "Discovery"),
            required_concept_groups=groups, forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = result("partner_memo", "C5", ["corrupt " + path.name])
    except Exception as exc:
        doc = result("partner_memo", "C5", [f"{type(exc).__name__}: {path.name}"])
    checks.append(doc)
    return checks


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
