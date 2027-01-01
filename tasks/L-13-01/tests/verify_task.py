"""Funding fee class certification."""
import csv
import json
from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_pinpoint_citations,
    run_harbor_verifier,
)

AGREEMENT = "TRN_03_agreement_2023_06_19.pdf"
BATCHES = {"L-13-02", "L-13-03", "L-13-04"}
AS_OF = date(2026, 2, 20)
# Cal. Rules of Court, rule 3.764(c)(1), effective January 1, 2026.
LEADS = {"notice_days": 34, "opposition_days": 20, "reply_days": 11}


def audit_rows(ctx):
    index = json.loads((ctx.tests_dir / "documents_sha256.json").read_text())
    names = {digest: name for name, digest in index.items()}
    rows = {}
    for source, digest in ctx.spec_contract["source_artifact_hashes"].items():
        if source.split("/")[0] not in BATCHES:
            continue
        name = names[digest]
        text = (ctx.docs_dir / name).read_text(encoding="utf-8")
        fields = dict(s.split(": ", 1) for s in text.splitlines() if ": " in s)
        stamp = text.split("Recorded Timestamp Metadata: ")[1].split()[0]
        rows[name] = dict(sha256_prefix=fields["SHA-256 Prefix"],
                          seconds=fields["Duration Seconds"],
                          timestamp_embedded=str(stamp != "not-embedded").lower())
    return rows


def number(v, key, clause, expected):
    value = v.get(key)
    if type(value) not in (int, float):
        return CheckResult(key, clause, False, expected_summary=str(expected),
                           got_summary="missing or nonnumeric JSON value", failure_category="type")
    return check_decimal_close(key, clause, value, expected, abs_tol=Decimal(0))


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=" | ".join(errors[:10]) or "ok",
                       failure_category="mismatch" if errors else "")


