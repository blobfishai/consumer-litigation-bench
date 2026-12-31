#!/usr/bin/env python3
"""L-07-01."""
import json
import re

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, parse_decimal, parse_iso_date,
    run_harbor_verifier,
)

RECORD = "EX_01_record.pdf"
TRACK = "ownership_filing_deadline"
TOTALS = ("50", "50.00", "fifty", "$50", "$50.00", "$ 50", "$ 50.00")
NUMBERS = {
    "C1_total": "ownership_filing_total_usd", "C1_employees": "employee_threshold",
    "C1_receipts": "receipts_threshold_usd", "C2_invoice": "invoice_usd",
    "C2_card_fee": "personal_card_fee_usd", "C2_refund": "refund_usd", "C2_loss": "net_loss_usd",
    "C3_personal_card_max": "personal_card_estimate_max_usd", "C3_aggregate_max": "aggregate_card_estimate_max_usd",
}


def clean(v):
    return " ".join(v.casefold().split()) if isinstance(v, str) else ""


def rows(v):
    return [r if isinstance(r, dict) else {} for r in v] if isinstance(v, list) else []


def single_date(v):
    s = str(v).strip()
    return None if len(s) > 10 and re.match(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s) else parse_iso_date(s)


def match(cid, got, expected):
    return check_id_set_match(cid, "I" + cid[1], got, expected)


def exact(cid, ok, issue):
    return CheckResult(cid, "I" + cid[1], ok, got_summary="ok" if ok else issue,
                       failure_category="" if ok else "value_mismatch")


def filing(v):
    name = clean(v).replace("_", " ").replace("-", " ").removeprefix("initial ")
    name = re.sub(r" ?[(](boir?|bod|aoe)[)]", "", name)
    name = name.removesuffix(" from beneficial ownership disclosure").removeprefix("beneficial ownership disclosure: ")
    if re.fullmatch(r"(attestation of exempt(ion| status)|exempt(ion| company) attestation)( filing)?", name):
        return "attestation"
    if name in ("disclosure of beneficial ownership", "boir", "boi", "bod") or re.fullmatch(
        r"(beneficial owner(ship)?( information)?|boi) (disclosure( statement| report)?|report|statement|filing)", name
    ):
        return "disclosure"
    return "unknown"


def credit(r):
    name = clean(r.get("instrument")).replace("credit cards", "credit card").replace("bank lines", "bank line")
    name = name.removesuffix("s").replace("bank line of credit", "bank line")
    if name in ("business card", "personal card"):
        name = name.replace(" card", " credit card")
    result = [name]
    for key in ("questionnaire_category", "estimate_category"):
        v = r.get(key, False)
        label = clean(v).rstrip(":").removesuffix(" funding estimate").removesuffix(" with line of credit capability")
        hit = re.fullmatch(r"(unsecured )?(business|standard)( credit)?( cards?)?", label.replace("card s", "cards"))
        result.append(None if v is None else hit[2] if hit else "?")
    for key in ("low_usd", "high_usd"):
        v = r.get(key, False)
        result.append(None if v is None else parse_decimal(v) or "?")
    return tuple(result)


def client(r):
    state = clean(r.get("caption_state"))
    state = {"ca": "california", "de": "delaware"}.get(state, state)
    return str(r.get("listing")), state, str(r.get("file"))


