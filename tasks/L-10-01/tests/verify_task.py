"""Funding fee motion audit."""
import csv
import json
import sys
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, normalize, run_harbor_verifier,
)


def result(name, clause, issues):
    return CheckResult(name, clause, not issues, got_summary=", ".join(issues[:12]) or "ok",
                       failure_category="mismatch" if issues else "")


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique,
                      parse_float=Decimal)


def plain(value):
    return value.strip().strip("*`").strip() if isinstance(value, str) else ""


def verdict_checks(ctx, data):
    checks = []
    clauses = {"supported_claims": "I2", "leave_papers": "I3", "entry_maker_required": "I4"}
    for field, target in read(ctx.oracle_dir / "verdict.json").items():
        value = data.get(field)
        clause = clauses.get(field, "I1")
        name = "V" + clause[1:] + "_" + field
        if isinstance(target, list):
            if not isinstance(value, list) or len(value) != len(target):
                checks.append(result(name, clause, ["wrong ID count or missing array"]))
            else:
                checks.append(check_id_set_match(name, clause, value, target))
        elif isinstance(target, bool):
            checks.append(result(name, clause, [] if value is target else ["witness requirement"]))
        elif field.endswith("_date"):
            day = plain(value)
            checks.append(check_date_equiv(name, "I1", day if len(day) == 10 else None, target))
        elif field == "invoice_id":
            checks.append(result(name, "I1", [] if plain(value) == target else ["invoice ID differs"]))
        elif field == "product_count" and type(value) is not int:
            checks.append(result(name, clause, ["expected integer product count"]))
        else:
            checks.append(check_decimal_close(name, "I1", value, target, abs_tol=Decimal(0)))
    return checks


def evidence(ctx, data):
    gold = {r["id"]: r for r in read(ctx.oracle_dir / "evidence.json")}
    anchors = read(ctx.oracle_dir / "anchors.json")
    rows = read(ctx.submission_file("evidence.json"))
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        return [result("V2_rows", "I2", ["expected array of claim records"])]
    by_id = {plain(r.get("id")).upper(): r for r in rows}
    checks = [check_id_set_match("V2_claims", "I2", by_id.keys(), gold.keys())]
    issues = [] if len(rows) == len(by_id) == len(gold) else ["duplicate or wrong claim count"]
    pins, keys = [], set()

    def add(pin):
        if not isinstance(pin, dict):
            issues.append("invalid citation object")
            return {}
        key = plain(pin.get("claim_key"))
        if not key or key in keys:
            issues.append("missing or repeated claim_key")
        keys.add(key)
        entry = dict(claim_key=key, file=plain(pin.get("file")),
                     locator=plain(pin.get("locator")).lower(), quote=pin.get("quote"))
        kind, _, number = entry["locator"].partition(":")
        if kind not in ("page", "paragraph") or not number.isdecimal():
            issues.append(key + " invalid locator")
        if not isinstance(entry["quote"], str) or len(entry["quote"].split()) < 5:
            issues.append(key + " short quote")
            entry["quote"] = ""
        pins.append(entry)
        return entry

    for letter, expected in gold.items():
        row = by_id.get(letter, {})
        errors = []
        for side in ("supporting", "conflicting"):
            ids = row.get(side)
            if not isinstance(ids, list) or sorted(map(plain, ids)) != sorted(expected[side]):
                errors.append(side + " sources")
        if plain(row.get("status")).lower() != expected["status"]:
            errors.append("status")
        source = expected["citations"][0]["file"]
        quotes = row.get("citations", [])
        matched = False
        for raw in quotes if isinstance(quotes, list) else []:
            pin = add(raw)
            if pin.get("file") == source:
                q = normalize(pin["quote"])
                if any(all(t in q for t in group) for group in anchors[letter]):
                    matched = True
        if not matched:
            errors.append("missing source or topic in pinpoint")
        checks.append(result("V2_" + letter, "I2", errors))

    extras = data.get("citations", [])
    if not isinstance(extras, list):
        issues.append("invalid additional citations")
        extras = []
    for pin in extras:
        add(pin)
    checks.append(result("V2_unique", "I2", issues))
    grounded, _ = check_pinpoint_citations(
        "V2_pins", "I2", pins, ctx.docs_dir, required_claims=keys,
        opened_records=ctx.opened_records, min_grounded=len(gold), enforce_claim_relevance=False)
    bad = grounded.details.get("bad_required") or []
    checks.append(replace(grounded, got_summary=" ".join([grounded.got_summary, *bad[:3]])))
    return checks


