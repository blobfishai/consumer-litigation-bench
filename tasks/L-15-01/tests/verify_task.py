"""Deterministic FTC filing and proof audit."""
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)


def result(key, clause, ok, issue):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else issue,
                       failure_category="" if ok else "value_mismatch")


def mapping(value):
    return value if isinstance(value, dict) else {}


def number(key, clause, value, target):
    return check_decimal_close(key, clause, value if type(value) in (int, float) else None,
                               target, abs_tol=Decimal(0))


# Alternative anchors within the actual quote. Every term in one group must occur.
SUPPORT = {
    "purpose": ("EX_12_record.pdf", [
        ("buy", "truck"), ("purchase", "tractor"), ("purchase", "truck"),
        ("truck for", "trucking business"),
    ]),
    "fee_basis": ("EX_13_record.pdf", [
        ("total funding", "approved"), ("total funding", "approval"),
        ("funding approval", "amounts approved"),
        ("funding approval", "%"), ("actual funding", "fees"),
    ]),
    "cash_access": ("EX_14_record.pdf", [
        ("access", "liquid cash"), ("accessible", "cash", "desired"),
        ("liquidation plan", "payment"), ("liquidation plan", "invoice"),
        ("one-time", "fee", "cash"), ("0-5%", "cash"),
    ]),
}


def pinpoints(ctx, submitted, extra, room):
    errors, pins, keys = [], [], set()
    if not isinstance(submitted, list) or not isinstance(extra, list) or len(submitted) + len(extra) > room:
        return [result("citation_list", "I2", False, "missing, malformed or excess citations")]
    for index, raw in enumerate(submitted + extra):
        row = mapping(raw)
        if not all(isinstance(row.get(k), str) and row[k].strip()
                   for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"{index}: missing citation field")
            continue
        key = row["claim_key"].strip().casefold()
        file = row["file"].strip()
        loc = row["locator"].strip(" *`\t\r\n").lower()
        if key in keys:
            errors.append(f"{index}: duplicate claim")
        keys.add(key)
        kind = "page" if file.endswith(".pdf") else "line"
        if file not in ctx.opened_records:
            errors.append(f"{index}: file not opened")
        if not re.fullmatch(kind + ":[1-9][0-9]*", loc) or "/" in file:
            errors.append(f"{index}: invalid citation identifier or locator")
            continue
        q = " ".join(row["quote"].casefold().split())
        if len(q.split()) < 5:
            errors.append(f"{index}: short excerpt")
        if key in SUPPORT:
            source, groups = SUPPORT[key]
            if index >= len(submitted) or file != source or not any(all(t in q for t in g) for g in groups):
                errors.append(f"{key}: missing support in evidence.json")
        pins.append(dict(row, claim_key=key, file=file, locator=loc))
    grounded, _ = check_pinpoint_citations(
        "grounding", "I2", pins, ctx.docs_dir, required_claims=sorted(set(SUPPORT) | keys),
        opened_records=ctx.opened_records, min_grounded=len(pins), enforce_claim_relevance=False)
    return [result("claim_support", "I2", not errors, ", ".join(errors)), grounded]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    expected = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    gold = json.loads((ctx.oracle_dir / "evidence.json").read_text())
    verdict = ctx.read_submission_json("verdict.json")
    evidence = ctx.read_submission_json("evidence.json")
    checks = []
    for key, target in expected.items():
        value = verdict.get(key)
        if key == "classification":
            label = str(value).lower().replace("-", "_").replace(" ", "_").strip("_")
            checks.append(result(key, "I1", label in (target, target.replace("_", "")),
                                 "wrong local motion category"))
        elif key == "reply_due_date":
            checks.append(check_date_equiv(key, "I1", value, target))
        elif key == "fee_difference_usd":
            checks.append(number(key, "I2", value, target))
        elif key == "authentication_count":
            checks.append(result(key, "I3", type(value) is int and value == target,
                                 "wrong number of sources requiring review"))
        else:
            checks.append(result(key, "I1", type(value) is int and value == target,
                                 f"{key}: incorrect or missing integer"))

    files = evidence.get("approval_files")
    checks.append(result("applicant_verification", "I2", files == gold["approval_files"],
                         "missing list or unsupported applicant verification"))
    for section in ("pricing", "transaction"):
        for key, target in gold[section].items():
            checks.append(number(key, "I2", mapping(evidence.get(section)).get(key), target))

    rows = evidence.get("recordings")
    rows = rows if isinstance(rows, list) else []
    audits = {r["audit_id"]: r for r in gold["recordings"]}
    checks.extend(pinpoints(ctx, evidence.get("citations"), verdict.get("citations", []), 80 - len(rows)))
    indexed = {r["audit_id"]: r for r in rows if isinstance(r, dict) and isinstance(r.get("audit_id"), str)}
    checks.append(result("audit_ids", "I3", len(rows) == len(indexed) and indexed.keys() == audits.keys(),
                         "missing, repeated or unexpected audit filename"))
    for i, (file, expected_row) in enumerate(audits.items(), 1):
        row = indexed.get(file, {})
        wrong = []
        for field in ("bytes", "source_sha256_prefix", "proves_pitch"):
            got = row.get(field)
            want = expected_row[field]
            if isinstance(got, str) and field == "source_sha256_prefix":
                got = got.lower()
            if type(got) is not type(want) or got != want:
                wrong.append(field)
        checks.append(result(f"source_{i}", "I3", not wrong, f"{file}: {', '.join(wrong)}"))
        checks.append(number(f"seconds_{i}", "I3", row.get("seconds"), expected_row["seconds"]))

    checks.append(check_id_set_match("opened_audits", "I3", ctx.opened_records, audits,
                                     allowed_extra=[s[0] for s in SUPPORT.values()]))
    checks.append(check_world_state("authentication", "I3", ctx.world_state, required_production_tag_ids=audits))
    tags = mapping(ctx.world_state.get("production_tags"))
    errors = [] if tags.keys() == audits.keys() else ["wrong authentication set"]
    for file in audits:
        tag = mapping(tags.get(file))
        required = dict(item_id=file, responsiveness="RESPONSIVE", bates_group="AUDIO_REVIEW",
                        objection_codes=["AUTHENTICATION"])
        errors.extend(f"{file}: {k}" for k, v in required.items() if tag.get(k) != v)
    checks.append(result("review_codes", "I3", not errors, ", ".join(errors)))

    # Match each memo budget line to the submitted cap. I1 measures the cap against the rule.
    groups = []
    for brief, key, word in (("Opening", "motion_limit_pages", "fifteen"), ("Reply", "reply_limit_pages", "five")):
        cap = verdict.get(key)
        variants = (cap, word) if cap == expected[key] else (cap,)
        groups.append([f"{brief}{label} | {mark}{n}{mark} |" for n in variants
                       for label in ("", "*", "**", "`") for mark in ("", "*", "**", "`")])
    path = ctx.submission_file("memorandum.docx")
    try:
        checks.append(check_docx_work_product(
            "memo", "I4", path, min_words=120, required_headings=("Filing", "Proof"),
            required_concept_groups=groups, forbidden_phrases=()))
    except Exception as exc:
        checks.append(result("memo", "I4", False, f"{type(exc).__name__}: {path.name}"))
    return checks


if __name__ == "__main__":
    # Offline CLI only. Live runs always use the separate, trusted world snapshot.
    if "--world-state" not in sys.argv and "--submission-dir" in sys.argv:
        folder = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if folder == tests.parent / "solution" or folder.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(folder / "world_state.json")])
    run_harbor_verifier(grade_task)
