import csv
import json
import re
import sys
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)

COURT = ("united states district court", "central district", "california")
ANCHORS = {
    "invoice": ("net payments", "6,545.70", "amount due usd 0.00"),
    "earlier_estimate": ("over $35,000", "9.99%"),
    "later_estimate": ("below $50,000|under $50,000", "11.99%"),
    "standalone": ("below $70,000", "11.99%"),
    "questionnaire": ("above $35,001", "9.99%"),
    "cards": ("business", "standard", "card"),
    "court_1": COURT, "court_2": COURT,
}


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:16]) or "ok",
                       failure_category="mismatch" if errors else "")


def plain(s):
    return " ".join(s.casefold().split()) if isinstance(s, str) else ""


def unstyle(s):
    return str(s).strip().strip("*`").strip()


def amount(key, value, expected):
    return check_decimal_close(key, "I1", value, expected, abs_tol=Decimal(0))


def evidence(ctx, submitted, sources):
    rows, seen, errors = [], set(), []
    fields = ("file", "locator", "claim_key", "quote")
    for i, c in enumerate(submitted if isinstance(submitted, list) else [], 1):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) for k in fields):
            errors.append(f"citation {i} missing string fields")
            continue
        key, file = plain(c["claim_key"]), c["file"]
        if not key or key in seen:
            errors.append(f"citation {i} blank or duplicate key")
            continue
        seen.add(key)
        if file not in sources.values() or file != sources.get(key, file):
            errors.append(f"citation {i} wrong source")
            continue
        loc = plain(unstyle(c["locator"]))
        kind = "page" if file.endswith(".pdf") else "paragraph"
        if not re.fullmatch(kind + r":[1-9][0-9]*", loc):
            errors.append(f"citation {i} expected {kind}:N")
            continue
        quote = plain(c["quote"])
        if any(not any(t in quote for t in group.split("|")) for group in ANCHORS.get(key, ())):
            errors.append(key + " incomplete supporting span")
        rows.append(dict(c, claim_key=key, locator=loc))
    errors.extend("missing " + k for k in sorted(sources.keys() - seen))
    # Treat supplemental citations as required for grounding.
    required = seen | sources.keys()
    pins, _ = check_pinpoint_citations(
        "pinpoints", "I4", rows, ctx.docs_dir, required_claims=required,
        opened_records=ctx.opened_records, min_grounded=len(required), enforce_claim_relevance=False)
    if bad := pins.details.get("bad_required"):
        pins = replace(pins, got_summary=pins.got_summary + " " + ", ".join(bad[:4]))
    return [result("citation_content", "I4", errors), pins]


def schedule(ctx):
    name = "exam_plan.csv"
    with (ctx.oracle_dir / name).open(encoding="utf-8") as stream:
        gold = {r["case_id"]: r for r in csv.DictReader(stream)}
    packets = ("court_packet", "creditor_packet")
    scalar = {k: {h: v for h, v in r.items() if h not in packets} for k, r in gold.items()}
    errors, seen = [], set()
    try:
        path = ctx.submission_file(name)
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            reader.fieldnames = [h.strip() for h in reader.fieldnames or []]
            if sorted(reader.fieldnames) != sorted(next(iter(gold.values()))):
                return [result("calendar", "I3", ["incorrect header"])]
            for r in reader:
                if None in r or not any(map(plain, r.values())):
                    continue
                key = plain(r["case_id"])
                if key not in gold or key in seen:
                    errors.append(f"line {reader.line_num} unexpected or duplicate case")
                    continue
                seen.add(key)
                for h in packets:
                    if sorted(map(plain, (r[h] or "").split("|"))) != sorted(plain(gold[key][h]).split("|")):
                        errors.append(key + "." + h)
        errors.extend("missing " + k for k in sorted(gold.keys() - seen))
        cal = check_csv_rows("calendar", "I3", path, "case_id", scalar, abs_tol=Decimal(0))
        issues = [m["row_key"] + "." + m.get("col", "missing") for m in cal.details.get("mismatches", [])]
        if issues:
            cal = replace(cal, got_summary=", ".join(issues))
        return [cal, result("packet_recipients", "I3", errors)]
    except (OSError, ValueError, csv.Error) as exc:
        return [result("calendar", "I3", [f"{type(exc).__name__}: {name}"])]


def court_name(value):
    s = re.sub(r"[,()–—-]", " ", plain(value).replace(".", ""))
    s = " ".join(s.split()).replace("united states", "us").replace(" for the ", " ")
    return s.removeprefix("the ").replace(" for ", " ").replace(" of california", " california")