def calendar_checks(v, block):
    first = AS_OF + timedelta(days=LEADS["notice_days"])
    day = date(2026, 3, 2)
    mondays = (day + timedelta(weeks=i) for i in range(9))
    hearing = next(d for d in mondays if d >= first and
                   block <= (10800 if (d.day - 1) // 7 in (1, 3) else 7200))
    # All three dates are open court days.
    periods = {"hearing": 0, "moving_due": LEADS["notice_days"],
               "opposition_due": LEADS["opposition_days"], "reply_due": LEADS["reply_days"]}
    for key, lead in periods.items():
        target = (hearing - timedelta(days=lead)).isoformat()
        raw = str(v.get(key, "")).strip()
        check = check_date_equiv(key, "I4", raw, target)
        if not raw or (check.passed and raw != target):
            check = replace(check, passed=False, got_summary="require YYYY-MM-DD", failure_category="date_format")
        yield check
    parts = [number(v, key, "I4", days) for key, days in LEADS.items()]
    issues = [f"{c.check_id}: {c.got_summary}, expected {c.expected_summary}" for c in parts if not c.passed]
    yield replace(result("reservation", "I4", issues), details={c.check_id: c.to_dict() for c in parts})


def schedule(path, rows):
    errors = []
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            data = [[c.strip() for c in r] for r in csv.reader(stream, strict=True) if any(c.strip() for c in r)]
        if not data or sorted(data[0]) != ["doc_id", "seconds", "sha256_prefix", "timestamp_embedded"]:
            errors.append("missing or incorrect playback.csv header")
        elif any(len(r) != 4 for r in data[1:]):
            errors.append("wrong playback.csv row width")
        else:
            i, j = data[0].index("doc_id"), data[0].index("sha256_prefix")
            got = [(r[i], r[j].lower()) for r in data[1:]]
            want = [(k, v["sha256_prefix"]) for k, v in rows.items()]
            if sorted(got) != sorted(want):
                errors.append(f"rows={len(got)}, check duplicates, extras or mismatches: {sorted(set(want)-set(got))}")
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{type(exc).__name__}: {path.name}")
    yield result("playback", "I2", errors)
    for name, row in rows.items():
        check = check_csv_rows(f"recording_{name}", "I2", path, "doc_id", {name: row},
                               numeric_columns=("seconds",), abs_tol=Decimal(0))
        if check.failure_category == "corrupt_artifact":
            check = result(check.check_id, "I2", ["invalid playback.csv"])
        if issues := check.details.get("mismatches"):
            check = replace(check, got_summary=str(issues))
        yield check


def evidence(ctx, supplied, rows, gold):
    required = {
        "class_band": (AGREEMENT, (f"{gold['class_max_usd']:,}", "below", f"{gold['class_pct']}%")),
        "next_band": (AGREEMENT, (f"{gold['next_min_usd']:,}", "more", f"{gold['next_pct']}%")),
        **{name: (name, ("duration seconds", row["seconds"], "not-embedded")) for name, row in rows.items()},
    }
    citations, seen, errors = [], set(), []
    for i, item in enumerate(supplied if isinstance(supplied, list) else []):
        fields = ("claim_key", "file", "locator", "quote")
        if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip() for k in fields):
            errors.append(f"citation {i + 1}: missing fields")
            continue
        key, name, loc, quote = (item[k].strip() for k in fields)
        if "/" in name or "\\" in name:
            errors.append(f"citation {i + 1}: use the exact filename")
            continue
        if key in seen:
            errors.append(f"repeated claim: {key}")
        seen.add(key)
        kind, _, pos = loc.lower().partition(":")
        kind, pos = kind.strip("`* "), pos.strip("`* ").lstrip("0")
        if kind != ("page" if name == AGREEMENT else "line") or not pos.isascii() or not pos.isdecimal():
            errors.append(f"{key}: invalid locator")
            continue
        citations.append(dict(claim_key=key, file=name, locator=f"{kind}:{pos}", quote=quote))
        if key in required:
            expected, tokens = required[key]
            if name != expected:
                errors.append(f"{key}: wrong source")
            span = " ".join(quote.casefold().split())
            missing = [t for t in tokens if t not in span]
            if missing:
                errors.append(f"{key}: quote lacks {missing}")
    if required.keys() - seen:
        errors.append(f"missing support: {sorted(required.keys() - seen)}")
    # Ground supplemental citations too.
    check, _ = check_pinpoint_citations(
        "pinpoints", "I5", citations, ctx.docs_dir, required_claims=seen | required.keys(),
        opened_records=ctx.opened_records if ctx.world_state or ctx.opened_records else None,
        min_grounded=len(required), enforce_claim_relevance=False,
    )
    if not check.passed:
        check = replace(check, got_summary=f"{check.got_summary} {check.details['bad_required'][:6]}")
    return [check, result("source_support", "I5", errors)]


def band_pair(amount, rate, amounts, rates):
    numbers = [str(amount), f"{amount:,}"]
    bounds = [n + s for n in numbers for s in ("", ".0", ".00", ".000", ".0000", " USD")]
    bounds.extend(n + s for n in amounts for s in ("", " dollars"))
    rates += tuple(r.replace("-", " ") for r in rates if "-" in r)
    separators = (" | ", "|", " |", "| ", "** | **", "** | ", " | **", "* | *", "` | `")
    return tuple(b + sep + r for b in bounds for r in (str(rate), *rates) for sep in separators)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    rows = audit_rows(ctx)
    block = sum(Decimal(r["seconds"]) for r in rows.values()) + 30 * 60
    fees = ("class_max_usd", "class_pct", "next_min_usd", "next_pct")
    checks = [number(v, k, "I1", gold[k]) for k in fees]
    checks.append(number(v, "block_seconds", "I2", block))
    key = "uniform_pitch_proven"
    answer = v.get(key)
    got = str(answer) if type(answer) is bool else "missing or nonboolean"
    checks.append(result(key, "I3", [] if answer is gold[key] else [f"{got}, expected {gold[key]}"]))
    checks.extend(calendar_checks(v, block))
    checks.extend(schedule(ctx.submission_file("playback.csv"), rows))
    checks.extend(evidence(ctx, v.get("citations"), rows, gold))
    groups = (
        band_pair(gold["class_max_usd"], gold["class_pct"], ("seventy thousand",),
                  ("eleven point nine nine", "eleven point ninety-nine", "eleven and ninety-nine hundredths")),
        band_pair(gold["next_min_usd"], gold["next_pct"], ("seventy thousand one", "seventy thousand and one"),
                  ("nine point nine nine", "nine point ninety-nine", "nine and ninety-nine hundredths")),
    )
    path = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product("partner", "I5", path, min_words=120,
            required_headings=("Class Scope", "Proof", "Calendar"),
            required_concept_groups=groups, forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("partner", "I5", ["invalid partner.docx"])
    except Exception as exc:
        memo = result("partner", "I5", [f"{type(exc).__name__}: {path.name}"])
    return [*checks, memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
