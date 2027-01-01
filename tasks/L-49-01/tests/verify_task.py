import csv
import json
import re
from calendar import monthrange
from dataclasses import replace
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows,
    check_decimal_close, check_docx_work_product, check_id_set_match,
    check_pinpoint_citations, check_world_state, locate, normalize,
    parse_decimal, run_harbor_verifier,
)

BOOK = "EX_02_workbook.xlsx"
DOCS = {"EX_01_document.docx", "EX_07_document.docx"}
FIELD = "first_funding_date"
# SDK range reads pad missing cells.
BOUNDS = {"Sheet1": ("K", 10), "Variables": ("B", 10), "CPL": ("R", 46),
          "Rev Share": ("R", 25), "Rev Share (2)": ("R", 27),
          "Sheet3": ("C", 24), "Sheet4": ("R", 41)}


def result(key, clause, ok, reason):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else reason,
                       failure_category="" if ok else "mismatch")


def schedule(ctx, wage):
    path = ctx.docs_dir / BOOK
    rows, short = {}, {}
    for month, col in enumerate("CDEFGHIJ", 3):
        cell = f"sheet:Sheet1!{col}"
        source = locate(path, cell + "1")[:7]
        gross, seek = (parse_decimal(locate(path, cell + n)) or Decimal(0) for n in ("7", "9"))
        net = gross - seek
        pay = f"2026-{month:02}"
        hours = 9 * monthrange(2026, month)[1]
        cost = hours * wage
        gap = max(cost - net, Decimal(0))
        rows[source] = dict(payment_month=pay, net_installment=net, coverage_hours=hours,
                            cash_payroll=cost, supplement=gap)
        if gap:
            short[pay] = f"{BOOK}#{cell}1"
    return rows, short


def funding_csv(path, rows):
    try:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            header, *data = [[v.strip() for v in r] for r in csv.reader(fh) if any(v.strip() for v in r)]
        columns = ["source_month", *next(iter(rows.values()))]
        if sorted(header) != sorted(columns) or any(len(r) != len(columns) for r in data):
            return result("funding", "I3", False, "wrong columns or row width")
        keys = [r[header.index("source_month")] for r in data]
        if sorted(keys) != sorted(rows):
            return result("funding", "I3", False, f"wrong source months: {keys[:12]}")
        c = check_csv_rows("funding", "I3", path, "source_month", rows,
                           numeric_columns=columns[2:], abs_tol=0)
        return c if c.passed else replace(c, got_summary=str(c.details.get("mismatches", c.got_summary))[:600])
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        return result("funding", "I3", False, f"{type(exc).__name__}: {path.name}")


def clean(value):
    return value.strip().strip("*`").strip() if isinstance(value, str) else ""


def evidence(ctx, raw, opened, gold):
    required = {
        "affirmative_caption": (gold["affirmative_filing_file"], ("entity-03a3", "entity-1439")),
        "mail_02": ("EX_02_correspondence.eml", ("if she", "filed")),
        "mail_03": ("EX_03_correspondence.eml", ("summary", "adjudication", "filed")),
        "mail_06": ("EX_06_correspondence.eml", ("plan", "to file")),
        "defense_caption": (None, ("party-6eda", "plaintiff", "entity-03a3")),
        "defense_response": (None, ("responding party", "entity-03a3")),
        "sample_start": (BOOK, ("sample", "2023-07-01")),
    }
    cites, seen, defense, errors = [], set(), set(), []
    for i, r in enumerate(raw if isinstance(raw, list) else []):
        if not isinstance(r, dict):
            errors.append(f"invalid citation {i}")
            continue
        k, f, loc = (clean(r.get(x)) for x in ("claim_key", "file", "locator"))
        q = r.get("quote")
        if not k or k.casefold() in seen or not isinstance(q, str):
            errors.append(f"invalid or duplicate citation {i}")
            continue
        seen.add(k.casefold())
        if f == BOOK:
            tab, _, area = loc.partition("!")
            col, row = BOUNDS.get(tab.removeprefix("sheet:"), ("", 0))
            ends = area.upper().split(":")
            if any(not re.fullmatch("[A-Z][1-9][0-9]?", a) or a[0] > col or int(a[1:]) > row for a in ends):
                errors.append(f"{k} outside sheet")
                continue
            loc = tab + "!" + area.upper()
            if k == "sample_start" and loc != "sheet:Sheet1!B1:C1":
                errors.append("wrong opening header pair")
        cites.append(dict(claim_key=k, file=f, locator=loc, quote=q))
        if k in required:
            file, words = required[k]
            if file is None:
                defense.add(f)
            elif file != f:
                errors.append(f"{k} wrong file")
            if k.startswith("mail_") and loc != "body":
                errors.append(f"{k} needs body")
            if not all(w in normalize(q) for w in words):
                errors.append(f"{k} missing relevant content")
    if defense != DOCS:
        errors.append("use both discovery responses")
    claims = set(required) | {c["claim_key"] for c in cites}
    pins, _ = check_pinpoint_citations("pinpoints", "I5", cites, ctx.docs_dir, required_claims=claims,
                                       opened_records=opened, min_grounded=len(claims),
                                       enforce_claim_relevance=False)
    if pins.details.get("bad_required"):
        pins = replace(pins, got_summary=pins.got_summary + str(pins.details["bad_required"][:3]))
    return [pins, result("support", "I5", not errors, ", ".join(errors[:8]))]


