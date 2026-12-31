import csv
from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations, run_harbor_verifier,
)

PORTFOLIOS = {
    "A": ("6d10ffc8_EX_02_structured.csv", 118000),
    "B": ("54511ff3_EX_02_structured.csv", 130000),
    "C": ("EX_02_structured.csv", 125000),
    "D": ("ccf034e8_EX_02_structured.csv", 128000),
}
FIELDS = ("SFA Compliance", "SFA Multiple Banks", "JFA Monthly Revenue")
COUNTS = ("candidate", "excluded", "reinstated", "credited")
CLAIMS = {"excluded", "reinstated"}


def reconcile(root):
    seen, credits, audit, evidence = set(), set(), {}, {}
    for name, _ in PORTFOLIOS.values():
        peaks, rows = {}, {}
        with (root / name).open(encoding="utf-8-sig", newline="") as src:
            for n, row in enumerate(csv.DictReader(src), 2):
                call = row["Call ID"]
                if call in seen:
                    continue
                rows[n] = tuple(row.values())
                values = peaks.setdefault(call, [-1] * 3)
                for i, field in enumerate(FIELDS):
                    if row[field]:
                        values[i] = max(values[i], int(row[field]))
        seen.update(peaks)
        counts = audit[name] = dict.fromkeys(COUNTS, 0)
        status = {}
        for call, (hits, banks, revenue) in peaks.items():
            if hits <= 0:
                continue
            counts["candidate"] += 1
            if banks != 0:
                kind = status[call] = "reinstated" if revenue > 0 else "excluded"
                counts[kind] += 1
                if kind == "excluded":
                    continue
            counts["credited"] += 1
            credits.add(call)
        for n, cells in rows.items():
            evidence[name, f"row:{n}"] = cells, status.get(cells[0])
    ids = set()
    for name in ("EX_01_structured.csv", "ccb933d5_EX_01_structured.csv"):
        with (root / name).open(newline="") as src:
            ids.update(r["callId"] for r in csv.DictReader(src) if r["callId"].isdigit())
    return audit, len(credits), len(ids - seen), evidence


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:8]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def schedule(path, audit):
    try:
        with path.open(encoding="utf-8-sig", newline="") as src:
            reader = csv.reader(src, strict=True)
            cols = [c.strip() for c in next(reader, [])]
            rows = [r for r in reader if any(c.strip() for c in r)]
        if sorted(cols) != sorted(["doc_id", *COUNTS]):
            return result("schedule", "I1", ["wrong columns"])
        ids = [r[cols.index("doc_id")].strip() for r in rows if len(r) == len(cols)]
        if len(rows) != len(audit) or set(ids) != set(audit):
            return result("schedule", "I1", ["need one full row per tracker"])
        check = check_csv_rows("schedule", "I1", path, "doc_id", audit, numeric_columns=COUNTS, abs_tol=0)
        bad = [m["row_key"] + "." + m.get("col", "row") for m in check.details.get("mismatches", [])]
        return check if check.passed else result("schedule", "I1", bad or [check.failure_category])
    except (OSError, UnicodeError, csv.Error) as exc:
        return result("schedule", "I1", [f"{type(exc).__name__}: {path.name}"])


def pins(ctx, items, evidence):
    errors, seen, unread = [], set(), set()
    opened = ctx.opened_records if ctx.world_state or ctx.opened_records else None
    for i, c in enumerate(items if isinstance(items, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) for k in
                ("claim_key", "file", "locator", "call_id", "quote")):
            errors.append(f"citation {i}: missing string field")
            continue
        key, name = c["claim_key"].strip().casefold(), c["file"].strip()
        loc = c["locator"].strip(" *`_\t\r\n").lower()
        if not key or key in seen:
            errors.append(f"citation {i}: empty or repeated claim")
            continue
        seen.add(key)
        if (name, loc) not in evidence:
            errors.append(f"citation {i}: unknown owner or row")
            continue
        cells, status = evidence[name, loc]
        if c["call_id"] != cells[0] or (key in CLAIMS and key != status):
            errors.append(f"citation {i}: call or disposition mismatch")
        # Numeric rows have no topic words. Match ID, rider readings and blanks together.
        quote = c["quote"].strip()
        display = " | ".join(cells).strip()
        if quote != ",".join(cells) and tuple(x.strip() for x in quote.split("|")) != cells:
            errors.append(f"citation {i}: incomplete or altered row")
            continue
        pin = dict(c, claim_key=key, locator=loc, file=name, quote=display)
        proof, missing = check_pinpoint_citations(
            "pin", "I4", [pin], ctx.docs_dir, required_claims=[key], opened_records=opened,
            enforce_claim_relevance=False, min_grounded=1)
        unread.update(missing)
        # Some full rows have fewer than five tokens.
        sparse = sum(bool(x) for x in cells) < 5 and proof.details.get("bad_required") == [
            f"[0]{key}:uninformative_quote:{display!r}"]
        if missing or not (proof.passed or sparse):
            errors.append(f"citation {i}: {proof.got_summary}")
    errors.extend(f"missing {k}" for k in sorted(CLAIMS - seen))
    return replace(result("citations", "I4", errors), failure_category="grounding" if errors else "",
                   details={"unread_cited_files": sorted(unread)})


