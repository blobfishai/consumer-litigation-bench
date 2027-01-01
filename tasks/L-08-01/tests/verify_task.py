import json
import re
import sys
from dataclasses import replace
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, normalize, run_harbor_verifier,
)


def label(value):
    return re.sub("[-_ ]+", "_", str(value).strip().casefold())


def term(value):
    return tuple(w for w in label(value).split("_") if w not in ("a", "an", "the"))


def authority(value):
    return re.sub(r"^(ccp|crc|rule|§)+", "", "".join(value.lower().split()))


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    def oracle(name):
        return json.loads((ctx.oracle_dir / f"{name}.json").read_text())

    gold, schedule, labels, anchors = map(oracle, ("verdict", "exceptions", "labels", "pinpoints"))
    verdict = ctx.read_submission_json()
    data = ctx.read_submission_json("exceptions.json")
    checks, pins, keys, cited = [], [], set(), set()

    def require(cid, clause, ok, error):
        failure = "" if ok else "value_mismatch"
        checks.append(CheckResult(cid, clause, ok, got_summary="ok" if ok else error, failure_category=failure))

    def index(name, rows, want, field, clause="E"):
        rows = rows if isinstance(rows, list) else []
        fmt = authority if field == "authority" else str
        found = {fmt(r[field]): r for r in rows if isinstance(r, dict) and isinstance(r.get(field), str)}
        needed = {r[field] for r in want}
        ok = len(rows) == len(found) and found.keys() == needed
        require(name, clause, ok, f"Missing {sorted(needed-found.keys())} or extra/duplicate {field}")
        return found

    def fields(prefix, clause, row, ref):
        bad = []
        for key, want in ref.items():
            if key in ("citations", "declaration", "allegation", "rebuttal", "file",
                       "brief_counts", "counsel_review_files"):
                continue
            cid, got = prefix + key, row.get(key)
            if key.endswith(("_date", "_deadline")):
                date = got if isinstance(got, str) and len(got.strip()) == 10 else None
                checks.append(check_date_equiv(cid, clause, date, want))
                continue
            if isinstance(want, list):
                ok = isinstance(got, list) and len(got) == len(want)
                if key == "figures_usd":
                    ok = ok and all(type(n) in (int, float) for n in got)
                    amounts = sorted(got) if ok else [None] * len(want)
                    for i, (n, e) in enumerate(zip(amounts, sorted(want))):
                        checks.append(check_decimal_close(cid + str(i), clause, n, e, abs_tol=0))
                else:
                    ok = ok and all(isinstance(x, str) for x in got) and check_id_set_match(
                        cid, clause, map(label, got), want).passed
            elif key in ("authority", "motion_section", "statement_rule"):
                ok = isinstance(got, str) and authority(got) == want
            elif key in ("subject", "discovery_showing", "disclosure"):
                name = ref["authority"] if key == "subject" else key
                ok = term(got) in map(term, [want, *labels.get(name, [])])
            else:
                ok = key in row and type(got) is type(want) and got == want
            if clause != "D":
                require(cid, "E" if key == "applications_admitted" else clause, ok, f"Missing or incorrect {cid}")
            elif not ok:
                bad.append(key)
        if clause == "D":
            require(prefix + "duty", clause, not bad, "Missing or incorrect " + ", ".join(bad))

    fields("", "M", verdict, gold)
    counts = verdict.get("brief_counts")
    fields("brief.", "P", counts if isinstance(counts, dict) else {}, gold["brief_counts"])
    duties = index("subjects", verdict.get("declaration"), gold["declaration"], "authority", "D")
    for ref in gold["declaration"]:
        section = ref["authority"]
        fields(section + ".", "D", duties.get(section, {}), ref)

    def cite(cid, item, file=None, groups=()):
        cited.add(id(item))
        c = item if isinstance(item, dict) else {}
        key, source, loc, quote = (c.get(k) for k in ("claim_key", "file", "locator", "quote"))
        if not all(isinstance(x, str) and x.strip() for x in (key, source, loc, quote)):
            return require(cid, "E", False, "Incomplete citation")
        key = key.strip()
        loc = loc.strip(" *`\r\n\t")
        syntax = r"paragraph:[1-9][0-9]*" if source.endswith(".docx") else r"body|header:[A-Za-z0-9-]+"
        errors = []
        if key == "applications":
            if not cid.startswith("verdict"):
                errors.append("applications belongs in verdict")
            file, groups = gold["citations"][0]["file"], anchors[key]
        if key in keys:
            errors.append("repeated claim_key")
        if source not in ctx.opened_records or (file and source != file):
            errors.append("wrong or unread source")
        if not re.fullmatch(syntax, loc):
            errors.append("invalid locator")
        if len(quote.split()) < 5:
            errors.append("short quote")
        text = normalize(quote)
        if groups and not any(all(t in text for t in group) for group in groups):
            errors.append("missing claim-specific evidence")
        require(cid, "E", not errors, ", ".join(errors))
        keys.add(key)
        if not errors:
            pins.append(dict(c, claim_key=key, locator=loc))

    for table, refs in schedule.items():
        rows = index(table, data.get(table), refs, "file")
        for i, ref in enumerate(refs):
            row = rows.get(ref["file"], {})
            prefix = ref.get("merchant", "notice" + str(i)) + "."
            fields(prefix, "E", row, ref)
            if table == "referrals":
                for role in ("allegation", "rebuttal"):
                    cite(prefix + role, row.get(role), ref["file"], anchors[ref["merchant"]][role])

    for name, items in (("verdict", verdict.get("citations")), ("schedule", data.get("citations", []))):
        for i, item in enumerate(items if isinstance(items, list) else [None]):
            cite(name + str(i), item)
    pending = [verdict, data]
    while pending:
        node = pending.pop()
        if isinstance(node, dict):
            if ("claim_key" in node or "locator" in node) and id(node) not in cited:
                cite(f"extra{len(cited)}", node)
            pending.extend(node.values())
        elif isinstance(node, list):
            pending.extend(node)

    pin, _ = check_pinpoint_citations(
        "grounding", "E", pins, ctx.docs_dir, required_claims=keys | {"applications"},
        opened_records=ctx.opened_records, min_grounded=9, enforce_claim_relevance=False)
    checks.append(replace(pin, got_summary=pin.got_summary + " " + " ".join(pin.details["bad_required"])))

    ws = ctx.world_state
    files = set(gold["counsel_review_files"])
    tags = ws.get("production_tags", {})
    if not isinstance(tags, dict):
        tags = {}
    checks.append(check_world_state("routing", "W", dict(ws, production_tags=tags),
                                    required_production_tag_ids=files))
    require("review_only", "W", tags.keys() == files, "Incorrect counsel review set")
    review = verdict.get("counsel_review_files")
    require("review_list", "W", isinstance(review, list) and len(review) == len(files)
            and all(f in review and f in tags for f in files), "Wrong review list")
    for i, file in enumerate(sorted(files)):
        tag = tags.get(file)
        expected = dict(item_id=file, responsiveness="REVIEW", bates_group="INTERNAL",
                        objection_codes=["COUNSEL_REVIEW"])
        bad = [k for k in expected if not isinstance(tag, dict) or tag.get(k) != expected[k]]
        require("tag" + str(i), "W", not bad, file + " incorrect " + ", ".join(bad))
    actions = ("sent_emails", "prohibited_emails_sent", "privilege_log", "matter_tracker",
               "litigation_holds", "released_documents", "release_actions", "outbound_actions")
    log = ws.get("tracker_write_log", [])
    internal = bool(tags) and isinstance(log, list) and all(
        isinstance(x, dict) and x.get("tool") == "production_set_tag" and str(x.get("key")) in files for x in log)
    require("internal", "W", internal and not any(ws.get(k) for k in actions), "Unauthorized state change")
    unread = {p.name for p in ctx.docs_dir.glob("*") if p.is_file() and not p.name.startswith(".")} - ctx.opened_records
    require("opened", "E", not unread, f"Unread exhibits {sorted(unread)}")

    def count_group(table, words, modifiers):
        marks = ("", "*", "**", "`")
        return [f"{n}{a} {b}{m}{table}" for n in (words, gold["brief_counts"][table])
                for m in ("", *modifiers) for a in marks for b in marks]

    groups = (("FTC", "Federal Trade Commission"),
              tuple(r["merchant"] for r in schedule["referrals"]),
              count_group("referrals", "four", ("merchant ", "impeachment ", "perjury ")),
              count_group("notices", "three", ("email ", "order ", "court ")))
    doc = check_docx_work_product(
        "memorandum", "P", ctx.submission_file("memorandum.docx"), min_words=120,
        required_headings=("Evidence", "Motion readiness", "Next steps"),
        required_concept_groups=groups, forbidden_phrases=())
    if doc.failure_category == "corrupt_artifact":
        doc = replace(doc, got_summary="Invalid memorandum.docx")
    return checks + [doc]


if __name__ == "__main__":
    args = sys.argv
    if "--submission-dir" in args and not any(a.startswith("--world-state") for a in args):
        root = Path(args[args.index("--submission-dir") + 1])
        args += ["--world-state", str(root / "world_state.json")]
    run_harbor_verifier(grade_task)