def tracker(ctx):
    fields = {"fee_collection": "G", "invoice_foundation": "K"}
    gold = {r["id"]: r for r in read(ctx.oracle_dir / "evidence.json")}
    state = ctx.world_state
    checks = [check_world_state("V2_tracker", "I2", state, required_tracker_fields=fields)]
    for field, key in fields.items():
        pin = gold[key]["citations"][0]
        row = state.get("matter_tracker", {}).get(field, {})
        expected = dict(matter_field=field, status=gold[key]["status"],
                        evidence_ref=pin["file"] + "@" + pin["locator"])
        ref = "@".join(map(plain, plain(row.get("evidence_ref")).split("@")))
        actual = dict(row, evidence_ref=ref)
        errors = [k for k, v in expected.items() if plain(actual.get(k)) != v]
        checks.append(result("V2_" + field, "I2", errors))
    return checks


def filing(ctx):
    path = ctx.submission_file("filing.csv")
    with (ctx.oracle_dir / "filing.csv").open() as f:
        rows = list(csv.DictReader(f))
    expected = {r.pop("paper_id"): r for r in rows}
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        header = list(map(str.strip, next(reader, [])))
        raw = [dict(zip(header, map(str.strip, r))) for r in reader if any(x.strip() for x in r)]
    issues = [] if len(raw) == len(expected) else ["expected five nonblank rows"]
    if set(header) != {"paper_id", *rows[0]}:
        issues.append("header mismatch")
    for row in raw:
        target = expected.get(row.get("paper_id", "").upper(), {})
        limit = row.get("limit", "").upper()
        if target.get("limit") == "NA" and limit in ("N/A", "NULL"):
            target["limit"] = limit
    check = check_csv_rows("V3_papers", "I3", path, "paper_id", expected, abs_tol=Decimal(0))
    failures = [e["row_key"] + " " + (e.get("col") or e["reason"])
                for e in check.details.get("mismatches", [])]
    return [replace(check, got_summary=", ".join([check.got_summary, *failures])),
            result("V3_schedule", "I3", issues)]


def labels(label, number, words):
    values = [number, number.replace(",", ""), words, words.replace("thousand ", "thousand and ")]
    values += [v.replace("-", " ") for v in values if "-" in v]
    separators = (" ", ": ", " - ", " | ", " = ", ":", " (USD) ")
    styled = [s for sep in separators for mark in ("*", "**", "`", "__")
              for s in (mark + sep, sep + mark, sep.rstrip() + mark + " ",
                        mark + sep + mark, sep.rstrip() + mark + " " + mark)]
    return [label + sep + unit + v for v in values for unit in ("", "$", "$ ", "USD ", "USD $")
            for sep in (*separators, *styled)]


def memo(ctx):
    groups = (labels("base", "82,800", "eighty-two thousand eight hundred"),
              labels("total", "9,066.72", "nine thousand sixty-six"),
              ("P1", "P 1", "P-1", "P one", "paper one", "paper 1"))
    return [check_docx_work_product(
        "V4_partner", "I4", ctx.submission_file("memorandum.docx"), min_words=120,
        required_headings=("Record", "Foundation", "Filing"),
        required_concept_groups=groups, forbidden_phrases=())]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    try:
        data = read(ctx.submission_file("verdict.json"))
    except (OSError, ValueError, RecursionError, ArithmeticError):
        data = {}
    data = data if isinstance(data, dict) else {}
    checks = verdict_checks(ctx, data)
    for clause, filename, run in (
        ("I2", "evidence.json", lambda c: evidence(c, data)),
        ("I2", "world_state.json", tracker),
        ("I3", "filing.csv", filing),
        ("I4", "memorandum.docx", memo),
    ):
        try:
            for check in run(ctx):
                if check.failure_category == "corrupt_artifact":
                    check = replace(check, got_summary="invalid " + filename, details={})
                checks.append(check)
        except Exception as exc:
            checks.append(result("invalid_" + filename.split(".")[0], clause,
                                 [f"{type(exc).__name__}: {filename}"]))
    return checks


if __name__ == "__main__":
    # Harbor passes trusted state explicitly.
    if "--submission-dir" in sys.argv and not any(a.split("=")[0] == "--world-state" for a in sys.argv):
        root = Path(sys.argv[sys.argv.index("--submission-dir") + 1])
        sys.argv.extend(["--world-state", str(root / "world_state.json")])
    raise SystemExit(run_harbor_verifier(grade_task))
