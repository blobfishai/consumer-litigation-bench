"""Grade opening discovery, the price and witness audit, and copy retention."""
import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_id_set_match,
    check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary="; ".join(errors) or "ok",
                       failure_category="mismatch" if errors else "")


def oracle(ctx, name):
    return json.loads((ctx.oracle_dir / name).read_text(encoding="utf-8"))


def schedule(ctx, name, clause, key):
    path = ctx.submission_file(name + ".csv")
    with (ctx.oracle_dir / path.name).open(encoding="utf-8") as src:
        expected = {r[key]: r for r in csv.DictReader(src)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            headers = [s.strip() for s in next(reader, [])]
            count = sum(any(s.strip() for s in row) for row in reader)
        if sorted(headers) != sorted(next(iter(expected.values()))):
            return result(name, clause, [f"wrong or duplicate columns: {headers}"])
        if count != len(expected):
            return result(name, clause, [f"{count} data rows, expected {len(expected)}"])
        chk = check_csv_rows(name, clause, path, key, expected, abs_tol=0)
        if chk.failure_category == "corrupt_artifact":
            return result(name, clause, [f"unreadable {path.name}"])
        diff = chk.details.get("mismatches", [])
        return replace(chk, got_summary=f"{chk.got_summary} {diff[:4]}") if diff else chk
    except (OSError, UnicodeError, csv.Error) as exc:
        return result(name, clause, [f"{type(exc).__name__}: {path.name}"])


def unstyle(s):
    return s.strip(" \n\t\r*`_")


def evidence(ctx, raw, gold, opened):
    files = {c["claim_key"]: c["file"] for c in gold}
    tokens = oracle(ctx, "anchors.json")
    errors, pins, seen = [], [], set()
    if not isinstance(raw, list) or not raw:
        errors.append("missing citation array")
    for i, c in enumerate(raw if isinstance(raw, list) else []):
        fields = ("claim_key", "file", "locator", "quote")
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip() for k in fields):
            errors.append(f"invalid citation {i}")
            continue
        key, file, loc, quote = (c[k].strip() for k in fields)
        if key.casefold() in seen:
            errors.append(f"duplicate claim {key}")
        seen.add(key.casefold())
        loc = unstyle(loc)
        if file not in files.values() or file != files.get(key, file):
            errors.append(f"{key} wrong exhibit")
            continue
        if not re.fullmatch(r"(?:page|paragraph|row):[0-9]+|sheet:[^!]+![A-Za-z]+[0-9]+|body|header:[^\n]+", loc):
            errors.append(f"{key} invalid locator")
            continue
        text = " ".join(quote.casefold().split())
        if not all(t.casefold() in text for t in tokens.get(key, [])):
            errors.append(f"{key} missing claim content")
        pins.append(dict(c, claim_key=key, locator=loc, file=file))
    required = set(files) | {c["claim_key"] for c in pins}
    check, _ = check_pinpoint_citations(
        "c5_pins", "IC5", pins, ctx.docs_dir, required_claims=required,
        opened_records=opened, min_grounded=len(required), enforce_claim_relevance=False)
    errors.extend(check.details.get("bad_required", []))
    return [check, result("pin_content", "IC5", errors)]


