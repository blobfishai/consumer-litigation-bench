"""Reconstruct Nebraska settlement claims from the locked histories and CRM exports."""
import csv
import re
from dataclasses import replace
from datetime import datetime
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    locate, run_harbor_verifier,
)

# Neb. Rev. Stat. § 25-2802(1), (4), Laws 2024, LB 139. Inclusive from July 1, 2025.
LIMIT = Decimal("7500")
REVERSAL = Decimal("1500")
HISTORIES = ("EX_01_document.docx", "EX_04_document.docx", "ec1a3c85_EX_04_document.docx")
EXPORTS = ("EX_01_workbook.xlsx", "EX_02_structured.csv")
REGISTER = "d77cbf7b_EX_01_workbook.xlsx"
COLUMNS = {
    "I1": ("agreement_date", "proposal_high"),
    "I2": ("gross_refund", "reversal_credit", "net_demand"),
    "I3": ("full_recovery_eligible", "jurisdictional_shortfall"),
}


def reconcile(docs):
    claims = {"columns_" + REGISTER: ((REGISTER,), ("Date", "Client's Name", "Sources"))}
    owners = {}
    for name in EXPORTS:
        for n in range(2, 6):
            if name.endswith(".xlsx"):
                fields = locate(docs / name, f"sheet:Sheet1!A{n}:C{n}").splitlines()
            else:
                fields = locate(docs / name, f"row:{n}").split(" | ")
            party, lead, opportunity = fields[:3]
            owners[opportunity] = party
            claims["opportunity_" + opportunity] = (EXPORTS, (party, lead, opportunity))

    filings, eligible = {}, []
    for name in HISTORIES:
        path = docs / name
        party = locate(path, "paragraph:2").split()[0].rstrip(",")
        low, high = locate(path, "paragraph:5").rstrip(".").split()[-1].split("-")
        claims["proposal_" + party] = ((name,), ("proposal", low, high))
        signed = locate(path, "paragraph:6").split()[3]
        maximum = Decimal(high[1:].replace(",", ""))
        gross = maximum * Decimal("0.125")
        credit = REVERSAL * list(owners.values()).count(party)
        net = gross - credit
        if net <= LIMIT:
            eligible.append(party)
        filings[party] = dict(
            agreement_date=datetime.strptime(signed, "%m/%d/%Y").date().isoformat(),
            proposal_high=maximum, gross_refund=gross, reversal_credit=credit, net_demand=net,
            full_recovery_eligible=str(net <= LIMIT).lower(), jurisdictional_shortfall=max(net - LIMIT, 0),
        )
    unmatched = [oid for oid, party in owners.items() if party not in filings]
    return filings, eligible, unmatched, claims


def schedule(path, rows):
    try:
        with path.open(encoding="utf-8-sig", newline="") as src:
            reader = csv.reader(src)
            header = [s.strip() for s in next(reader, [])]
            party = header.index("party_id")
            keys = [r[party].strip() for r in reader if any(s.strip() for s in r)]
        expected = {"party_id"} | {col for group in COLUMNS.values() for col in group}
        valid = sorted(keys) == sorted(rows) and sorted(header) == sorted(expected)
        yield CheckResult("claimants", "I1", valid, expected_summary="exact columns and unique claimant IDs",
                          got_summary=f"columns={header[:10]}, ids={keys[:8]}")
        for clause, fields in COLUMNS.items():
            subset = {k: {f: r[f] for f in fields} for k, r in rows.items()}
            result = check_csv_rows("filings_" + clause, clause, path, "party_id", subset,
                                    abs_tol=Decimal(0))
            errors = result.details.get("mismatches", [])
            if errors:
                result = replace(result, got_summary=str(errors[:6]))
            yield result
    except (OSError, UnicodeError, csv.Error, ValueError, IndexError) as exc:
        yield CheckResult("filings_read", "I1", False, got_summary=f"{type(exc).__name__}: {path.name}")