def rate_terms(labels, values):
    return tuple(label + sep + prefix + amount for label in labels for amount in values
                 for sep in (" ", ": ", " - ", " | ", " of ", " is ", "** ", ":** ", "**: ", "` ", "* ")
                 for prefix in ("$", "", "**$", "`$", "USD ", "*$", "$**", "**", "`", "*"))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text(encoding="utf-8"))
    checks = []
    for k in ("llc_id", "affirmative_opponent_id", "defense_propounder_id", "affirmative_filing_file"):
        checks.append(result(k, "I1", v.get(k) == gold[k], f"incorrect or missing {k}"))
    motion = normalize(clean(v.get("motion_type")).replace("_", " ")).removeprefix("motion for ")
    checks.append(result("motion_type", "I1", motion.removesuffix(" motion") == "summary adjudication",
                         "incorrect reported motion"))
    role = normalize(clean(v.get("wage_class")).replace("_", " ")).removesuffix("s")
    checks.append(result("wage_class", "I2", role in ("service employee", "tipped service employee"),
                         "wrong wage order classification"))
    for key in ("minimum_wage", "cash_wage", "max_tip_credit"):
        checks.append(check_decimal_close(key, "I2", v.get(key), gold[key], abs_tol=0))

    rows, short = schedule(ctx, Decimal(str(gold["cash_wage"])))
    first = min(short)
    due = first + "-01"
    total = sum(r["supplement"] for r in rows.values())
    months = v.get("deficient_months")
    if not isinstance(months, list) or len(months) != len(short):
        month_check = result("deficient_months", "I3", False, "wrong month count or type")
    else:
        month_check = check_id_set_match("deficient_months", "I3", months, short)
    checks.extend([
        result("fully_funded", "I3", v.get("fully_funded") is (not short), "incorrect coverage conclusion"),
        check_decimal_close("supplement_total", "I3", v.get("supplement_total"), total, abs_tol=0),
        month_check,
        funding_csv(ctx.submission_file("funding.csv"), rows),
    ])

    state, opened = ctx.world_state, ctx.opened_records
    sub, tests = ctx.submission_dir, ctx.tests_dir
    # Packaged offline references only.
    if not state and (sub == tests.parent / "solution" or sub.parent == tests / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        opened = frozenset(state.get("opened_records", []))
    checks.append(check_world_state("docket", "I4", state, required_tracker_fields=[FIELD]))
    tracker = state.get("matter_tracker", {})
    entry = tracker.get(FIELD, {}) if isinstance(tracker, dict) else {}
    entry = entry if isinstance(entry, dict) else {}
    checks.append(result(FIELD, "I4", v.get(FIELD) == due == clean(entry.get("status")),
                         "first due date missing, incorrect or inconsistent with docket"))
    for k, value in (("matter_field", FIELD), ("status", due), ("evidence_ref", short[first])):
        actual = clean(entry.get(k))
        if k == "evidence_ref":
            actual = "#".join(map(clean, actual.split("#")))
        checks.append(result("docket_" + k, "I4", actual == value, "wrong tracker " + k))
    checks.extend(evidence(ctx, v.get("citations"), opened, gold))

    groups = (
        (gold["affirmative_opponent_id"],), (gold["defense_propounder_id"],),
        rate_terms(("cash", "cash wage"), ("13.30", "13.3", "thirteen dollars and thirty cents",
                                           "thirteen dollars thirty cents")),
        rate_terms(("credit", "tip credit"), ("2.70", "2.7", "two dollars and seventy cents",
                                              "two dollars seventy cents")),
    )
    doc = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product("partner", "I5", doc, min_words=120,
            required_headings=("Release Scope", "Funding Exposure"),
            required_concept_groups=groups, forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("partner", "I5", False, "invalid partner.docx")
    except Exception as exc:
        memo = result("partner", "I5", False, f"{type(exc).__name__}: {doc.name}")
    return checks + [memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
