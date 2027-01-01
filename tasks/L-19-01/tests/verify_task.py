"""California funding and guaranty review."""
import csv
import json
from dataclasses import replace
from datetime import datetime
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_id_set_match,
    check_pinpoint_citations, run_harbor_verifier,
)


def result(key, clause, passed, expected, reason):
    return CheckResult(key, clause, passed, expected_summary=expected,
                       got_summary="matched" if passed else reason,
                       failure_category="" if passed else "value_mismatch")


def findings(data, gold, estimate_files):
    for key, expected in gold.items():
        if key == "citations":
            continue
        value = data.get(key)
        if isinstance(expected, list):
            # Recovery filing advice belongs to the memo.
            clause = "I5" if key == "all_high_civil_files" else "I3"
            if not isinstance(value, list) or not all(isinstance(f, str) for f in value):
                yield result(key, clause, False, "filename array", "missing or invalid array")
                continue
            ids = [f.strip() for f in value]
            if len(set(ids)) != len(ids) or set(ids) - estimate_files:
                yield result(key, clause, False, "distinct estimate IDs", "duplicate or unknown file")
            else:
                yield check_id_set_match(key, clause, ids, expected)
        elif key.endswith("_date") or key == "valid_until":
            date = value.strip() if isinstance(value, str) else ""
            if len(date) > 10 and date[4] == date[7] == "-":
                date = ""
            yield check_date_equiv(key, "I1", date or "missing or invalid date", expected)
        elif type(expected) in (int, float):
            clause = "I3" if key.endswith("_excess_usd") else "I2"
            if type(value) in (int, float):
                yield check_decimal_close(key, clause, value, expected, abs_tol=Decimal(0))
            else:
                yield result(key, clause, False, str(expected), "missing or nonnumeric JSON value")
        else:
            clause = "I2" if key == "rate_file" else "I1"
            if isinstance(value, str):
                value = value.strip()
            if key == "signed_at" and isinstance(value, str):
                try:
                    value = datetime.fromisoformat(value).isoformat()
                except ValueError:
                    pass
            ok = key in data and type(value) is type(expected) and value == expected
            reason = "missing key" if key not in data else f"incorrect {key}"
            yield result(key, clause, ok, json.dumps(expected), reason)


def scenarios(estimates, gold):
    expected = {}
    rate = Decimal(str(gold["refund_rate"]))
    for item in estimates:
        for end in ("low", "high"):
            approved = Decimal(item[end])
            refund = approved * rate
            row = {"approval_usd": approved, "refund_usd": refund}
            for kind in ("no_fee", "fee_charged"):
                demand = min(refund, Decimal(gold[kind + "_ceiling_usd"]))
                row[kind + "_demand_usd"] = demand
                row[kind + "_excess_usd"] = refund - demand
            expected[item["file"] + "@" + end] = row
    return expected


def exposure(path, expected):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.reader(src)
        header = [s.strip() for s in next(reader, [])]
        if set(header) != {"scenario", *next(iter(expected.values()))}:
            return result("exposure", "I3", False, "exposure.csv columns", "incorrect or missing header")
        pos = header.index("scenario")
        keys = [r[pos].strip() if len(r) > pos else "" for r in reader if any(c.strip() for c in r)]
    if len(keys) != len(expected) or set(keys) != set(expected):
        return result("exposure", "I3", False, "unique complete scenarios",
                      f"rows={len(keys)}, missing={sorted(expected.keys()-set(keys))}, "
                      f"extra={len(set(keys)-expected.keys())}, duplicates={len(keys)-len(set(keys))}")
    checked = check_csv_rows("exposure", "I3", path, "scenario", expected, abs_tol=Decimal(0))
    if checked.details.get("mismatches"):
        cells = [(m["row_key"], m.get("col")) for m in checked.details["mismatches"]]
        return replace(checked, got_summary=f"{checked.got_summary} {cells[:3]}", details={"cells": cells})
    return checked


