"""L-14-01."""
import csv
import json
import re
from dataclasses import replace

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, normalize, run_harbor_verifier, work_product,
)

DISC, FILE = "IC-01", "IC-04"


def result(name, clause, issues):
    return CheckResult(name, clause, not issues, got_summary=", ".join(issues) or "ok",
                       failure_category="value_mismatch" if issues else "")


def local_context(ctx):
    local = (ctx.submission_dir == ctx.tests_dir.parent / "solution" or
             ctx.submission_dir.parent == ctx.tests_dir / "fixtures")
    if local and set(ctx.world_state) <= {"opened_records", "prohibited_actions"}:
        state = ctx.read_submission_json("world_state.json") | ctx.world_state
        return replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))
    return ctx


def decision(key, got, expected, clause):
    if isinstance(expected, list):
        if not isinstance(got, list) or not all(plain(x) for x in got):
            return result(key, clause, ["expected an array of IDs"])
        if len({normalize(x) for x in got}) != len(got):
            return result(key, clause, ["duplicate IDs"])
        return check_id_set_match(key, clause, got, expected)
    if key.endswith("_usd"):
        return check_decimal_close(key, clause, got, expected)
    if key == "appendix_start":
        return check_date_equiv(key, clause, got, expected)
    ok = type(got) is type(expected) and got == expected
    return result(key, clause, [] if ok else [f"expected {expected!r}"])


def schedule(ctx, filename, key, clause):
    path = ctx.submission_file(filename)
    with (ctx.oracle_dir / filename).open() as stream:
        expected = {row.pop(key): row for row in csv.DictReader(stream)}
    try:
        with path.open(newline="", encoding="utf-8-sig") as stream:
            count = sum(any(cell.strip() for cell in row) for row in csv.reader(stream)) - 1
        if count != len(expected):
            return result(filename, clause, [f"expected {len(expected)} data rows, found {count}"])
        check = check_csv_rows(filename, clause, path, key, expected, abs_tol=0)
    except (OSError, UnicodeError, csv.Error) as exc:
        return result(filename, clause, [f"{type(exc).__name__}: {path.name}"])
    bad = check.details.get("mismatches", [])
    return replace(check, got_summary=check.got_summary + (str(bad) if bad else ""))


def plain(value):
    return normalize(value.replace("*", "").replace("`", "")) if isinstance(value, str) else ""


def citations(ctx, entries, required, anchors):
    targets = {c["claim_key"]: c for c in required}
    files = {c["file"] for c in required}
    seen = set()
    for i, c in enumerate(entries if isinstance(entries, list) else []):
        c = c if isinstance(c, dict) else {}
        k, f, q = plain(c.get("claim_key")), c.get("file"), c.get("quote")
        loc = plain(c.get("locator")).replace(" ", "")
        target = targets.get(k)
        duplicate = k in seen
        name = "cite_" + k if target and not duplicate else f"supplement_{i}"
        seen.add(k)
        if not k or duplicate:
            error = "empty or duplicate claim key"
        elif not isinstance(f, str) or f not in files:
            error = "unknown exhibit"
        elif target and (f, loc) != (target["file"], target["locator"]):
            error = "wrong exhibit or locator"
        elif not loc.startswith("page:" if f.endswith(".pdf") else "line:") or not loc[5:].isdecimal():
            error = "invalid locator"
        elif not isinstance(q, str) or len(re.findall("[A-Za-z0-9_]+", q)) < 5:
            error = "need five words"
        else:
            terms = anchors.get(k, anchors["metadata"]) if target else []
            missing = [t for t in terms if normalize(t) not in normalize(q)]
            check, _ = check_pinpoint_citations(name, FILE, [dict(c, locator=loc, claim_key=k)],
                ctx.docs_dir, required_claims=[k], opened_records=ctx.opened_records,
                enforce_claim_relevance=bool(target))
            if not check.passed:
                yield replace(check, got_summary=check.got_summary + str(check.details["bad_required"]))
            else:
                yield result(name, FILE, ["missing " + t for t in missing])
            continue
        yield result(name, FILE, [error])
    for k in sorted(targets.keys() - seen):
        yield result("cite_" + k, FILE, ["missing citation"])