def headlines(title, values):
    return tuple(title + sep + mark + value for value in values
                 for sep in (" — ", ": ", " ", " | ", " (", "—", " **— ", "** — ", " —", "— ", " · ")
                 for mark in ("", "**", "*", "`", "[", "<", "_", "Form "))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    v = ctx.read_submission_json("verdict.json")
    checks = [amount(k, v.get(k), x) for k, x in gold.items() if k.endswith("_usd")]
    prices = v.get("pricing") if isinstance(v.get("pricing"), list) else []
    indexed = {plain(p.get("role")): p for p in prices if isinstance(p, dict)}
    roles = [p["role"] for p in gold["pricing"]]
    checks.append(check_id_set_match("pricing_roles", "I1", indexed.keys(), roles))
    errors = [] if len(prices) == len(indexed) == len(roles) else ["pricing count or duplicate"]
    for row in gold["pricing"]:
        role = row["role"]
        item = indexed.get(role, {})
        if item.get("file") != row["file"]:
            errors.append(role + " file")
        checks.append(amount(role + "_fee", item.get("fee_usd"), row["fee_usd"]))
    checks.append(result("instruments", "I1", errors))
    linked = v.get("governing_file", "") == gold["governing_file"]
    checks.append(result("governing_file", "I1", [] if linked else ["instrument link"]))
    correct = court_name(v.get("caption_court")) == court_name(gold["caption_court"])
    checks.append(result("forum", "I2", [] if correct else ["court or district"]))
    judgment = v.get("state_fee_judgment") is gold["state_fee_judgment"]
    checks.append(result("judgment", "I2", [] if judgment else ["state fee judgment finding"]))
    ids = v.get("appearance_ids")
    expected = gold["appearance_ids"]
    if not isinstance(ids, list) or len(ids) != len(expected) or not all(map(plain, ids)):
        ids = None
    checks.append(check_id_set_match("appearance_ids", "I3", ids, expected))
    checks.extend(schedule(ctx))
    refs = {c["claim_key"]: c for c in gold["citations"]}
    checks.extend(evidence(ctx, v.get("citations"), {k: c["file"] for k, c in refs.items()}))
    field = "INV-23366"
    checks.append(check_world_state("tracker", "I1", ctx.world_state, required_tracker_fields=[field]))
    tracker = ctx.world_state.get("matter_tracker")
    entry = tracker.get(field) if isinstance(tracker, dict) else None
    if not isinstance(entry, dict):
        entry = {}
    checks.append(amount("tracked_balance", entry.get("status"), gold["balance_usd"]))
    invoice = refs["invoice"]
    errors = []
    if entry.get("matter_field") != field:
        errors.append("invoice ID")
    ref, _, loc = unstyle(entry.get("evidence_ref")).partition("@")
    if unstyle(ref) != invoice["file"] or plain(unstyle(loc)) != invoice["locator"]:
        errors.append("balance evidence")
    checks.append(result("tracker_source", "I1", errors))
    form = gold["advice_form"]
    label = plain(v.get("advice_form")).replace("‑", "-").replace("–", "-")
    checks.append(result("advice_form", "I5", [] if label == plain(form) else ["memo form code"]))
    try:
        fees = ("860", "$860", "$ 860", "USD 860", "USD $860", "US$860", "eight hundred sixty",
                "eight hundred and sixty", "USD eight hundred sixty", "USD eight hundred and sixty")
        forms = [form.replace("-", d) for d in ("-", " ", "", "‑", "- ", " - ", " -")]
        memo = check_docx_work_product(
            "memo", "I5", ctx.submission_file("partner_memo.docx"), min_words=120,
            required_headings=("Record and Fees", "Examination Advice"),
            required_concept_groups=(
                ("INV-23366", "INV 23366", "INV23366", "INV‑23366"),
                ("43,000", "43000", "43k", "43 thousand", "43 000",
                 "forty-three thousand", "forty three thousand", "forty‑three thousand"),
                headlines("Record and Fees", fees),
                headlines("Examination Advice", forms)),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="invalid partner_memo.docx")
        checks.append(memo)
    except Exception as exc:
        checks.append(result("memo", "I5", [f"{type(exc).__name__}: partner_memo.docx"]))
    return checks


if __name__ == "__main__":
    if "--submission-dir" in sys.argv and not any(a.startswith("--world-state") for a in sys.argv):
        folder = Path(sys.argv[sys.argv.index("--submission-dir") + 1])
        sys.argv.extend(["--world-state", str(folder / "world_state.json")])
    run_harbor_verifier(grade_task)
