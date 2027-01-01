import csv
import json
import sys
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, run_harbor_verifier,
)

REC, CA, DC, MEMO, STATE = "IC-01", "IC-02", "IC-03", "IC-04", "IC-05"


def res(name, clause, errs, weight=1):
    return CheckResult(name, clause, not errs, weight=weight, got_summary=", ".join(errs) or "ok",
                       failure_category="mismatch" if errs else "")


def as_dict(val):
    return val if isinstance(val, dict) else {}


def same(key, got, target, clause):
    if key == "dc_delivery_by":
        return isinstance(got, str) and check_date_equiv(key, clause, got, target).passed
    if isinstance(target, list):
        return (type(got) is list and len(got) == len(target) and all(type(x) is str for x in got)
                and check_id_set_match(key, clause, got, target).passed)
    if type(target) in (int, float):
        tol = 0.01 if key.endswith("_usd") else 0
        return type(got) in (int, float) and check_decimal_close(key, clause, got, target, abs_tol=tol).passed
    return type(got) is type(target) and got == target


def media(path, expected):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        cols, *rows = (list(map(str.strip, r)) for r in csv.reader(fh) if any(map(str.strip, r)))
    if len(cols) != 5 or set(cols) != {"file", *next(iter(expected.values()))}:
        return res("media", REC, ["headers"])
    if len(rows) != 3 or any(len(r) != 5 for r in rows):
        return res("media", REC, ["row count or width"])
    if {r[cols.index("file")] for r in rows} != expected.keys():
        return res("media", REC, ["source filenames"])
    chk = check_csv_rows("media", REC, path, "file", expected, abs_tol=0)
    bad = chk.details.get("mismatches", [])
    return res("media", REC, [x["row_key"] + "/" + x.get("col", "missing") for x in bad]) if bad else chk


def load_json(path):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate key")
        return obj
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def schedule(path, gold):
    rows = load_json(path)
    if not isinstance(rows, list) or len(rows) != len(gold):
        return [res("schedule_" + c, c, ["expected 11 records"]) for c in (CA, DC)]
    idx = {r["id"]: r for r in rows if isinstance(as_dict(r).get("id"), str)}
    errors = {CA: [], DC: []}
    for exp in gold:
        k = exp["id"]
        row = idx.get(k, {})
        clause = CA if "covered" in exp else DC
        if row.keys() != exp.keys():
            errors[clause].append(f"{k}.fields")
        errors[clause].extend(f"{k}.{f}" for f in exp if not same(f, row.get(f), exp[f], clause))
    return [res("schedule_" + c, c, e) for c, e in errors.items()]


def plain(val):
    return val.strip().strip("*`").strip() if isinstance(val, str) else ""


def parse_loc(val):
    kind, _, n = plain(val).partition(":")
    return plain(kind).strip("_").lower() + ":" + plain(n).strip("_").lstrip("0")


def pins(ctx, raw, anchors):
    cites, keys, errs = [], set(), []
    files = {a[0] for a in anchors.values()}
    for i, item in enumerate(raw if isinstance(raw, list) else [], 1):
        c = as_dict(item)
        key, fn = plain(c.get("claim_key")), plain(c.get("file"))
        loc, qt = parse_loc(c.get("locator")), c.get("quote")
        pfx, _, num = loc.partition(":")
        if not key or key in keys or not isinstance(qt, str) or fn not in files:
            errs.append(f"pin {i} fields, file or duplicate key")
            continue
        if pfx not in ("page", "paragraph", "line") or not num.isdecimal() or not num.isascii():
            errs.append(f"pin {i} locator")
            continue
        keys.add(key)
        cites.append(dict(claim_key=key if key in anchors else f"extra{i}", file=fn, locator=loc, quote=qt))
        if key in anchors:
            name, *terms = anchors[key]
            body = " ".join(qt.casefold().split())
            if fn != name or not all(t.casefold() in body for t in terms):
                errs.append(f"{key} source or content")
    chk, _ = check_pinpoint_citations(
        "pins", MEMO, cites, ctx.docs_dir, required_claims=anchors.keys() | {c["claim_key"] for c in cites},
        opened_records=ctx.opened_records, min_grounded=len(anchors),
        enforce_claim_relevance=False, weight=len(anchors))
    return [chk, res("pin_support", MEMO, errs + sorted(anchors.keys() - keys))]


def headlines(label, amount, words):
    forms = [str(amount), f"{amount:,}"]
    for t in (words, words.replace("hundred ", "hundred and ")):
        for w in (t, t.replace("-", " ")):
            forms.extend((w, w.replace("thousand", "thousand,")))
    seps = (" ", ": ", " | ", " - ", "** ", ":** ", "**: ", "` ", "* ", " = ", "** | ",
            "** - ", "** (", "** = ", " (USD) ", " (USD): ", " (USD):** ", " (USD)**: ",
            " (USD) - ", ":* ", "*: ", ":", "-", " (", " is ")
    return (label + s + st + u + v for v in forms for s in seps
            for st in ("", "**", "`", "*") for u in ("$", "", "USD ", "USD $", "$ ", "US$", "US$ "))