def referenced(ref, sources, opened):
    pins = {normalize(f): locs for f, locs in sources.items() if f in opened}
    units = dict.fromkeys(("p", "pp", "page", "pages"), "page")
    units.update(dict.fromkeys(("l", "line", "lines"), "line"))
    tokens = plain(ref).replace(";", " ; ").translate(str.maketrans({c: " " for c in "():,[]#@|=-"}))
    words = [t.strip(".") for t in tokens.replace("p.", "p ").replace("l.", "l ").split()] + [""] * 3
    source = ""
    for i, t in enumerate(words[:-3]):
        if t == ";" or t.endswith((".pdf", ".txt")):
            source = t
        n, link, other = words[i+1:i+4]
        if t in units and n.isdecimal():
            file = other if link in ("in", "of") and other.endswith((".pdf", ".txt")) else source
            if units[t] + ":" + n.lstrip("0") in pins.get(file, ()):
                return True
    return False


def actions(ctx, rules):
    gold = json.loads((ctx.oracle_dir / "world_state.json").read_text())
    state = ctx.world_state
    yield check_world_state("matter_actions", FILE, state,
                            required_production_tag_ids=gold["production_tags"],
                            required_hold_custodians=gold["litigation_holds"],
                            required_tracker_fields=gold["matter_tracker"])
    for section, records in gold.items():
        actual = state.get(section) or {}
        issues = []
        for key, target in records.items():
            row = actual.get(key) if isinstance(actual, dict) else None
            if not isinstance(row, dict):
                issues.append(f"missing {key}")
                continue
            issues.extend(f"{key}.{f}" for f, v in target.items() if row.get(f) != v)
            if section == "litigation_holds":
                if plain(row.get("scope_summary")) not in map(normalize, rules["scope_classes"][key]):
                    issues.append(f"{key} preservation class")
            if section == "matter_tracker":
                if not referenced(row.get("evidence_ref"), rules["support"][key], ctx.opened_records):
                    issues.append(f"{key} lacks supporting pinpoint")
        yield result(section, FILE, issues)


def dollars(n, rules):
    words = rules["words"][str(n)]
    variants = {words, words.replace("hundred ", "hundred and ")}
    variants.update(w.replace("-", " ") for w in list(variants))
    return [str(n), f"{n:,}", *sorted(variants)]


def positions(path, gold, rules):
    # SDK rows are atomic.
    tables = work_product(path.read_bytes())[1]
    rows = [plain(r) for r in tables[0][1:]] if tables else []
    expected = dict(rules["positions"])
    expected["Local limit"] = "YES" if gold["local_scope_limit"] else "NO"
    for action in ("answer", "object"):
        expected.update(dict.fromkeys(gold[action + "_now"], action))
    expected.update({"Approved funding": gold["total_funding_usd"], "Agency maximum": gold["agency_max_usd"]})
    issues = []
    for label, value in expected.items():
        choices = {f"{label} | {value}"}
        if isinstance(value, int):
            choices = {f"{label} | {s}{n}{d}" for s in ("", "$", "USD ") for n in dollars(value, rules)
                       for d in ("", ".00", " dollars", " USD")}
        if label == "September 2022 fallback":
            delta = value - expected["January 2022 fallback"]
            choices.update(f"September 2022 change | {s}{n}{d}" for s in ("+", "+$", "$+", "$", "")
                           for n in dollars(delta, rules) for d in ("", ".00", " dollars"))
        if set(map(normalize, choices)).isdisjoint(rows):
            issues.append(label)
    if len(rows) != len(expected):
        issues.append("wrong decision count")
    return result("positions", FILE, issues)


def grade_task(ctx: VerifierContext) -> list[CheckResult]:
    ctx = local_context(ctx)
    verdict = ctx.read_submission_json("verdict.json")
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    rules = json.loads((ctx.oracle_dir / "criteria.json").read_text())
    pins = gold.pop("citations")
    checks = [decision(k, verdict.get(k), v, rules["clauses"][k]) for k, v in gold.items()]
    checks.append(schedule(ctx, "edny_rogs.csv", "rog_id", DISC))
    checks.append(schedule(ctx, "media_audit.csv", "file", FILE))
    checks.extend(citations(ctx, verdict.get("citations"), pins, rules["anchors"]))
    checks.extend(actions(ctx, rules))
    path = ctx.submission_file("partner_memorandum.docx")
    try:
        memo = check_docx_work_product(
            "memo", FILE, path, min_words=120,
            required_headings=("Discovery", "California", "Economics", "Preservation"),
            required_concept_groups=(dollars(gold["total_funding_usd"], rules),
                                     dollars(gold["agency_max_usd"], rules)),
            forbidden_phrases=())
        if memo.failure_category == "corrupt_artifact":
            memo = result("memo", FILE, ["invalid DOCX"])
        elif memo.passed:
            checks.append(positions(path, gold, rules))
    except Exception as exc:
        memo = result("memo", FILE, [f"{type(exc).__name__}: {path.name}"])
    return [*checks, memo]


if __name__ == "__main__":
    raise SystemExit(run_harbor_verifier(grade_task))
