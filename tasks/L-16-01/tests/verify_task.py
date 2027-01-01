import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_docx_work_product,
    check_id_set_match, check_pinpoint_citations, check_world_state, run_harbor_verifier,
)


def result(key, clause, errors):
    return CheckResult(key, clause, not errors, got_summary=", ".join(errors[:12]) or "ok",
                       failure_category="value_mismatch" if errors else "")


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj


def replay(ctx, audits, gold):
    stamps = {}
    for name, uid in audits.items():
        for line in (ctx.docs_dir / name).read_text().splitlines():
            if line.startswith("Recorded Timestamp Metadata:"):
                stamps[uid] = datetime.fromisoformat(line.split()[-1])
    ranked = sorted(stamps, key=stamps.get)
    days = "02-19 02-20 02-21 04-22 05-23 07-02".split()
    dates = dict(zip(ranked, (date.fromisoformat("2025-" + d) for d in days), strict=True))
    cutoff = date.fromisoformat(gold["cutoff"])
    levies = {uid: (stamps[uid], dates[uid].isoformat(), dates[uid] >= cutoff)
              if uid in dates else (None, None, None) for uid in audits.values()}
    repeats = {}
    for a, b in zip(ranked[::2], ranked[1::2]):
        ends = {a: dates[a] + timedelta(days=gold["service_days"]),
                b: dates[b] + timedelta(days=gold["termination_days"])}
        flag = max(ends.values())
        controls = sorted(k for k in ends if ends[k] == flag)
        # The only weekday closure encountered is Labor Day.
        while flag.weekday() >= 5 or flag == date(2025, 9, 1):
            flag += timedelta(days=1)
        repeats[a] = (b, controls, flag.isoformat())
    return levies, repeats


def schedule(name, rows, expected, key, fields):
    found, errors = {}, []
    for i, row in enumerate(rows if type(rows) is list else [], 1):
        uid = row.get(key) if type(row) is dict else None
        if type(uid) is not str or uid not in expected or uid in found:
            errors.append(f"entry {i}: unknown or duplicate {key}")
        else:
            found[uid] = row
    errors.extend("missing " + k for k in expected if k not in found)
    yield result(name, "I2", errors)
    for uid, values in expected.items():
        errors = []
        for field, want in zip(fields.split(), values, strict=True):
            value = found.get(uid, {}).get(field, ...)
            if field == "controls" and type(value) is list and all(type(x) is str for x in value):
                value = sorted(value)
            if field == "utc" and type(value) is str:
                try:
                    if not any(x.strip("0") for x in re.findall("[.,]([0-9]+)", value)):
                        value = datetime.fromisoformat(value.strip().upper())
                except ValueError:
                    pass
            if type(value) is not type(want) or value != want:
                errors.append(f"{uid}.{field}")
        yield result(f"{name}_{uid}", "I2", errors)


def citations(ctx, raw, gold, names):
    refs = {c["claim_key"]: c for c in gold["citations"]}
    seen, issues, pins = set(), [], []
    fields = ("claim_key", "file", "locator", "quote")
    for i, c in enumerate(raw if type(raw) is list else [], 1):
        if type(c) is not dict or not all(type(c.get(k)) is str for k in fields):
            issues.append(f"citation {i}: missing fields")
            continue
        key, name, loc = (c[k].strip(" *`\r\n\t") for k in fields[:3])
        if not key or key in seen or name not in names:
            issues.append(f"citation {i}: invalid key or file")
            continue
        seen.add(key)
        kind, _, num = loc.lower().partition(":")
        kind, num = kind.rstrip("*` "), num.lstrip("*` ").lstrip("0")
        kinds = ("line", "row") if name.endswith(".txt") else ("paragraph",)
        if kind not in kinds or not re.fullmatch("[0-9]+", num):
            issues.append(f"citation {i}: invalid locator")
            continue
        q = c["quote"].strip()
        if len(q.split()) < 5:
            issues.append(f"short quote {i}")
            continue
        text = q.casefold()
        if key in refs:
            ref = refs[key]
            terms = {"home": ("home", "address"), "personal_offer": ("personal", "loan"),
                     "business": ("business", "loan" if "loan" in text else "fund"),
                     "notice": ("recorded", "call" if "call" in text else "quality"),
                     "dated_video": ("video:h264", ref["quote"].split()[-1].casefold())}
            if name != ref["file"] or not all(t in text for t in terms[key.split(":")[0]]):
                issues.append(f"{key}: wrong source or incomplete support")
        else:
            key = f"extra_{i}"
        pins.append(dict(claim_key=key, file=name, locator=kinds[0] + ":" + num, quote=q))
    issues.extend("missing " + k for k in refs if k not in seen)
    claims = refs.keys() | {p["claim_key"] for p in pins}
    grounded, _ = check_pinpoint_citations(
        "pinpoints", "I3", pins, ctx.docs_dir, required_claims=claims,
        opened_records=ctx.opened_records, min_grounded=len(claims), enforce_claim_relevance=False)
    return [result("source_links", "I3", issues), grounded]