def evidence(ctx, entries, claims):
    errors, cited, seen, exports = [], [], set(), set()
    for i, entry in enumerate(entries if isinstance(entries, list) else []):
        fields = ("claim_key", "file", "locator", "quote")
        if not isinstance(entry, dict) or not all(
            isinstance(entry.get(k), str) and entry[k].strip() for k in fields
        ):
            errors.append(f"citation {i}: missing string field")
            continue
        key, name, loc, quote = (entry[k].strip() for k in fields)
        if key in seen:
            errors.append(f"duplicate {key}")
        seen.add(key)
        files, tokens = claims.get(key, (HISTORIES + EXPORTS + (REGISTER,), ()))
        if name not in files:
            errors.append(f"{key}: wrong exhibit")
            continue
        if files == EXPORTS:
            exports.add(name)
        loc = loc.strip(" *_`")
        path = ctx.docs_dir / name
        if name.endswith(".xlsx"):
            tab, _, area = loc.partition("!")
            if not re.fullmatch(r"[A-Za-z]{1,3}[0-9]{1,7}(:[A-Za-z]{1,3}[0-9]{1,7})?", area) or not all(
                locate(path, tab + "!" + cell) for cell in area.split(":")
            ):
                errors.append(f"{key}: invalid cell bounds")
                continue
        elif not re.fullmatch(r"(paragraph|row):[0-9]+", loc):
            errors.append(f"{key}: invalid locator")
            continue
        if not all(t.casefold() in quote.casefold() for t in tokens):
            errors.append(f"{key}: missing supporting terms")
        if " ".join(quote.split()).casefold() not in " ".join(locate(path, loc).split()).casefold():
            errors.append(f"{key}: nonverbatim quote")
        cited.append(dict(entry, locator=loc))
    if exports != set(EXPORTS):
        errors.append("opportunity citations must cover both exports")
    yield CheckResult("evidence_links", "I4", not errors, got_summary=str(errors[:10]))
    # Check every extra citation too. ID relevance is conjunctive above.
    result, _ = check_pinpoint_citations(
        "pinpoints", "I4", cited, ctx.docs_dir, required_claims=set(claims) | seen,
        opened_records=ctx.opened_records if ctx.world_state or ctx.opened_records else None,
        enforce_claim_relevance=False, min_grounded=len(claims),
    )
    bad = result.details.get("bad_required", [])
    yield replace(result, got_summary=f"{result.got_summary} {bad[:4]}") if bad else result


def headline(label, amount, *words):
    numbers = (str(amount), f"{amount:,}", *words)
    # The renderer retains inline Markdown. Match the financial labels locally.
    marks = ("", "**", "*", "`", "__", "_")
    styles = [("", "")] + [(m, n) for m in marks[1:] for n in ("", m)] + [("", m) for m in marks[1:]]
    return tuple(label + left + sep + right + unit + number
                 for sep in (" - ", " ", ": ", " | ", "-", " -", "- ")
                 for left, right in styles
                 for unit in ("$", "", "USD ", "$ ", "USD $")
                 for number in numbers)


def memorandum(path, total):
    try:
        result = check_docx_work_product(
            "memorandum", "I4", path, min_words=120,
            required_headings=("Filing Recommendations", "Reconciliation Exceptions"),
            required_concept_groups=(
                headline("Small claims maximum", int(LIMIT), "seven thousand five hundred",
                         "seven thousand, five hundred", "seven thousand and five hundred",
                         "seventy-five hundred", "seventy five hundred"),
                headline("Net principal", int(total), "twenty thousand seven hundred fifty",
                         "twenty thousand seven hundred and fifty", "twenty thousand, seven hundred fifty",
                         "twenty thousand, seven hundred and fifty"),
            ), forbidden_phrases=(),
        )
    except Exception as exc:
        return CheckResult("memorandum", "I4", False, got_summary=f"{type(exc).__name__}: {path.name}")
    if result.failure_category == "corrupt_artifact":
        return replace(result, got_summary=f"Invalid DOCX: {path.name}")
    return result


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json("verdict.json")
    rows, eligible, unmatched, claims = reconcile(ctx.docs_dir)
    total = sum(r["net_demand"] for r in rows.values())
    amounts = (
        ("aggregate_proposal_high", "I1", sum(r["proposal_high"] for r in rows.values())),
        ("aggregate_unmatched_reversals", "I2", REVERSAL * len(unmatched)),
        ("total_net_principal", "I2", total),
        ("jurisdictional_maximum", "I3", LIMIT),
    )
    checks = []
    for field, clause, target in amounts:
        value = v.get(field)
        if type(value) not in (int, float):
            checks.append(CheckResult(field, clause, False, got_summary=f"expected number, got {type(value).__name__}"))
        else:
            checks.append(check_decimal_close(field, clause, value, target, abs_tol=Decimal(0)))
    for field, clause, target in (("eligible_party_ids", "I3", eligible),
                                  ("unmatched_opportunity_ids", "I2", unmatched)):
        ids = v.get(field)
        if not isinstance(ids, list) or not all(isinstance(s, str) for s in ids):
            ids = None
        check = check_id_set_match(field, clause, ids, target)
        if check.passed and sorted(ids) != sorted(target):
            check = CheckResult(field, clause, False, got_summary="duplicate or inexact ID")
        checks.append(check)
    checks.extend(schedule(ctx.submission_file("filings.csv"), rows))
    checks.extend(evidence(ctx, v.get("citations"), claims))
    checks.append(memorandum(ctx.submission_file("memorandum.docx"), total))
    return checks


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
