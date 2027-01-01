import json
import re
import sys
from decimal import Decimal, DecimalException, ROUND_HALF_UP

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, run_harbor_verifier,
)

LOCATORS = {".pdf": "page:[1-9][0-9]*", ".docx": "paragraph:[1-9][0-9]*",
            ".xlsx": "sheet:[^!]+![A-Za-z]{1,3}[1-9][0-9]{0,6}"}


def result(name, clause, issues):
    return CheckResult(name, clause, not issues, score=float(not issues),
                       got_summary=", ".join(issues[:10]) or "matched",
                       failure_category="mismatch" if issues else "")


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def read(path):
    return json.loads(path.read_text("utf-8-sig"), parse_float=Decimal,
                      parse_constant=int, object_pairs_hook=unique)


def citations(ctx, rows, gold, opened):
    anchors = read(ctx.oracle_dir / "anchors.json")
    files = {r["claim_key"]: r["file"] for r in gold}
    known = {p.name: p.suffix for p in ctx.docs_dir.iterdir() if p.is_file()}
    fields = ("claim_key", "file", "locator", "quote")
    seen, clean, errors = set(), [], []
    for i, r in enumerate(rows if isinstance(rows, list) else []):
        if not isinstance(r, dict) or not all(isinstance(r.get(k), str) and r[k].strip() for k in fields):
            errors.append(f"{i} incomplete citation")
            continue
        key = r["claim_key"].strip().casefold()
        if key in seen:
            errors.append(f"{i} duplicate claim")
        seen.add(key)
        file = r["file"]
        loc = re.sub("[*`]", "", r["locator"]).strip().strip("_").strip()
        if known.get(file) not in LOCATORS or file != files.get(key, file):
            errors.append(f"{i} wrong file")
            continue
        if len(loc) > 64 or not re.fullmatch(LOCATORS[known[file]], loc):
            errors.append(f"{i} locator type")
            continue
        q = " ".join(r["quote"].casefold().split())
        if len(q.split()) < 5 or any(t not in q for t in anchors.get(key, ())):
            errors.append(f"{key} short or unrelated quote")
        clean.append(dict(r, claim_key=key, locator=loc))
    errors.extend("missing " + k for k in sorted(anchors.keys() - seen))
    grounded, _ = check_pinpoint_citations(
        "pinpoints", "I1", clean, ctx.docs_dir, required_claims=seen | set(anchors),
        opened_records=opened, enforce_claim_relevance=False, min_grounded=len(anchors))
    errors.extend(":".join(s.split(":")[:2]) for s in grounded.details.get("bad_required", ()))
    return [result("claim_support", "I1", errors), grounded]


def index(rows, keys, errors):
    out = {}
    if not isinstance(rows, list) or len(rows) > 80:
        errors.append("missing or oversized array")
        return out
    for i, r in enumerate(rows):
        if not isinstance(r, dict) or any(type(r.get(k)) is not (str if k == "file" else int) for k in keys):
            errors.append(f"bad key at index {i}")
            continue
        key = tuple(r[k] for k in keys)
        if key in out:
            errors.append(f"duplicate key at index {i}")
        out[key] = r
    return out


def schedule(rows, expected, keys, name, clause):
    errors, groups = [], {}
    got = index(rows, keys, errors)
    for ref in expected:
        key = tuple(ref[k] for k in keys)
        issues = groups.setdefault(key[0], [])
        tag = "/".join(map(str, key))
        row = got.pop(key, None)
        if row is None:
            issues.append(tag + " missing")
            continue
        for k, val in ref.items():
            n = row.get(k)
            if k == "recipients":
                files = index(n, ("file",), issues)
                for export in val:
                    file = export["file"]
                    count = files.pop((file,), {}).get("count")
                    if type(count) is not int or count != export["count"]:
                        issues.append(f"{tag} {file} count")
                if files:
                    issues.append("unexpected export")
            elif type(n) not in ((int, Decimal) if k.endswith("_usd") else (int,)) or n != val:
                issues.append(f"{tag} {k} expected {val}")
    if got:
        errors.append(f"{len(got)} unexpected rows")
    if errors:
        yield result(name + "_keys", clause, errors)
    for group, issues in groups.items():
        yield result(f"{name}_{group}", clause, issues)


def token(value):
    return re.sub(r"[ ._-]", "", str(value).strip().casefold())


def match(k, n, target, clause, aliases):
    if k in aliases:
        return isinstance(n, str) and token(n) in {token(x) for x in (target, *aliases[k])}
    if k == "deposit_section":
        return isinstance(n, str) and n.strip().removeprefix("§").strip() == target
    if isinstance(target, list):
        if not isinstance(n, list) or len(n) != len(target):
            return False
        if k == "capacities":
            n = [{"individual": "individually", "asanofficer": "officer",
                  "corporateofficer": "officer", "llcofficer": "officer"}.get(token(x), x) for x in n]
        return check_id_set_match(k, clause, n, target).passed
    if k.endswith("_usd") and target is not None:
        return type(n) in (int, Decimal) and check_decimal_close(
            k, clause, n, target, abs_tol=Decimal(0)).passed
    return type(n) is type(target) and n == target