def workspace(ctx, exclusions, expected_exclusions):
    ws = ctx.world_state
    # Offline fixtures carry the snapshot. MCP reserves this filename.
    if set(ws) <= {"opened_records", "prohibited_actions"}:
        ws = {**ctx.read_submission_json("world-state.json"), **ws}
    gold = oracle(ctx, "world-state.json")
    areas = ("production_tags", "litigation_holds", "matter_tracker")
    for area in areas:
        if not isinstance(ws.get(area), dict):
            ws = {**ws, area: {}}
    if type(ws.get("prohibited_actions", 0)) is not int:
        ws = {**ws, "prohibited_actions": 1}
    checks = [check_world_state(
        "c4_world", "IC4", ws, required_production_tag_ids=gold["production_tags"],
        required_hold_custodians=gold["litigation_holds"], required_tracker_fields=gold["matter_tracker"])]
    tagged = sorted(k for k, row in ws["production_tags"].items()
                    if isinstance(row, dict) and row.get("bates_group") == "EXCLUDED")
    errors = []
    if not isinstance(exclusions, list) or not all(isinstance(f, str) for f in exclusions):
        errors.append("expected an array of filenames")
    else:
        if sorted(exclusions) != sorted(expected_exclusions):
            errors.append("incorrect exclusion list")
        if sorted(exclusions) != tagged:
            errors.append("exclusions disagree with production tags")
    checks.append(result("bates_exclusions", "IC4", errors))
    summaries = set()
    for area in areas:
        errors = []
        if set(ws[area]) != set(gold[area]):
            errors.append(f"mismatched IDs: {sorted(set(ws[area]) ^ set(gold[area]))}")
        for key, fields in gold[area].items():
            entry = ws[area].get(key)
            if not isinstance(entry, dict):
                errors.append(f"{key} missing entry")
                continue
            for field, expected in fields.items():
                value = entry.get(field)
                if field == "scope_summary":
                    scope = " ".join(value.casefold().split()) if isinstance(value, str) else ""
                    if len(scope) < 15 or scope in summaries:
                        errors.append(f"{key} short or repeated scope")
                    summaries.add(scope)
                    continue
                if field == "evidence_ref" and isinstance(value, str):
                    file, _, loc = unstyle(value).partition("#")
                    value = unstyle(file) + "#" + unstyle(loc)
                if value != expected:
                    errors.append(f"{key} wrong {field}, expected {expected!r}")
        checks.append(result(area, "IC4", errors))
    opened = ctx.opened_records
    if not opened and "opened_records" not in ctx.world_state:
        records = ws.get("opened_records")
        opened = frozenset(x for x in records if isinstance(x, str)) if isinstance(records, list) else frozenset()
    return checks, opened


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json()
    gold = oracle(ctx, "verdict.json")
    checks, opened = workspace(ctx, v.get("bates_exclusions"), gold.pop("bates_exclusions"))
    checks.extend(evidence(ctx, v.get("citations"), gold.pop("citations"), opened))
    for key, expected in gold.items():
        clause = "IC2"
        if key in ("opening_limit_applies", "permissible_ids", "objectionable_ids", "answers_due"):
            clause = "IC1"
        if key in ("retention_years", "active_batches", "expired_batches"):
            clause = "IC3"
        got = v.get(key)
        if isinstance(expected, list):
            valid = (isinstance(got, list) and len(got) == len(expected)
                     and all(type(x) is type(expected[0]) for x in got))
            if valid:
                checks.append(check_id_set_match(key, clause, got, expected))
            else:
                checks.append(result(key, clause, [f"expected {len(expected)} unique {type(expected[0]).__name__} IDs"]))
        elif key.endswith("_usd"):
            checks.append(check_decimal_close(key, clause, got if type(got) in (int, float) else None, expected))
        elif isinstance(expected, str):
            if isinstance(got, str) and re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", got.strip()):
                checks.append(check_date_equiv(key, clause, got, expected))
            else:
                checks.append(result(key, clause, ["expected YYYY-MM-DD date"]))
        else:
            ok = key in v and type(got) is type(expected) and got == expected
            checks.append(result(key, clause, [] if ok else [f"expected {expected!r}, received {v.get(key, 'missing')!r}"]))
    checks.append(schedule(ctx, "rog_scope", "IC1", "rog_id"))
    checks.append(schedule(ctx, "ny_retention", "IC3", "batch_id"))
    path = ctx.submission_file("memorandum.docx")
    try:
        concepts = [
            ((str(gold["lead_rows"]), "three hundred sixty", "three hundred and sixty",
              "three-hundred-sixty", "three-hundred-and-sixty"),
             ("lead", "row", "data row", "export row", "record", "total lead")),
            ((str(gold["script_people"]), "nineteen"),
             ("people", "person", "script", "roster", "distinct", "name", "participant", "individual")),
        ]
        groups = [tuple(n + gap + u for n in nums for gap in (" ", "** ", "` ", "* ", "__ ", "-") for u in units)
                  for nums, units in concepts]
        doc = check_docx_work_product("c5_doc", "IC5", path, min_words=120,
            required_headings=("Scope", "Audit", "Preservation"),
            required_concept_groups=groups, forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = result("c5_doc", "IC5", ["corrupt memorandum.docx"])
    except Exception as exc:
        doc = result("c5_doc", "IC5", [f"{type(exc).__name__}: {path.name}"])
    return checks + [doc]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
