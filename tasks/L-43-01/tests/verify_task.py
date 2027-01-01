"""Delaware lending projections, L-43-01."""
import json
import re
from dataclasses import replace
from decimal import Decimal

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_decimal_close, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def result(name, clause, errors):
    return CheckResult(name, clause, not errors, got_summary="; ".join(errors[:10]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def compact(value):
    return " ".join(value.split()) if isinstance(value, str) else value


def schedule(ctx, expected):
    path = ctx.submission_file("assumptions.json")
    errors, found = [], {}
    try:
        rows = json.loads(path.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        if not isinstance(rows, list) or len(rows) > 80:
            errors.append("expected an array of at most 80 copies")
            rows = []
    except (OSError, ValueError, RecursionError) as exc:
        errors.append(f"{type(exc).__name__}: {path.name}")
        rows = []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not isinstance(row.get("doc_id"), str):
            errors.append(f"entry {i} lacks doc_id")
            continue
        key = row["doc_id"]
        if key in found:
            errors.append(f"duplicate entry {i}")
        if key not in expected:
            errors.append(f"unexpected filename at entry {i}")
            key = f"unknown entry {i}"
        found[key] = row
    for name, target in expected.items():
        row = found.get(name, {})
        if not row:
            errors.append(f"missing {name}")
            continue
        for field, value in target.items():
            if field not in row or compact(row[field]) != value:
                errors.append(f"{name} {field}")
    return [check_id_set_match("responsive_files", "I1", list(found), expected),
            result("copies", "I1", errors)]


def locator(raw, sheets):
    kind, _, addr = raw.partition(":")
    kind, addr = kind.strip(" *`"), addr.strip(" *`")
    if sheets is None:
        if kind.casefold() == "paragraph" and re.fullmatch("[1-9][0-9]{0,5}", addr):
            return "paragraph:" + addr
        return ""
    title, _, cells = addr.partition("!")
    sheet = next((s for s in sheets if s.casefold() == title.strip(" *`'").casefold()), None)
    if kind.casefold() != "sheet" or not sheet:
        return ""
    cells = [c.strip(" *`").upper() for c in cells.split(":")]
    if len(cells) > 2 or not all(re.fullmatch("[A-Z][1-9][0-9]{0,5}", c) for c in cells):
        return ""
    height, width = sheets[sheet]
    first, last = cells[0], cells[-1]
    if first[1:] != last[1:] or int(first[1:]) > height or not first[0] <= last[0] <= chr(64 + width):
        return ""
    return f"sheet:{sheet}!{':'.join(cells)}"


def citations(ctx, raw, evidence, files):
    anchors = evidence["anchors"]
    clean, seen, errors, supported = [], set(), [], set()
    if not isinstance(raw, list) or not raw:
        errors.append("missing or empty citations array")
    fields = ("claim_key", "file", "locator", "quote")
    for i, row in enumerate(raw if isinstance(raw, list) else [], 1):
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) and row[k].strip() for k in fields):
            errors.append(f"citation {i} lacks a required string")
            continue
        key, name, loc, quote = (row[k].strip() for k in fields)
        key = key.casefold()
        if key in seen:
            errors.append(f"duplicate claim at citation {i}")
        seen.add(key)
        if name not in files:
            errors.append(f"unknown file at citation {i}")
            continue
        loc = locator(loc, evidence["sheets"].get(name))
        if not loc:
            errors.append(f"invalid locator at citation {i}")
            continue
        if len(re.findall("[A-Za-z0-9_]+", quote)) < 5:
            errors.append(f"citation {i} too short")
        elif not all(t.casefold() in compact(quote).casefold() for t in anchors.get(key, ())):
            errors.append(f"incomplete support for {key}")
        elif name in ctx.opened_records:
            supported.add(key)
        clean.append(dict(claim_key=key, file=name, locator=loc, quote=quote))
    check, _ = check_pinpoint_citations(
        "pinpoints", "I5", clean, ctx.docs_dir, required_claims=seen | set(anchors),
        opened_records=ctx.opened_records, min_grounded=len(anchors), enforce_claim_relevance=False)
    bad = check.details.get("bad_required", [])
    if bad:
        check = replace(check, got_summary=check.got_summary + "; " + "; ".join(bad[:4]))
    supported.difference_update(check.details["missing_claims"])
    errors.extend(f"ungrounded {k}" for k in sorted(anchors.keys() - supported))
    return [check, result("support", "I5", errors)], supported


def production(ctx, state):
    expected = state["production_tags"]
    tags = ctx.world_state.get("production_tags")
    tags = tags if isinstance(tags, dict) else {}
    errors = [f"unread {n}" for n in state["opened_records"] if n not in ctx.opened_records]
    if set(tags) - set(expected):
        errors.append("tagged outside the responsive set")
    if ctx.world_state.get("privilege_log", {}) != state["privilege_log"]:
        errors.append("unsupported privilege log entries")
    for name, fields in expected.items():
        actual = tags.get(name)
        if not isinstance(actual, dict):
            errors.append(f"missing tag for {name}")
        else:
            errors.extend(f"{name} {k}" for k, v in fields.items() if actual.get(k) != v)
    return [check_world_state("production", "I4", dict(ctx.world_state, production_tags=tags),
                              required_production_tag_ids=expected),
            result("dispositions", "I4", errors)]


def heading_terms(title, limit, words):
    marks = ("", "**", "*", "`", "__", "_", "***")
    numbers = (str(limit), f"{limit:,}", f"{limit:,}".replace(",", " "), words, words.replace(" ", "-"))
    return (title + end + sep + start + num for end in marks for start in marks
            for sep in (" ", " - ", ": ", " (", " | ", " / ", " · ", "-", " **(", " [", " • ", " -- ")
            for num in numbers)


def grade_task(ctx: VerifierContext):
    sub = ctx.submission_dir
    # Only offline examples can supply local state.
    if not ctx.world_state and (sub == ctx.tests_dir.parent / "solution" or sub.parent == ctx.tests_dir / "fixtures"):
        ws = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=ws, opened_records=frozenset(ws.get("opened_records", [])))

    def oracle(name):
        return json.loads((ctx.oracle_dir / name).read_text(encoding="utf-8"), parse_float=Decimal)

    gold = oracle("verdict.json")
    state = oracle("world_state.json")
    evidence = oracle("gold_evidence.json")
    copies = {row["doc_id"]: row for row in oracle("assumptions.json")}
    checks = schedule(ctx, copies)
    clauses = {compact(row["historical_clause"]) for row in copies.values()}
    definitions = {compact(row["calculation_sentence"]) for row in copies.values() if row["calculation_sentence"]}
    gold["clause_count"] = len(clauses)
    charge = sum(len(q.split()) for q in clauses | definitions)
    for filing in ("discovery", "expedition"):
        gold[filing + "_remaining"] = gold[filing + "_limit"] - charge

    verdict = ctx.read_submission_json()
    pins, supported = citations(ctx, verdict.get("citations"), evidence, state["opened_records"])
    actions = production(ctx, state)
    for key, target in gold.items():
        if key == "citations":
            continue
        clause = "I3" if key.endswith(("_limit", "_remaining")) else "I2"
        if key == "clause_count":
            clause = "I1"
        elif key.endswith("_privileged"):
            clause = "I4"
        value = verdict.get(key)
        if type(target) in (int, Decimal):
            number = value if type(value) in (int, float) else None
            checks.append(check_decimal_close(key, clause, number, target, abs_tol=Decimal(0)))
            continue
        errors = []
        if key not in verdict:
            errors.append(f"missing {key}")
        elif type(value) is not type(target) or value != target:
            errors.append(f"expected {json.dumps(target)}")
        if key == "attachments_privileged" and not all(c.passed for c in actions):
            errors.append("production review incomplete or inconsistent")
        for claim in evidence["support_for"].get(key, ()):
            if claim not in supported:
                errors.append(f"missing support for {claim}")
        checks.append(result(key, clause, errors))
    checks.extend(actions + pins)
    path = ctx.submission_file("partner.docx")
    try:
        memo = check_docx_work_product(
            "partner", "I5", path, min_words=120, required_headings=("Discovery", "Expedition"),
            required_concept_groups=(heading_terms("Discovery", gold["discovery_limit"], "one thousand"),
                                     heading_terms("Expedition", gold["expedition_limit"], "three thousand")),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = replace(memo, got_summary="invalid partner.docx")
        checks.append(memo)
    except Exception as exc:
        checks.append(result("partner", "I5", [f"{type(exc).__name__}: {path.name}"]))
    return checks


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