def grade_task(ctx: VerifierContext):
    gold = read(ctx.oracle_dir / "verdict.json")
    expected = read(ctx.oracle_dir / "review.json")
    checks, data = [], []
    for name, clause in (("verdict.json", "I1"), ("review.json", "I2")):
        try:
            obj = read(ctx.submission_file(name))
            if not isinstance(obj, dict):
                raise ValueError
        except (OSError, ValueError, DecimalException, RecursionError) as exc:
            checks.append(result(name, clause, [f"{type(exc).__name__}: {name}"]))
            obj = {}
        data.append(obj)
    v, review = data
    aliases = read(ctx.oracle_dir / "aliases.json")
    exhibits = {p.name for p in ctx.docs_dir.iterdir() if p.suffix in LOCATORS}
    opened = exhibits.intersection(ctx.opened_records)
    # Harbor passes --world-state. Only a standalone offline check can use source coverage.
    offline = (__name__ == "__main__" and "--submission-dir" in sys.argv and
               not ctx.world_state and not any(a.startswith("--world-state") for a in sys.argv))
    if offline:
        def rows(obj, key):
            seq = obj.get(key)
            return [r for r in seq if isinstance(r, dict)] if isinstance(seq, list) else []
        refs = rows(v, "citations") + [r for y in rows(review, "annual") for r in rows(y, "recipients")]
        opened = exhibits & ({str(r.get("file")) for r in refs} | {str(v.get("income_file"))})
    checks.append(check_id_set_match("offline_sources" if offline else "records_reviewed", "I1", opened, exhibits))
    for name, clause, keys in (
        ("posture", "I1", "forum plaintiff llc_states capacities"),
        ("sales", "I1", "pitch_matches_policy script_standard_usd script_offer_usd policy_application_usd"),
        ("admissibility", "I2", "burden_holder proof_standard"),
        ("population", "I2", "recipient_entries paid_clients reliable_application"),
        ("deposit", "I3", "income_file deposit_section auto_exempt_usd prior_auto_exempt_usd actual_balance_usd"),
        ("two_banks", "I3", "allocation_applicant checking_levy_usd savings_levy_usd"),
        ("agreement_proxies", "I4", "agreement_proxies"),
        ("base_max_reachable_usd", "I4", "base_max_reachable_usd"),
        ("settlement", "I5", "cash_offer_usd prior_post_debit_spread_usd post_debit_spread_usd"),
    ):
        errors = [f"missing {k}" if k not in v else f"wrong {k}" for k in keys.split()
                  if k not in v or not match(k, v[k], gold[k], clause, aliases)]
        checks.append(result(name, clause, errors))
    checks.extend(citations(ctx, v.get("citations"), gold["citations"], opened))
    for row in expected["collection"]:
        cash = (Decimal(max(row["net_usd"], 0)) / 12).quantize(Decimal(".01"), ROUND_HALF_UP)
        protected = min(cash, gold["auto_exempt_usd"])
        row.update(balance_usd=cash, protected_usd=protected, reachable_usd=cash - protected,
                   after_debit_reachable_usd=max(0, cash - protected - 700))
    for name, clause, keys in (("annual", "I2", ("year",)), ("collection", "I3", ("block", "year"))):
        checks.extend(schedule(review.get(name), expected[name], keys, name, clause))

    headings = ("Expert Evidence", "Collection Exposure")
    words = ("two hundred forty-four", "two hundred and forty-four")
    # The SDK matches substrings. A bare 244 would also match the dollar limit.
    prefixes = [c + " " for c in "abcdefghijklmnopqrstuvwxyz0123456789:.,!?-)=|>/+#*_`'"]
    counts = tuple(c + str(gold["agreement_proxies"]) for c in prefixes + list("(*_`[=:-'")) + words
    limit = gold["auto_exempt_usd"]
    limits = (f"{limit:,}", str(limit), "twenty-two hundred forty-four") + tuple(
        p + w for p in ("two thousand ", "two thousand, ", "two thousand and ") for w in words)
    groups = [g + tuple(t.replace("-", " ") for t in g if t.startswith("two")) for g in (counts, limits)]
    advice = check_docx_work_product(
        "advice", "I4", ctx.submission_file("memo.docx"), min_words=120,
        required_headings=headings, required_concept_groups=groups, forbidden_phrases=())
    if advice.failure_category == "corrupt_artifact":
        advice = result("advice", "I4", ["invalid DOCX: memo.docx"])
    return checks + [advice]


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
