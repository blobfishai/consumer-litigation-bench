import csv
import json
from dataclasses import replace
from datetime import datetime
from zoneinfo import ZoneInfo

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv,
    check_decimal_close, check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    run_harbor_verifier,
)

MASTER = "ESI_01_dialer_2019_07.csv"
CRM = "ESI_02_crm_tz_enrichment.csv"
EXTRACTS = (
    "EX_01_structured.csv", "c6f45e9d_EX_01_structured.csv", "d5eb3421_EX_01_structured.csv",
    "dfc0c7c0_EX_01_structured.csv", "f39f6fa0_EX_01_structured.csv",
)
ROLES = {"sample", "master", "crm"}


def decision(name, clause, *checks):
    errors = [f"{c.check_id}={c.got_summary}" for c in checks if not c.passed]
    return CheckResult(name, clause, not errors, got_summary=", ".join(errors) or "matched")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.reader(f)


def records(path, header=False):
    for i, r in enumerate(read_csv(path), 1):
        if header or i > 1:
            yield f"row:{i}", tuple(r)


def reconcile(docs, cutoff):
    master = {r[:3]: (loc, r[15]) for loc, r in records(docs / MASTER) if r[2] == "OB_Manual"}
    zones = {}
    for loc, (cid, _, zone) in records(docs / CRM):
        if zone:
            zones.setdefault(cid, {})[zone] = loc
    rows, pins, early, talk = {}, {}, {}, {}
    reviewed, no_master, no_zone = set(), set(), set()
    for name in EXTRACTS:
        july = [(loc, r) for loc, r in records(docs / name) if r[1].startswith("2019-07-")]
        if not july:
            continue
        sample = {r[0]: (loc, r[:3]) for loc, r in july if r[2] == "OB_Manual"}
        reviewed.update(sample)
        matched = before = other = 0
        for cid, (loc, fields) in sample.items():
            if fields not in master:
                no_master.add(cid)
                continue
            mloc, duration = master[fields]
            matched += 1
            if len(zones.get(cid, ())) != 1:
                no_zone.add(cid)
                continue
            zone, cloc = next(iter(zones[cid].items()))
            switch = datetime.fromisoformat(fields[1]).replace(tzinfo=ZoneInfo("America/New_York"))
            local = switch.astimezone(ZoneInfo(zone))
            if local.strftime("%H:%M") >= cutoff:
                other += 1
                continue
            early[cid] = local.strftime("%Y-%m-%d %H:%M:%S")
            h, m, s = map(int, duration.split(":"))
            talk[cid] = 3600*h + 60*m + s
            before += 1
            pins[name, loc] = ("sample", fields)
            pins[MASTER, mloc] = ("master", fields)
            pins[CRM, cloc] = ("crm", [cid, zone])
        rows[name] = dict(sampled=len(sample), master_matched=matched, early=before,
                          other=other, unresolved=len(sample) - before - other)
    return rows, early, no_master, no_zone, pins, sum(talk.values()), len(reviewed)


