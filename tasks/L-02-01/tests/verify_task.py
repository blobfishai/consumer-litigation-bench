import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, normalize, run_harbor_verifier,
)


def district(value):
    name = re.sub("[. ,]", "", str(value).lower())
    name = re.sub("^(?:unitedstates|us)districtcourt(?:forthe)?", "", name)
    if name in ("sdny", "nysd", "southerndistrictofnewyork", "southerndistrictofny"):
        return "SDNY"
    if name in ("cdca", "cacd", "cdcal", "cdcalif", "centraldistrictofcalifornia", "centraldistrictofca"):
        return "CDCA"
    return "unknown"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [[s.strip() for s in r] for r in csv.reader(f) if any(s.strip() for s in r)]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    # Only bundled examples carry offline snapshots. Live state always comes from Harbor.
    sub = ctx.submission_dir
    if not ctx.world_state and (sub == ctx.tests_dir.parent / "solution" or sub.parent == ctx.tests_dir / "fixtures"):
        ws = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=ws, opened_records=frozenset(ws.get("opened_records", [])))

    checks = []

    def test(key, clause, ok, issue):
        checks.append(CheckResult(key, clause, ok, got_summary="ok" if ok else issue,
                                  failure_category="" if ok else "value_mismatch"))

    def oracle(name):
        return json.loads((ctx.oracle_dir / name).read_text(encoding="utf-8"))

    gold, state = oracle("verdict.json"), oracle("world_state.json")
    tags, logs = state["production_tags"], state["privilege_log"]
    v = ctx.read_submission_json()
    for key in ("current_district", "original_district"):
        test(key, "I1", district(v.get(key)) == gold[key], "incorrect or missing district")
    for key in ("appearance_count", "local_travel_procedure", "federal_expense_allocation"):
        value = v.get(key)
        test(key, "I1" if key == "appearance_count" else "I2",
             type(value) is type(gold[key]) and value == gold[key], "wrong value or JSON type")
    rule = "".join(str(v.get("allocation_rule")).lower().split())
    for prefix in ("fed.r.civ.p.", "f.r.c.p.", "fedrcivp", "frcp", "rule"):
        rule = rule.removeprefix(prefix)
    test("allocation_rule", "I2", rule == gold["allocation_rule"].lower(), "incorrect allocation provision")
    for key, clause in (("motion_districts", "I2"), ("protected_ids", "I3"), ("waived_ids", "I3")):
        values = v.get(key)
        if not isinstance(values, list) or not all(isinstance(x, str) for x in values):
            test(key, clause, False, "expected a JSON array of strings")
            continue
        if key == "motion_districts":
            values = [district(x) for x in values]
        elif any(x not in tags for x in values):
            test(key, clause, False, "unknown exhibit ID")
            continue
        if len(set(values)) != len(values):
            test(key, clause, False, "duplicate IDs")
            continue
        checks.append(check_id_set_match(key, clause, values, gold[key]))

    path = ctx.submission_file("appearances.csv")
    fields, *data = rows(ctx.oracle_dir / path.name)
    expected = {r[1]: dict(zip(fields, r)) for r in data}
    try:
        head, *actual = rows(path)
        shape = sorted(head) == sorted(fields) and len(actual) == len(data)
        schedule = [dict(zip(head, row, strict=True)) for row in actual]
        shape = shape and {r.get("response_doc_id") for r in schedule} == set(expected)
        test("schedule", "I1", shape, "wrong headers, appearance count or source ID")
        for key, columns, clause in (("respondents", fields[:3], "I1"), ("procedure", fields[-1:], "I2")):
            subset = {k: {c: r[c] for c in columns} for k, r in expected.items()}
            result = check_csv_rows(key, clause, path, "response_doc_id", subset, abs_tol=0)
            bad = [m["row_key"] + "/" + m.get("col", "missing") for m in result.details.get("mismatches", [])]
            checks.append(replace(result, got_summary=", ".join(bad)) if bad else result)
        test("sites", "I1", all(district(r.get("deposition_district")) == gold["original_district"]
                                for r in schedule), "wrong deposition district")
    except (OSError, ValueError, csv.Error) as exc:
        test("schedule", "I1", False, f"{type(exc).__name__}: {path.name}")

    ws = dict(ctx.world_state)
    for group in ("production_tags", "privilege_log"):
        if not isinstance(ws.get(group), dict):
            ws[group] = {}
    unread = sorted(set(tags) - ctx.opened_records)
    test("reviewed", "I3", not unread, "unopened exhibits " + ", ".join(unread))
    checks.append(check_world_state("review_actions", "I3", ws, required_privilege_log_ids=logs,
                                    required_production_tag_ids=tags))
    for group in ("production_tags", "privilege_log"):
        actual = ws[group]
        test(group, "I3", actual.keys() == state[group].keys(), "missing or extra item IDs")
        for name, ref in state[group].items():
            entry = actual.get(name)
            entry = entry if isinstance(entry, dict) else {}
            bad = [k for k in ("item_id", "responsiveness", "bates_group", "disposition")
                   if k in ref and entry.get(k) != ref[k]]
            if group == "production_tags":
                if sorted_codes(entry.get("objection_codes")) != sorted(ref["objection_codes"]):
                    bad.append("objection_codes")
            else:
                if sorted_codes(str(entry.get("privilege_basis")).split("+")) != sorted(ref["privilege_basis"].split("+")):
                    bad.append("privilege_basis")
                desc = entry.get("rationale")
                if not isinstance(desc, str) or len(desc.strip()) < 15:
                    bad.append("description")
            test(group + "_" + name, "I3", not bad, "wrong or missing " + ", ".join(bad))

    details = v.get("log_details")
    ref = gold["log_details"][0]
    item = details[0] if isinstance(details, list) and len(details) == 1 else {}
    item = item if isinstance(item, dict) else {}
    test("log_file", "I3", item.get("file") == ref["file"], "expected one row for the withheld item")
    checks.append(check_date_equiv("log_date", "I3", item.get("date"), ref["date"]))
    for key, aliases in (("from_role", ("attorney", "defense counsel", "outside counsel", "lawyer",
                                        "joint defense counsel", "outside defense counsel", "defense attorney")),
                         ("to_role", ("defendant", "individual client", "individual defendant", "defendant client",
                                      "client defendant", "individual defendant client"))):
        role = normalize(re.sub("[_/-]", " ", str(item.get(key))))
        test(key, "I3", role in (ref[key], *aliases), "wrong participant role")

    anchors = oracle("anchors.json")
    sources = {c["claim_key"]: c["file"] for c in gold["citations"]}
    pins, seen, errors = [], set(), []
    raw = v.get("citations")
    if not isinstance(raw, list) or not raw:
        errors.append("missing citations array")
    for n, c in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                              for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"{n} fields")
            continue
        key, file = c["claim_key"].strip(), c["file"]
        loc = c["locator"].strip(" *`\t\n")
        if key in seen or file not in tags or file != sources.get(key, file):
            errors.append(f"{n} duplicate claim or wrong file")
            continue
        seen.add(key)
        if loc.lower() == "header:date":
            loc = "header:Date"
        if not re.fullmatch(r"(?:page|paragraph|row):[1-9][0-9]*|body|header:[A-Za-z0-9-]+|"
                            r"sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]{0,6}", loc):
            errors.append(f"{n} locator")
            continue
        if not all(normalize(t) in normalize(c["quote"]) for t in anchors.get(key, ())):
            errors.append(f"{n} missing claim evidence")
        pins.append(dict(c, locator=loc))
    test("sources", "I4", not errors, ", ".join(errors[:8]))
    grounded, _ = check_pinpoint_citations("pinpoints", "I4", pins, ctx.docs_dir,
        required_claims=seen | set(anchors), opened_records=ctx.opened_records,
        enforce_claim_relevance=False, min_grounded=len(anchors))
    failures = grounded.details.get("bad_required", [])
    checks.append(replace(grounded, got_summary=grounded.got_summary + " " + ", ".join(failures[:3]))
                  if failures else grounded)
    checks.append(check_docx_work_product("partner", "I4", ctx.submission_file("partner.docx"),
        min_words=120, required_headings=("Deposition Expenses", "Production Review"),
        required_concept_groups=(("MCA_0004", "MCA 0004", "MCA four"),
                                 ("MCA_0005", "MCA 0005", "MCA five"),
                                 ("MCA_0013", "MCA 0013", "MCA thirteen")), forbidden_phrases=()))
    return [replace(r, got_summary="unreadable artifact", details={})
            if r.failure_category == "corrupt_artifact" else r for r in checks]


def sorted_codes(values):
    if isinstance(values, list):
        return sorted(str(x).strip().upper() for x in values)


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
