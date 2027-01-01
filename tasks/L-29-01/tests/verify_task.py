import csv
import json
import sys
from collections import defaultdict
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, normalize,
    run_harbor_verifier, work_product,
)


def check(key, clause, ok, issue):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else issue,
                       failure_category="" if ok else "value_mismatch")


def records(paths):
    cohort, refs, anchors = {}, {}, {}
    groups = {k: defaultdict(set) for k in ("mixed_lead_ids", "mixed_conversation_ids")}
    for p in paths:
        refs[p.name, "row:1"] = ("", "")
        with p.open(encoding="utf-8-sig", newline="") as f:
            for n, r in enumerate(csv.DictReader(f), 2):
                lead, conv = r["Lead.Lead_ID__c"], r["Conversation"]
                status, error = r["Delivery Status"], r["Delivery Error Message"]
                refs[p.name, f"row:{n}"] = (conv, status)
                if lead:
                    groups["mixed_lead_ids"][lead].add(status)
                if conv:
                    groups["mixed_conversation_ids"][conv].add(status)
                if r["Campaign"] == "SFID-D88A79" and "Lead-201930" <= lead <= "Lead-201959":
                    row = cohort.setdefault(lead, dict(files=set(), conversation_ids=set(),
                                                       record_count=0, delivery_pairs=set()))
                    row["files"].add(p.name)
                    row["conversation_ids"].add(conv)
                    row["record_count"] += 1
                    row["delivery_pairs"].add((status, error))
                    anchors[p.name, f"row:{n}"] = (lead, r["Campaign"], conv)
    mixed = {k: {v for v, s in g.items() if len(s) > 1} for k, g in groups.items()}
    return cohort, refs, anchors, mixed


def schedule(path, expected):
    issues, seen = [], set()
    try:
        rows = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(rows, list) or len(rows) != len(expected):
            return check("cohort", "I1", False, "wrong array type or lead count")
        for i, row in enumerate(rows):
            key = row["lead_id"]
            if key not in expected or key in seen:
                issues.append(f"entry {i+1} duplicate or unknown")
                continue
            seen.add(key)
            for col, want in expected[key].items():
                got = row[col]
                if col == "record_count":
                    ok = type(got) is int and got == want
                elif not isinstance(got, list) or len(got) != len(want):
                    ok = False
                elif col == "delivery_pairs":
                    ok = {tuple("" if p[k] is None else p[k] for k in ("status", "error"))
                          for p in got} == want
                else:
                    ok = set(got) == want
                if not ok:
                    issues.append(f"{key} {col}")
    except (ValueError, OSError, TypeError, KeyError, RecursionError) as exc:
        issues.append(f"{type(exc).__name__}: {path.name}")
    return check("cohort", "I1", not issues, ", ".join(issues))


def clean(value):
    return str(value).strip().strip("*`").strip()


def citations(ctx, data, cohort, anchors, refs):
    pins, seen, errors = [], set(), []
    for i, c in enumerate(data if isinstance(data, list) else []):
        if not isinstance(c, dict) or not all(isinstance(c.get(k), str) and c[k].strip()
                                              for k in ("claim_key", "file", "locator", "quote")):
            errors.append(f"citation {i+1} missing fields")
            continue
        key = c["claim_key"].strip()
        loc = clean(c["locator"]).lower()
        if (c["file"], loc) not in refs:
            errors.append(f"citation {i+1} unknown file or row")
            continue
        if key in seen:
            errors.append(f"citation {i+1} duplicate claim")
        seen.add(key)
        if key in cohort:
            tokens = anchors.get((c["file"], loc))
            if not tokens or tokens[0] != key or not all(t.lower() in c["quote"].lower() for t in tokens):
                errors.append(f"{key} wrong row or incomplete identifiers")
        pins.append(dict(c, locator=loc, claim_key=key))
    if not pins:
        errors.append("no citations")
    yield check("pin_links", "I2", not errors, ", ".join(errors[:6]))
    # Require every quote, including supplements. Lead keys also need all three IDs.
    result, _ = check_pinpoint_citations(
        "pinpoints", "I2", pins, ctx.docs_dir, required_claims=seen | cohort.keys(),
        opened_records=ctx.opened_records, min_grounded=max(len(pins), len(cohort)),
        enforce_claim_relevance=False)
    reasons = [x.split(":")[1] for x in result.details.get("bad_required", [])]
    yield replace(result, got_summary=result.got_summary + " " + ", ".join(reasons[:6]))