def durations(label, *numbers):
    styles = ("", "*", "**", "_", "__", "`", "***")
    return [label + a + sep + b + n for n in numbers for a in styles for b in styles
            for sep in (" | ", "|", "| ", " |")]


def grade_task(ctx: VerifierContext):
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    names = json.loads((ctx.tests_dir / "documents_sha256.json").read_text())
    audits = {n: h[:16] for n, h in names.items() if n.endswith("_media_audit.txt")}
    v = ctx.read_submission_json()

    def scalar(k, clause):
        value = v.get(k)
        ok = type(value) is type(gold[k]) and value == gold[k]
        return result(k, clause, [] if ok else [f"missing or incorrect {k}"])

    out = [scalar(k, "I1") for k in ("months", "service_days", "termination_days")]
    cutoff = v.get("cutoff")
    valid = type(cutoff) is str and re.fullmatch("[0-9]{4}(-[0-9]{2}){2}", cutoff.strip())
    out.append(check_date_equiv("cutoff", "I1", cutoff if valid else None, gold["cutoff"]))

    out.append(scalar("current_count", "I2"))
    levies, repeats = replay(ctx, audits, gold)
    try:
        path = ctx.submission_file("calendar.json")
        rows = json.loads(path.read_text("utf-8-sig"), object_pairs_hook=unique)
        if type(rows) is not dict:
            raise ValueError
    except (ValueError, OSError, RecursionError) as exc:
        rows = {}
        out.append(result("calendar_file", "I2", [f"{type(exc).__name__}: calendar.json"]))
    out += schedule("levies", rows.get("levies"), levies, "audit_id", "utc replay_date fresh")
    out += schedule("repeats", rows.get("repeats"), repeats, "service_id", "termination_id controls first_open")

    out.append(check_id_set_match("review", "I3", ctx.opened_records, names))
    opened = {names[n][:16] for n in names.keys() & ctx.opened_records}
    for k in "home notice business personal_offer dated_video verified served terminated evasion".split():
        ids = v.get(k)
        if type(ids) is not list or not all(type(x) is str and x in opened for x in ids):
            out.append(result(k, "I3", ["missing array or unread source"]))
        elif not ids and len(opened) != len(names):
            out.append(result(k, "I3", ["incomplete review"]))
        elif len(set(ids)) < len(ids):
            out.append(result(k, "I3", ["duplicate ID"]))
        else:
            out.append(check_id_set_match(k, "I3", ids, gold[k]))
    out += citations(ctx, v.get("citations"), gold, names)
    out.append(scalar("release", "I4"))
    state = ctx.world_state
    tags = state.get("production_tags", {})
    if type(tags) is dict:
        out.append(check_world_state("collection", "I4", state, required_production_tag_ids=audits))
    else:
        out.append(result("collection", "I4", ["invalid production_tags"]))
        tags = {}
    issues = [] if tags.keys() == audits.keys() else ["incorrect tag set"]
    for name in audits:
        tag = tags.get(name)
        for k, val in dict(item_id=name, responsiveness="responsive", bates_group="NATIVE", objection_codes=[]).items():
            if type(tag) is not dict or tag.get(k) != val:
                issues.append(f"{name}.{k}")
    out.append(result("tag_values", "I4", issues))
    try:
        memo = check_docx_work_product(
            "memorandum", "I4", ctx.submission_file("memorandum.docx"), min_words=120,
            required_headings=("Calendar", "Evidence"), forbidden_phrases=(),
            required_concept_groups=(
                durations("Lookback", "12", "twelve", "one year", "1 year"),
                durations("Service", "100", "one hundred", "a hundred", "one-hundred"),
                durations("Termination", "60", "sixty"),
                tuple(names) + tuple(h[:16] for h in names.values())))
        if memo.failure_category == "corrupt_artifact":
            memo = result("memorandum", "I4", ["invalid memorandum.docx"])
    except (SyntaxError, OSError, ValueError, RuntimeError) as exc:
        memo = result("memorandum", "I4", [f"{type(exc).__name__}: memorandum.docx"])
    out.append(memo)
    return out


if __name__ == "__main__":
    args = sys.argv
    if "--submission-dir" in args and not any(a.startswith("--world-state") for a in args):
        root = Path(__file__).resolve().parent
        sub = Path(args[args.index("--submission-dir") + 1]).resolve()
        if sub == root.parent / "solution" or sub.parent == root / "fixtures":
            args.extend(["--world-state", str(sub / "world_state.json")])
    raise SystemExit(run_harbor_verifier(grade_task))