def citations_for(ctx, raw, oracle, ws, opened):
    anchors = json.loads((ctx.oracle_dir / "anchors.json").read_text())
    sources = {r["claim_key"]: r["file"] for r in oracle["citations"]}
    cites, keys, issues = [], set(), []
    for r in rows(raw):
        c = {k: r[k].strip() if isinstance(r.get(k), str) else "" for k in ("claim_key", "file", "locator", "quote")}
        k = c["claim_key"] = clean(c["claim_key"])
        loc = c["locator"] = c["locator"].strip(" *`_").lower()
        if not k or k in keys:
            issues.append("missing or duplicate claim key")
        keys.add(k)
        if not re.fullmatch(r"(page|paragraph):[1-9][0-9]*|table:[1-9][0-9]*:row:[1-9][0-9]*", loc):
            issues.append(f"{k} locator")
        q = clean(c["quote"])
        if len(q.split()) < 5:
            issues.append(f"{k} short quote")
        if k in sources and (sources[k] != c["file"] or not any(all(t in q for t in g) for g in anchors[k])):
            issues.append(f"{k} source or passage")
        cites.append(c)
    grounded, _ = check_pinpoint_citations(
        "C5_citations", "I5", cites, ctx.docs_dir, required_claims=keys.union(sources),
        opened_records=opened, enforce_claim_relevance=False, min_grounded=len(sources),
    )
    issues.extend(sorted(sources.keys() - keys))
    checks = [grounded, exact("C5_citation_support", not issues, ", ".join(issues[:10]))]
    checks.append(check_world_state("C1_tracker", "I1", ws, required_tracker_fields=[TRACK]))
    tracker = ws.get("matter_tracker")
    entry = tracker.get(TRACK) if isinstance(tracker, dict) else None
    entry = entry if isinstance(entry, dict) else {}
    refs = [c["file"] + "@" + c["locator"] for c in cites if c["claim_key"] == "corporate_roster"]
    ref = str(entry.get("evidence_ref", "")).replace("*", "").replace("`", "").strip()
    due = min(r["due_date"] for r in oracle["ownership_filings"])
    errors = [k for k, x in (("matter_field", TRACK), ("status", due)) if entry.get(k) != x]
    if ref not in refs or ref.split("@")[0] != sources["corporate_roster"]:
        errors.append("evidence_ref")
    checks.append(exact("C1_calendar", not errors, "incorrect " + ", ".join(errors)))
    return checks


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    oracle = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    v = ctx.read_submission_json("verdict.json")
    d = ctx.read_submission_json("discovery.json")
    ws = ctx.world_state or ctx.read_submission_json("world_state.json")
    opened = ctx.opened_records if ctx.world_state else frozenset(map(str, ws.get("opened_records") or []))
    known = opened & {p.name for p in ctx.docs_dir.iterdir()}
    clients = rows(v.get("ownership_filings"))
    expected = oracle["ownership_filings"]
    by_id = {k: r for r in clients if (k := client(r))[2] in known}
    ids = list(by_id) if len(clients) == len(expected) else []
    results = [match("C1_filings", ids, map(client, expected))]
    for item in expected:
        i = item["listing"]
        r = by_id.get(client(item), {})
        results.extend([
            match(f"C1_kind_{i}", [filing(r.get("filing"))], [filing(item["filing"])]),
            check_decimal_close(f"C1_fee_{i}", "I1", r.get("fee_usd"), item["fee_usd"], abs_tol=0),
            check_date_equiv(f"C1_due_{i}", "I1", single_date(r.get("due_date")), item["due_date"]),
        ])
    account = v if RECORD in known else {}
    for cid, key in NUMBERS.items():
        source = account if cid.startswith("C2") else v
        results.append(check_decimal_close(cid, "I" + cid[1], source.get(key), oracle[key], abs_tol=0))
    plan = json.loads((ctx.oracle_dir / "discovery.json").read_text())
    cross = [credit(r) for r in rows(d.get("instrument_crosswalk"))]
    target = [credit(r) for r in plan["instrument_crosswalk"]]
    inquiries = rows(d.get("inquiries"))
    topics = {clean(r.get("topic")): r for r in inquiries}
    service = {r["topic"]: r["first_service_date"] for r in plan["inquiries"]}
    last = "deception_grounds_last_service_date"
    texts = set()
    for topic, date in service.items():
        r = topics.get(topic, {})
        raw = r.get("first_service_date", False)
        valid = raw is None if date is None else single_date(raw) == date
        results.append(exact("C4_" + topic, valid, "incorrect or missing first_service_date"))
        text, files = clean(r.get("text")), r.get("source_files")
        usable = len(text) >= 40 and text not in texts and isinstance(files, list) and RECORD in files
        usable = usable and all(isinstance(f, str) and f in known for f in files)
        results.append(exact("C4_draft_" + topic, usable, "short or repeated draft or wrong source"))
        texts.add(text)
    return results + [
        check_date_equiv("C2_inquiry_date", "I2", single_date(account.get("founder_inquiry_date")), "2021-02-02"),
        match("C2_inquiry_product", [clean(account.get("founder_inquiry_product")).removeprefix("a ")], ["business loan"]),
        exact("C2_disclosure_files", account.get("founder_disclosure_files") == [RECORD], "disclosure attribution"),
        exact("C2_personal_notice", account.get("personal_card_notice_files") == [], "personal notice attribution"),
        exact("C3_crosswalk", len(cross) == len(target) and set(cross) == set(target),
              f"missing or incorrect: {[r[0] for r in target if r not in cross]}"),
        match("C4_service_dates", list(topics) if len(inquiries) == len(service) else [], service),
        check_date_equiv("C4_last_service_date", "I4", single_date(v.get(last)), oracle[last]),
        *citations_for(ctx, v.get("citations"), oracle, ws, opened),
        check_docx_work_product(
            "C5_memo", "I5", ctx.submission_file("partner.docx"), min_words=120,
            required_headings=("Filing Budget", "Impeachment Assessment", "Discovery Plan"),
            required_concept_groups=(
                tuple(f"Filing Budget ({m}{a}{n}{b}{m})" for m in ("", "*", "**", "`") for n in TOTALS
                      for a, b in (("", ""), ("USD ", ""), ("US", ""), ("", " USD"), ("", " dollars"),
                                   ("", " US dollars"), ("", " U.S. dollars"))),
                ("1106", "1107", "1108", "transparency act", "llcta", "article 11", "llc law", "limited liability company law"),
                ("33.3", "thirty-three point three", "thirty three point three"),
                ("ex_01_record", "ex 01 record", "ex-01-record", "attachment b", "att. b", "att b", "exhibit b"),
            ), forbidden_phrases=(),
        ),
    ]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
