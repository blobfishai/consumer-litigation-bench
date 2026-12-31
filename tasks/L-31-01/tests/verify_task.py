"""Grade the commercial brokerage audit against the locked exhibits."""
import csv
from dataclasses import replace
import json
import re

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, locate, run_harbor_verifier,
)

NY, ROSTER, DC = "C1_NY_RETENTION", "C2_ESI_ROSTER", "C3_DC_NONCOMPETE"
PINS, STATE, MEMO = "C4_PINPOINTS", "C5_WORLD_STATE", "C6_MEMO_DOCX"


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="mismatch" if errors else "")


def schedule(ctx, name, clause, key):
    path = ctx.submission_file(name)
    with (ctx.oracle_dir / name).open() as source:
        expected = {row[key]: row for row in csv.DictReader(source)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as source:
            rows = [row for row in csv.reader(source) if any(cell.strip() for cell in row)]
        if not rows or sorted(cell.strip() for cell in rows[0]) != sorted(next(iter(expected.values()))):
            return result(key, clause, ["incorrect headers"])
        if len(rows) != len(expected) + 1:
            return result(key, clause, [f"received {len(rows)-1} rows, need {len(expected)}"])
        check = check_csv_rows(key, clause, path, key, expected, abs_tol=0)
        bad = check.details.get("mismatches", [])
        if bad:
            where = [row["row_key"] + "/" + row.get("col", "missing") for row in bad[:5]]
            return replace(check, got_summary=check.got_summary + " " + ", ".join(where))
        return check
    except (OSError, UnicodeError, csv.Error) as exc:
        return result(key, clause, [f"{type(exc).__name__}: {path.name}"])


def plain(value):
    return " ".join(value.casefold().split())


def unstyle(value):
    return value.strip().strip("*` ").strip()


def citations(ctx, submitted, gold, anchors):
    files = {pin["claim_key"]: pin["file"] for pin in gold}
    pins, errors, seen = [], [], set()
    for index, pin in enumerate(submitted if isinstance(submitted, list) else []):
        fields = ("claim_key", "file", "locator", "quote")
        if not isinstance(pin, dict) or not all(isinstance(pin.get(field), str) and pin[field].strip()
                                                for field in fields):
            errors.append(f"citation {index+1} incomplete")
            continue
        key, file, loc, quote = (pin[field].strip() for field in fields)
        loc = unstyle(loc)
        if key in seen:
            errors.append(f"duplicate claim {key}")
        seen.add(key)
        if file not in files.values() or file != files.get(key, file):
            errors.append(f"{key} wrong file")
            continue
        patterns = {".pdf": "page:[1-9][0-9]*", ".csv": "row:[1-9][0-9]*",
                    ".xlsx": r"sheet:[^!]+!([A-Z]{1,3})[1-9][0-9]{0,6}(:\1[1-9][0-9]{0,6})?"}
        path = ctx.docs_dir / file
        if len(loc) > 80 or not re.fullmatch(patterns[path.suffix], loc):
            errors.append(f"{key} invalid locator")
            continue
        span = locate(path, loc)
        text = plain(quote)
        if text not in plain(span) or (path.suffix == ".xlsx" and not all(span.split("\n"))):
            errors.append(f"{key} ungrounded span")
        if key in anchors and not any(all(plain(term) in text for term in group) for group in anchors[key]):
            errors.append(f"{key} missing subject evidence")
        pins.append(dict(claim_key=key, file=file, locator=loc, quote=quote))
    errors.extend(f"{key} missing citation" for key in sorted(files.keys() - seen))
    # Validate each supplemental claim under the same read and grounding requirements.
    check, _ = check_pinpoint_citations("chk_pinpoints", PINS, pins, ctx.docs_dir,
        required_claims=seen.union(files), opened_records=ctx.opened_records,
        min_grounded=len(files), enforce_claim_relevance=False)
    return [check, result("evidence_links", PINS, errors)]


def actions(state, required, verdict):
    tags, holds, tracker = "production_tags", "litigation_holds", "matter_tracker"
    check = check_world_state("chk_world_state", STATE, state, required_production_tag_ids=required[tags],
        required_hold_custodians=required[holds], required_tracker_fields=required[tracker])
    errors, scopes, dates = [], set(), []
    for group in (tags, holds, tracker):
        entries, expected = state.get(group), required[group]
        if not isinstance(entries, dict):
            errors.append(f"{group} missing or malformed")
            continue
        if entries.keys() != expected.keys():
            errors.append(f"{group} missing or extra IDs")
        for key, entry in expected.items():
            row = entries.get(key)
            if not isinstance(row, dict):
                errors.append(f"missing {key}")
                continue
            for field, target in entry.items():
                value = row.get(field)
                if field == "scope_summary":
                    summary = plain(value) if isinstance(value, str) else ""
                    if len(summary) < 15 or summary in scopes:
                        errors.append(f"{key} scope length or duplicate")
                    scopes.add(summary)
                    continue
                if field == "evidence_ref" and isinstance(value, str):
                    value = "#".join(unstyle(part) for part in value.split("#"))
                if field == "status" and isinstance(value, str):
                    dates.append(value)
                if value != target:
                    errors.append(f"{key} {field}")
    if state.get("privilege_log"):
        errors.append("unexpected privilege log")
    if not dates or max(dates) != verdict.get("last_expiry"):
        errors.append("tracker maximum disagrees with last_expiry")
    return [check, result("matter_entries", STATE, errors)]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    def oracle(name):
        return json.loads((ctx.oracle_dir / name).read_text(encoding="utf-8"))

    # Only packaged examples have local snapshots. Never accept an artifact as live state.
    sub, tests = ctx.submission_dir, ctx.tests_dir
    if not ctx.world_state and (sub == tests.parent / "solution" or sub.parent == tests / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))

    verdict, gold = ctx.read_submission_json(), oracle("verdict.json")
    out = []
    for key, clause in [("ny_retention_yrs", NY), ("ny_reps", ROSTER), ("exc_cnt", ROSTER),
                        ("dc_2026_cutoff", DC)]:
        value = verdict.get(key)
        if clause != DC and type(value) is not int:
            out.append(result(key, clause, ["integer required"]))
        else:
            out.append(check_decimal_close(key, clause, value, gold[key], abs_tol=500 if clause == DC else 0))
    for key in ("first_expiry", "last_expiry"):
        value = verdict.get(key)
        if isinstance(value, str) and len(value.strip()) == 10:
            out.append(check_date_equiv(key, NY, value, gold[key]))
        else:
            out.append(result(key, NY, ["expected YYYY-MM-DD"]))
    for key, clause in (("purge_permitted", NY), ("harper_written_delivery", PINS)):
        out.append(result(key, clause, [] if verdict.get(key) is gold[key] else [f"expected {gold[key]}"]))
    for key, clause in (("dc_eligible", DC), ("dc_barred", DC), ("harper_exhibits", PINS)):
        value = verdict.get(key)
        if isinstance(value, list) and len(value) == len(gold[key]) and all(isinstance(item, str) for item in value):
            out.append(check_id_set_match(key, clause, value, gold[key]))
        else:
            out.append(result(key, clause, ["wrong list size or type"]))
    out.append(schedule(ctx, "disclosure_retention_schedule.csv", ROSTER, "send_date"))
    out.append(schedule(ctx, "dc_noncompete_audit.csv", DC, "rep_id"))
    out.extend(citations(ctx, verdict.get("citations"), gold["citations"], oracle("anchors.json")))
    out.extend(actions(ctx.world_state, oracle("world_state.json"), verdict))

    # C2 and C3 audit the figures. C6 reconciles the two DOCX headings to those figures.
    layout = oracle("headlines.json")
    retention, evidence, transfers = layout["headings"]
    sends = verdict.get("exc_cnt")
    ids = verdict.get("dc_eligible")
    eligible = len(ids) if isinstance(ids, list) else len(gold["dc_eligible"])
    if type(sends) is not int:
        sends = gold["exc_cnt"]
    groups = []
    for title, unit, count in ((retention, "sends", sends), (transfers, "eligible", eligible)):
        forms = layout[unit].get(str(count), (str(count), f"{count:,}"))
        groups.append(tuple(f"{title} ({n} {unit})" for n in forms))
    path = ctx.submission_file("compliance_advisory_memo.docx")
    memo = check_docx_work_product("chk_memo_headings", MEMO, path, min_words=120,
        required_headings=(retention, evidence, transfers),
        required_concept_groups=groups, forbidden_phrases=())
    if memo.failure_category == "corrupt_artifact":
        memo = replace(memo, got_summary=f"invalid document: {path.name}")
    return out + [memo]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