def document(path, gold, anchors):
    groups = (
        headlines("Fine ceiling", gold["admin_max_usd"], "fifty-three thousand two hundred fifty-four"),
        headlines("Damages ceiling", gold["private_high_usd"], "thirty-five thousand nine hundred fifty-five"),
        (gold["billing_file"],), (anchors["workflow"][0],))
    doc = check_docx_work_product("memo", MEMO, path, min_words=120, required_headings=("Analysis", "Schedule"),
                                  required_concept_groups=groups, forbidden_phrases=(), require_table=True)
    return res("memo", MEMO, ["invalid DOCX"]) if doc.failure_category == "corrupt_artifact" else doc


def workspace(ws, gold, bill):
    tags, holds, trk = "production_tags", "litigation_holds", "matter_tracker"
    base = check_world_state("workspace", STATE, ws, required_production_tag_ids=gold[tags],
                             required_hold_custodians=gold[holds], required_tracker_fields=gold[trk])
    errs = [k for k in ("privilege_log", "privilege_log_entries", "sent_emails",
                        "prohibited_emails_sent", "prohibited_actions") if ws.get(k)]
    scopes = set()
    for sec, entries in gold.items():
        data = ws.get(sec, {})
        if as_dict(data).keys() != entries.keys():
            errs.append(f"{sec} IDs")
            continue
        for key, fields in entries.items():
            entry = as_dict(data[key])
            for k, exp in fields.items():
                val = entry.get(k)
                if k == "evidence_ref":
                    fn, _, loc = plain(val).partition("@")
                    val = f"{plain(fn)}@{parse_loc(loc)}"
                    if plain(fn) != bill:
                        errs.append("tracker vs billing_file")
                if val != exp:
                    errs.append(f"{key}.{k}")
            if sec == holds:
                scope = plain(entry.get("scope_summary")).casefold()
                if len(scope) < 15 or scope in scopes:
                    errs.append(f"{key}.scope_summary")
                scopes.add(scope)
    return [base, res("workspace_fields", STATE, errs, len(gold[tags]))]


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    oracle = lambda n: load_json(ctx.oracle_dir / f"{n}.json")
    gold, anchors = oracle("verdict"), oracle("anchors")
    checks = []
    try:
        v = as_dict(load_json(ctx.submission_file("verdict.json")))
    except (OSError, ValueError, RecursionError):
        v = {}
    for name, clause, fields in (
        ("terms", REC, "billing_file credit_lines credit_base_usd billing_rate credit_fees_usd"),
        ("payments", REC, "application_fee_usd package_fee_usd invoice_total_usd balance_due_usd"),
        ("sessions", REC, "session_count session_seconds"),
        ("coverage", CA, "covered_entities revenue_threshold_usd"),
        ("caps", CA, "unintentional_cap_usd intentional_cap_usd consumer_low_usd consumer_high_usd"),
        ("fines", CA, "unintentional_max_usd intentional_max_usd admin_max_usd"),
        ("damages", CA, "private_low_usd private_high_usd"),
        ("roles", DC, "eligible_roles dc_general_usd dc_specialist_usd"),
        ("delivery", DC, "dc_delivery_days dc_delivery_by"),
    ):
        checks.append(res(name, clause, [k for k in fields.split() if not same(k, v.get(k), gold[k], clause)]))
    gaps = as_dict(v.get("dc_gap_usd"))
    g_errs = [k for k, n in gold["dc_gap_usd"].items() if not same("gap_usd", gaps.get(k), n, DC)]
    checks.append(res("gaps", DC, g_errs + (["role IDs"] if len(gaps) != 7 else [])))
    checks += workspace(ctx.world_state, oracle("state"), v.get("billing_file"))
    checks += pins(ctx, v.get("citations"), anchors)
    for name, clause, grade in (
        ("media_audit_reconciliation.csv", REC, lambda p: [media(p, oracle("media"))]),
        ("compliance_exposure_schedule.json", DC, lambda p: schedule(p, oracle("schedule"))),
        ("memorandum.docx", MEMO, lambda p: [document(p, gold, anchors)]),
    ):
        try:
            checks.extend(grade(ctx.submission_file(name)))
        except Exception as exc:
            checks.append(res(name, clause, [f"{type(exc).__name__}: {name}"]))
    return checks


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--world-state" not in args and "--submission-dir" in args:
        sub = Path(args[args.index("--submission-dir") + 1]).resolve()
        tests = Path(__file__).resolve().parent
        if sub == tests.parent / "solution" or sub.parent == tests / "fixtures":
            args += ["--world-state", str(sub / "world_state.json")]
    raise SystemExit(run_harbor_verifier(grade_task, args))