def citations(ctx, raw, evidence):
    pins = dict(evidence["pins"])
    for item in evidence["estimates"]:
        name = item["file"]
        pins["range:" + name] = {"file": name, "tokens": [f"${item[k]:,}" for k in ("low", "high")]}
    cleaned, issues, seen, relevant = [], [], set(), set()
    fields = ("claim_key", "file", "locator", "quote")
    for i, entry in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(entry, dict) or not all(isinstance(entry.get(k), str) and entry[k].strip() for k in fields):
            issues.append(f"citation {i+1} lacks required strings")
            continue
        key, file = entry["claim_key"].strip(), entry["file"].strip()
        if "/" in file or "\\" in file or key.startswith(("/", "\\")):
            issues.append(f"citation {i+1} needs a bare ID")
            continue
        kind, _, number = (s.strip().strip("`*_").strip() for s in entry["locator"].lower().partition(":"))
        number = number.lstrip("0")
        if kind not in ("page", "line") or not number.isdecimal():
            issues.append(f"{key} needs a single page or line number")
            continue
        if key in seen:
            issues.append(f"duplicate claim {key}")
        seen.add(key)
        pin = pins.get(key)
        if pin:
            text = " ".join(entry["quote"].casefold().split())
            if file != pin["file"]:
                issues.append(f"{key} cites wrong file")
            elif not all(token.casefold() in text for token in pin["tokens"]):
                issues.append(f"{key} lacks required evidence")
            else:
                relevant.add(key)
        cleaned.append(dict(entry, claim_key=key, file=file, locator=kind + ":" + number))

    missing = sorted(pins.keys() - seen)
    if missing:
        issues.append(f"missing sources: {missing}")
    grounded, unread = check_pinpoint_citations(
        "grounding", "I4", cleaned, ctx.docs_dir, required_claims=seen | pins.keys(),
        opened_records=ctx.opened_records if ctx.world_state or ctx.opened_records else None,
        min_grounded=len(pins), enforce_claim_relevance=False)
    relevant -= set(grounded.details["missing_claims"])
    unsupported = {}
    for key, pin in pins.items():
        if key in relevant and pin["file"] not in unread:
            continue
        fields = evidence["support"].get(key, [])
        if key == "rate" or key.startswith("range:"):
            fields = fields + evidence["portfolio_fields"]
        unsupported.update(dict.fromkeys(fields, key))
    sources = result("sources", "I4", not issues, "unique relevant passages", ", ".join(issues[:6]))
    return grounded, sources, unsupported


def ceiling_terms(label, amount, words):
    # Match adjacent cells in the SDK table text.
    prefixes = ("", "$", "$ ", "USD ", "USD $", "USD $ ", "US$", "US $", "US$ ", "US $ ")
    forms = [p + n for p in prefixes for n in (str(amount), f"{amount:,}")]
    for base in (words, words.replace("thousand ", "thousand, ")):
        for join in (" ", " and "):
            for last in ("twenty-five", "twenty five"):
                forms.append(base + join + last)
    marks = ("", "*", "**", "`", "_", "__", "***")
    return tuple(label + a + " | " + b + n for a in marks for b in marks for n in forms)


def partner(path, gold):
    return check_docx_work_product(
        "partner", "I5", path, min_words=120, require_table=True,
        required_headings=("Execution", "Authority", "Recovery"),
        required_concept_groups=(
            (gold["audit_file"],), (gold["release_file"],),
            ceiling_terms("No fee", gold["no_fee_ceiling_usd"], "three thousand one hundred"),
            ceiling_terms("Fee charged", gold["fee_charged_ceiling_usd"], "eight thousand one hundred"),
        ), forbidden_phrases=())


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_bytes())
    evidence = json.loads((ctx.oracle_dir / "gold_evidence.json").read_bytes())
    rows = scenarios(evidence["estimates"], gold)
    data = ctx.read_submission_json("verdict.json")
    grounding, sources, unsupported = citations(ctx, data.get("citations"), evidence)
    checks = [grounding, sources]
    for check in findings(data, gold, {row["file"] for row in evidence["estimates"]}):
        pin = unsupported.get(check.check_id)
        if pin and check.passed:
            check = replace(check, passed=False, score=0.0, failure_category="grounding",
                            got_summary=f"unsupported by {pin}")
        checks.append(check)
    for name, clause, fn, arg in (
        ("exposure.csv", "I3", exposure, rows),
        ("partner.docx", "I5", partner, gold),
    ):
        try:
            check = fn(ctx.submission_file(name), arg)
            if check.failure_category == "corrupt_artifact":
                check = replace(check, got_summary=f"Invalid format: {name}", details={})
        except Exception as exc:
            check = result(fn.__name__, clause, False, name, f"{type(exc).__name__}: {name}")
        checks.append(check)
    return checks


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