def tracker(ctx, refs, count):
    field = "mixed_conversations"
    yield check_world_state("tracker", "I2", ctx.world_state, required_tracker_fields=(field,))
    entries = ctx.world_state.get("matter_tracker")
    rec = entries.get(field) if isinstance(entries, dict) else None
    rec = rec if isinstance(rec, dict) else {}
    yield check("tracker_status", "I2", rec.get("matter_field") == field and
                rec.get("status") == str(count), "wrong field or mixed conversation count")
    pairs = []
    for item in str(rec.get("evidence_ref")).split("|"):
        name, _, loc = item.partition("#")
        pairs.append(refs.get((clean(name), clean(loc).lower())))
    ok = (len(pairs) == 2 and all(pairs) and bool(pairs[0][0]) and
          pairs[0][0] == pairs[1][0] and pairs[0][1] != pairs[1][1])
    yield check("tracker_evidence", "I2", ok, "need two rows for one conversation with different statuses")


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    v = ctx.read_submission_json()
    paths = sorted(ctx.docs_dir.glob("*.csv"))
    cohort, refs, anchors, mixed = records(paths)
    missing = {p.name for p in paths} - ctx.opened_records
    checks = [check("exports", "I1", not missing, f"unopened {sorted(missing)}"),
              check("covered_lead_count", "I1", type(v.get("covered_lead_count")) is int and
                    v["covered_lead_count"] == len(cohort), "wrong distinct lead count or type")]
    checks.append(schedule(ctx.submission_file("cohort.json"), cohort))
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    for key in gold:
        if not key.endswith("_ids"):
            continue
        clause = "I4" if key == "asset_ids" else "I2"
        ids, want = v.get(key), mixed.get(key, gold[key])
        valid = isinstance(ids, list) and all(isinstance(x, str) and x for x in ids)
        result = check_id_set_match(key, clause, ids if valid else None, want)
        if result.passed and (len(ids) != len(want) or set(ids) != set(want)):
            result = check(key, clause, False, "repeated or inexact IDs")
        checks.append(result)
    checks.extend(citations(ctx, v.get("citations"), cohort, anchors, refs))
    checks.extend(tracker(ctx, refs, len(mixed["mixed_conversation_ids"])))

    # 47 USC 227(b)(3)(B) and 735 ILCS 5/12-1001(a), PA 104-0120.
    unit, limit = 500, 5000
    demand = unit * len(cohort)
    equities = (1680, 4150)
    protected = min(limit, max(equities))
    reachable = sum(equities) - protected
    turnover = min(demand, reachable)
    amounts = dict(unit_award=unit, demand=demand, jewelry_limit=limit,
                   protected_equity=protected, reachable_equity=reachable,
                   turnover=turnover, deficiency=demand-turnover)
    for key, want in amounts.items():
        checks.append(check_decimal_close(key, "I3", v.get(key), want, abs_tol=Decimal(0)))

    path = ctx.submission_file("memo.docx")
    groups = json.loads((ctx.oracle_dir / "headlines.json").read_text())
    try:
        doc = check_docx_work_product(
            "memo", "I4", path, min_words=120, required_headings=("Judgment", "Evidence", "Turnover"),
            required_concept_groups=tuple(groups.values()), forbidden_phrases=())
        if doc.passed:
            sections = {}
            heading = None
            for p in work_product(path.read_bytes())[0]:
                title = normalize(p).strip(" #.*_`:")
                if title in ("judgment", "evidence", "turnover"):
                    heading = title
                    sections.setdefault(title, "")
                elif heading:
                    sections[heading] += " " + normalize(p)
            absent = [h for h, terms in groups.items() if not any(t in sections.get(h, "") for t in terms)]
            if "evidence" not in sections:
                doc = check("memo", "I4", False, "missing Evidence heading")
            elif absent:
                doc = check("memo", "I4", False, "missing headline under " + ", ".join(absent))
        elif doc.failure_category == "corrupt_artifact":
            doc = replace(doc, got_summary="invalid memo.docx")
    except Exception as exc:
        doc = check("memo", "I4", False, f"{type(exc).__name__}: {path.name}")
    return checks + [doc]


if __name__ == "__main__":
    # Use sidecars only for bundled examples without Harbor state.
    if "--world-state" not in sys.argv and "--submission-dir" in sys.argv:
        sub = Path(sys.argv[sys.argv.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            sys.argv.extend(["--world-state", str(sub / "world_state.json")])
    run_harbor_verifier(grade_task)
