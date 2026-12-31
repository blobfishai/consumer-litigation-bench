import csv, json, re
from dataclasses import replace
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_decimal_close,
    check_docx_work_product, check_pinpoint_citations, check_world_state,
    normalize, run_harbor_verifier, work_product,
)

CSV = "hosting_reimbursement_and_ca_dnc_schedule.csv"
DOC = "coverage_reimbursement_and_compliance_memo.docx"
CENT = Decimal("0.01")


def oracle(ctx, name):
    return json.loads((ctx.oracle_dir / (name + ".json")).read_text())


def result(key, clause, errs, expected=""):
    return CheckResult(key, clause, not errs, expected_summary=expected,
        got_summary=", ".join(errs) or "ok", failure_category="value_mismatch" if errs else "")


def clean(x):
    return x.strip() if isinstance(x, str) else ""


def obj(x):
    return x if isinstance(x, dict) else {}


def page(s):
    return re.sub("(^|#)page:0+([1-9][0-9]*)$", r"\1page:\2", s)


def schedule(ctx, v):
    path = ctx.submission_file(CSV)
    with (ctx.oracle_dir / CSV).open() as fh:
        rows = {r["file"]: r for r in csv.DictReader(fh)}
    try:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            cols, *data = [r for r in csv.reader(fh, strict=True) if len(r) > 1 or any(map(str.strip, r))]
        cols = list(map(str.strip, cols))
        if sorted(cols) != sorted(next(iter(rows.values()))):
            return result("schedule", "IC-04", ["expected ten unique headers"])
        errs = [f"row {i} width" for i, r in enumerate(data, 2) if len(r) != 10]
        if errs or len(data) != len(rows):
            return result("schedule", "IC-04", errs or ["expected six invoices"])
        check = check_csv_rows("invoices", "IC-04", path, "file", rows)
        if not check.passed:
            errs.append(check.failure_category)
            errs += [m["row_key"] + "." + m.get("col", "missing") for m in check.details.get("mismatches", [])]
        if sorted(r[cols.index("file")].strip() for r in data) != sorted(rows):
            errs.append("invoice inventory")
        flags = [r[cols.index("ca_dnc_statutory_compliant")].strip().lower() for r in data]
        for flag, kind in (("true", "compliant"), ("false", "noncompliant")):
            if flags.count(flag) != v.get(f"ca_dnc_{kind}_wave_count"):
                errs.append(kind + " wave count")
    except (OSError, csv.Error, ValueError) as exc:
        errs = [f"{type(exc).__name__}: {path.name}"]
    return result("schedule", "IC-04", errs)


def citations(ctx, raw, gold):
    anchors = oracle(ctx, "anchors")
    refs = {r["claim_key"]: r for r in gold}
    allowed = {r["file"] for r in gold}
    entries, files, errs = [], {}, []
    for i, row in enumerate(raw if isinstance(raw, list) else [], 1):
        key, name, loc, quote = (clean(obj(row).get(k)) for k in ("claim_key", "file", "locator", "quote"))
        if not key or key in files or name not in allowed or not quote:
            errs.append(f"cite {i} invalid key, file or quote")
            continue
        files[key] = name
        while loc and loc[0] == loc[-1] and loc[0] in "*`":
            loc = loc[1:-1].strip()
        loc = page(loc)
        if loc.lower() == "header:date":
            loc = "header:Date"
        if key in refs and (refs[key]["file"], refs[key]["locator"]) != (name, loc):
            errs.append(f"cite {i} source")
        syntax = "page:[1-9][0-9]*" if name.endswith(".pdf") else "body|header:[A-Za-z0-9-]+"
        if not re.fullmatch(syntax, loc):
            errs.append(f"cite {i} locator")
            continue
        text = normalize(quote)
        if not all(t in text for t in anchors.get(key, ())):
            errs.append(f"cite {i} {key} passage")
        if key == "submission" and text.rstrip(".") != normalize(refs[key]["quote"]).rstrip("."):
            errs.append("submission sentence boundaries")
        entries.append(dict(claim_key=key, file=name, locator=loc, quote=quote))
    errs += [k + " missing" for k in refs if k not in files]
    pins, unread = check_pinpoint_citations("pinpoints", "IC-08", entries, ctx.docs_dir,
        required_claims=set(files) | set(refs), opened_records=ctx.opened_records,
        enforce_claim_relevance=False, min_grounded=len(refs))
    if not pins.passed:
        bad = [k if k in refs else "supplement" for k in pins.details["missing_claims"]]
        pins = replace(pins, got_summary=f"ungrounded {bad}, unread {unread}", details={"unread_cited_files": unread})
    return files, [pins, result("passages", "IC-08", errs)]