def evidence(ctx, citations, pins):
    opened = ctx.opened_records or (frozenset() if ctx.world_state else None)
    errors, seen, ids, unread = [], set(), set(), set()
    fields = "claim_key", "file", "locator", "quote"
    for i, raw in enumerate(citations if type(citations) is list else ()):
        if type(raw) is not dict or any(type(raw.get(k)) is not str for k in fields):
            errors.append(f"{i}:citation fields")
            continue
        cit = {k: raw[k].strip() for k in fields}
        key, name, loc, quote = cit.values()
        cit["locator"] = loc = loc.replace("*", "").replace("`", "").strip("_ ")
        while len(quote) > 1 and quote[0] == quote[-1] and quote[0] in "`*_":
            quote = quote[1:-1].strip()
        cit["quote"] = quote
        if not key or key in seen:
            errors.append(f"{i}:blank/duplicate key")
            continue
        seen.add(key)
        if loc[:4] != "row:" or not loc[4:].isdecimal():
            errors.append(f"{i}:expected row:N")
            continue
        result, missing = check_pinpoint_citations(
            "pin", "D", [cit], ctx.docs_dir, required_claims=[key], opened_records=opened,
            min_grounded=1, enforce_claim_relevance=False)
        unread.update(missing)
        bad = result.details["bad_required"]
        # Short CRM and duration quotes must span whole cells.
        if bad == [f"[0]{key}:uninformative_quote:{quote!r}"] and not missing:
            row = next(r for at, r in records(ctx.docs_dir / name, True) if at == loc)
            if f" | {quote} | ".casefold() not in " | ".join(("", *row, "")).casefold():
                errors.append(f"{i}:incomplete cell")
        elif not result.passed:
            errors.append(f"{i}:" + (bad[0].split(":")[1] if bad else "unread"))
        if key in ROLES:
            role, tokens = pins.get((name, loc), (None, ()))
            if key != role or not all(t.casefold() in quote.casefold() for t in tokens):
                errors.append(f"{key}:wrong row or excerpt")
            else:
                ids.add(tokens[0])
    errors.extend(f"missing {k}" for k in sorted(ROLES - seen))
    if len(ids) != 1:
        errors.append("no shared early ID")
    return CheckResult("citations", "D", not errors, got_summary=str(errors[:8]),
                       details={"unread_cited_files": sorted(unread)})


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_bytes())
    v = ctx.read_submission_json("verdict.json")
    rows, early, missing, unzoned, pins, talk, total = reconcile(ctx.docs_dir, gold["earliest_permitted_local"])

    def field(key, clause, want=None):
        got = v.get(key, "missing")
        if type(got) is str:
            got = got.strip()
            if key == "first_early_local":
                got = got.replace("T", " ")
            elif key == "filing_party":
                got = got.casefold().removeprefix("the ")
        want = gold[key] if want is None else want
        return CheckResult(key, clause, type(got) is type(want) and got == want,
                           got_summary=repr(got)[:80])

    def id_set(key, clause, ids):
        got = v.get(key)
        if type(got) is not list or len(got) != len(ids) or any(type(x) is not str for x in got):
            return CheckResult(key, clause, False, got_summary="ID count/type")
        return check_id_set_match(key, clause, got, ids)

    def award(key, rate):
        n = v.get(key)
        return check_decimal_close(key, "C", n if type(n) in (int, float) else None, len(early)*rate, abs_tol=0)

    due = str(v.get("filing_due", "")).strip()
    out = [
        decision("filing", "A", field("filing_party", "A"), field("creditor_schedule_days", "A"),
                 check_date_equiv("filing_due", "A", due if len(due) == 10 else None, gold["filing_due"])),
        decision("timing", "B", field("earliest_permitted_local", "B"),
                 field("distinct_early_calls", "B", len(early)),
                 field("first_early_local", "B", min(early.values()))),
        id_set("missing_master_ids", "B", missing),
        id_set("missing_zone_ids", "B", unzoned),
        decision("reserve", "C", id_set("reserve_call_ids", "C", early),
                 award("ordinary_max_usd", 500), award("enhanced_max_usd", 1500)),
        decision("individual_recovery", "C", *(field(k, "C") for k in
                 ("minimum_calls", "window_months", "individual_claims_proven", "supported_claim_usd"))),
        decision("consumer_listing_required", "C", field("reviewed_call_count", "C", total),
                 field("consumer_listing_required", "C")),
        evidence(ctx, v.get("citations"), pins),
    ]
    path = ctx.submission_file("review.csv")
    try:
        result = check_csv_rows("review", "B", path, "doc_id", rows, abs_tol=0)
        if result.passed:
            head, *data = read_csv(path)
            col = list(map(str.strip, head)).index("doc_id")
            names = sorted(r[col].strip() for r in data if any(map(str.strip, r)))
            if names != sorted(rows) or len(head) != 6:
                result = CheckResult("review", "B", False, got_summary="extra rows/columns")
        elif result.failure_category == "corrupt_artifact":
            raise ValueError
        elif result.details.get("mismatches"):
            result = replace(result, got_summary=str(result.details["mismatches"][:4]))
    except Exception as exc:
        result = CheckResult("review", "B", False, got_summary=f"{type(exc).__name__}: {path.name}")
    out.append(result)

    amounts = (("Ordinary", ("500", "five hundred")),
               ("Enhanced", ("1,500", "1500", "fifteen hundred", "one thousand five hundred",
                             "one thousand and five hundred")))
    marks = ("", "*", "**", "`", "_", "__")
    groups = [tuple(f"{label}{end} | {start}{unit}{n}" for n in options
                    for end in marks for start in marks
                    for unit in ("", "$", "$ ", "USD ", "USD $", "US$", "US $", "USD $ "))
              for label, options in amounts]
    times = tuple(f"{talk}{s}" for s in (" s", "s", "-s", "‑s", "*", "_", "`", ".", ")", ",", " |"))
    groups += [tuple(early), times + (f":{talk}", "twenty-seven", "twenty seven", "twenty‑seven")]
    path = ctx.submission_file("memo.docx")
    try:
        result = check_docx_work_product(
            "advice", "E", path, min_words=120, required_headings=("Filing", "Consumer Claims"),
            required_concept_groups=groups, forbidden_phrases=(), require_table=True)
        if result.failure_category == "corrupt_artifact":
            raise ValueError
    except Exception as exc:
        result = CheckResult("advice", "E", False, got_summary=f"{type(exc).__name__}: {path.name}")
    return out + [result, field("early_talk_seconds", "E", talk)]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