def headline(title, forms):
    separators = (" - ", " ", ": ", " (", " | ", " · ", " - **", " **", "-", "- ", " -",
                  "** - ", " - *", " - `", " - (", " - _", "** - **", " - __")
    return tuple(title + sep + value for value in forms for sep in separators)


def grade_task(ctx: VerifierContext):
    v = ctx.read_submission_json("verdict.json")
    audit, total, unmatched, evidence = reconcile(ctx.docs_dir)
    gross = {}
    for i, (name, base) in PORTFOLIOS.items():
        earned = audit[name]["credited"]
        gross[i] = base + (min(earned, 1000) if i == "A" else earned)
    # ORS 653.295(1), (7) and BOLI 2026 table.
    threshold = Decimal("119541")
    due = date(2026, 1, 15) + timedelta(days=30)
    gaps = {i: max(0, threshold + Decimal("0.01") - pay) for i, pay in gross.items()}
    unpaid, guarantees, neither = [], {}, []
    for i, pay in gross.items():
        received = date(2026, 2, 24) if i == "D" else date(2026, 1, 20)
        if received > due:
            neither.append(i)
        elif i in "ACD" and pay > threshold:
            unpaid.append(i)
        else:
            guarantees[i] = max(Decimal(pay), threshold) / 2

    budget = sum(guarantees.values()) * 6 / 12

    def number(key, clause, target):
        return check_decimal_close(key, clause, v.get(key), target, abs_tol=0)

    def ids(key, expected):
        got = v.get(key)
        if not isinstance(got, list) or len(got) != len(expected):
            return result(key, "I3", ["invalid ID list"])
        return check_id_set_match(key, "I3", got, expected)

    def money(key, clause, values):
        m = v.get(key)
        if not isinstance(m, dict):
            m = {}
        yield result(key + "_ids", clause, sorted(m.keys() ^ values.keys()))
        for i, value in values.items():
            yield check_decimal_close(key + "_" + i, clause, m.get(i), value, abs_tol=0)

    # Keep each conclusion and its inputs together.
    def finding(key, clause, *parts):
        return result(key, clause, [f"{p.check_id}: {p.failure_category}" for p in parts if not p.passed])

    checks = [
        schedule(ctx.submission_file("commission_audit.csv"), audit),
        number("unique_count", "I1", total),
        number("unmatched_transcript_count", "I1", unmatched),
        finding("annual_pay", "I2", *money("gross_usd", "I2", gross)),
        finding("notice_and_delivery", "I3", number("offer_notice_days", "I3", 14),
                number("copy_days", "I3", 30),
                check_date_equiv("copy_due", "I3", v.get("copy_due"), due.isoformat())),
        finding("as_signed", "I3", ids("unpaid", unpaid), number("threshold_usd", "I3", threshold),
                *money("top_up_usd", "I3", gaps)),
        finding("written_alternative", "I3", ids("neither", neither),
                *money("guarantee_usd", "I3", guarantees)),
        pins(ctx, v.get("citations"), evidence),
        number("budget_usd", "I5", budget),
    ]
    amounts = [p + s for p in ("", "$", "USD ", "$ ", "USD $")
               for s in (f"{threshold:,}", str(threshold), f"{threshold:,}".replace(",", " "))]
    amounts += [f"one hundred {a}nineteen thousand five hundred {b}forty{c}one"
                for a in ("", "and ") for b in ("", "and ") for c in ("-", " ")]
    path = ctx.submission_file("partner.docx")
    try:
        doc = check_docx_work_product(
            "partner", "I5", path, min_words=120,
            required_headings=("Enforcement", "Compensation", "Recommendation"),
            required_concept_groups=(
                headline("Enforcement", amounts),
                headline("Compensation", (str(total), "one hundred three", "one hundred and three"))),
            forbidden_phrases=())
        if doc.failure_category == "corrupt_artifact":
            doc = replace(doc, got_summary="invalid partner.docx")
        checks.append(doc)
    except (ValueError, SyntaxError, OSError, TypeError, IndexError) as exc:
        checks.append(result("partner", "I5", [f"{type(exc).__name__}: {path.name}"]))
    return checks


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