def state_checks(ctx, v, files, aliases):
    want = oracle(ctx, "world_state")
    ws = ctx.world_state
    yield check_world_state("log_and_tags", "IC-06", ws,
        required_privilege_log_ids=want["privilege_log"],
        required_production_tag_ids=want["production_tags"])
    yield check_world_state("holds_and_dates", "IC-07", ws,
        required_hold_custodians=want["litigation_holds"],
        required_tracker_fields=want["matter_tracker"])
    scopes = set()
    for group, records in want.items():
        if not isinstance(records, dict):
            continue
        clause = "IC-06" if group in ("privilege_log", "production_tags") else "IC-07"
        got = obj(ws.get(group))
        errs = [] if got.keys() == records.keys() else ["wrong entry set"]
        for item, ref in records.items():
            row = obj(got.get(item))
            for field, target in ref.items():
                val = row.get(field)
                if field == "scope_summary":
                    scope = normalize(clean(val))
                    ok = len(scope) >= 15 and scope not in scopes
                    scopes.add(scope)
                elif field == "rationale":
                    ok = bool(clean(val))
                elif field in aliases:
                    ok = re.sub("[- ]", "_", clean(val).upper()) in [target, *aliases[field]]
                elif field == "status":
                    ok = val == target == v.get(item)
                elif field == "evidence_ref":
                    ok = page(clean(val)) == target
                else:
                    ok = val == target
                if not ok:
                    errs.append(f"{item}.{field}")
            if group == "privilege_log" and files.get("forward") != item:
                errs.append("forward exhibit mismatch")
        yield result(group, clause, errs)


def headline(label, value, words):
    amounts = [Decimal(value) + n * CENT for n in (0, -1, 1)]
    forms = [format(a, fmt) for a in amounts for fmt in (".2f", ",.2f")]
    forms += [a + " USD" for a in forms]
    for phrase in (words, words.replace("hundred ", "hundred and ")):
        forms.extend([phrase, phrase.replace("-", " ")])
    styles = ("", "*", "**", "`")
    return [normalize(f"{x}{label}{x} | {y}{unit}{a}{y}") for a in forms
            for x in styles for y in styles for unit in ("", "$", "USD ", "USD $", "$ ", "US$")]


def grade_task(ctx: VerifierContext):
    sub = ctx.submission_dir
    local = sub == ctx.tests_dir.parent / "solution" or sub.parent == ctx.tests_dir / "fixtures"
    if local and ctx.world_state.keys() <= {"opened_records", "prohibited_actions"}:
        ws = {**ctx.read_submission_json("world_state.json"), **ctx.world_state}
        ctx = replace(ctx, world_state=ws, opened_records=frozenset(ws.get("opened_records", [])))
    v = ctx.read_submission_json()
    gold, fmt = oracle(ctx, "verdict"), oracle(ctx, "formats")
    checks = []
    for clause, spec in oracle(ctx, "clauses").items():
        errs = []
        for key in spec["keys"]:
            target, val = gold[key], v.get(key)
            if key.endswith("_usd") and target is not None:
                amount = check_decimal_close(key, clause, val, target)
                if not amount.passed:
                    errs.append(f"{key} {amount.failure_category}")
                continue
            if key.endswith("_section") and isinstance(val, str):
                prefix = fmt["section_prefixes"][clause]
                val = re.sub(f"^(?:{prefix})? *(?:§|section)? *", "", val.strip(), flags=re.I)
            if key not in v or type(val) is not type(target) or val != target:
                got = repr(val) if re.fullmatch("[0-9.()-]{1,24}([(][a-z][)])?|True|False", str(val)) else type(val).__name__
                errs.append(f"{key} got {got}" if key in v else f"{key} missing")
        summary = spec["requirement"] + " (" + ", ".join(spec["keys"]) + ")"
        checks.append(result(clause.replace("IC", "CHK"), clause, errs, summary))
    files, pins = citations(ctx, v.get("citations"), gold["citations"])
    checks += [schedule(ctx, v), *pins]
    checks += state_checks(ctx, v, files, fmt["aliases"])
    path = ctx.submission_file(DOC)
    try:
        groups = [headline(label, gold[k], words) for label, k, words in fmt["headlines"]]
        memo = check_docx_work_product("memo", "IC-08", path, min_words=120,
            required_headings=("Analysis", "Schedule"), require_table=True,
            required_concept_groups=groups, forbidden_phrases=())
        if memo.passed:
            tables = work_product(path.read_bytes())[1]
            if not any(len(t) == 3 and all(r.count(" | ") == 1 for r in t) and
                       all(set(g).intersection(map(normalize, t[1:])) for g in groups) for t in tables):
                memo = result("memo", "IC-08", ["two-column schedule label/amount pairs"])
    except Exception as exc:
        memo = result("memo", "IC-08", [f"{type(exc).__name__}: {path.name}"])
    if memo.failure_category == "corrupt_artifact":
        memo = result("memo", "IC-08", [DOC])
    return checks + [memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
