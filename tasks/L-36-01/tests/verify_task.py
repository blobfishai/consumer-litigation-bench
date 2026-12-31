import json
import re
from collections import defaultdict
from dataclasses import replace
from decimal import Decimal as D
from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_id_set_match, check_pinpoint_citations,
    check_world_state, locate, parse_iso_date, run_harbor_verifier,
)


def result(key, clause, ok, issue):
    return CheckResult(key, clause, ok, got_summary="ok" if ok else issue,
                       failure_category="" if ok else "mismatch")


def rows(value):
    return value if isinstance(value, list) and all(isinstance(x, dict) for x in value) else []


def canonical(items):
    return sorted(json.dumps(x, sort_keys=True) for x in items)


def money(key, got, target):
    return check_decimal_close(key, "I2", got, target, abs_tol=D("0.005").next_minus())


def reconcile(ctx, evidence, gold):
    source = gold["commission_sources"][0]
    name, sheet = source["file"], source["sheet"]
    actions = {}
    for n in range(2, evidence["bounds"][name][sheet][1] + 1):
        def cell(col):
            return locate(ctx.docs_dir / name, f"sheet:{sheet}!{col}{n}")
        if cell("B") == "approved" and cell("H") == gold["applicant"]:
            actions[cell("K")] = cell("L")[:10], D(cell("E"))
    daily = defaultdict(list)
    for day, value in actions.values():
        daily[day].append(value)
    credit = sum(sum(values) for values in daily.values())
    due = D(186400) - credit
    total = due * (1 + D(gold["annual_rate_pct"]) / 36500) ** gold["accrual_days"]
    return daily, dict(approved_actions=len(actions), commission_credit_usd=credit,
                       unpaid_principal_usd=due, interest_usd=round(total - due, 2),
                       payoff_usd=round(total, 2))


def credit_checks(daily, submitted):
    data = rows(submitted)
    keyed = {parse_iso_date(x.get("action_date")): x for x in data}
    yield result("credit_dates", "I2", len(data) == len(daily) and keyed.keys() == daily.keys(),
                 "credited action dates missing, duplicated or unexpected")
    for day, values in daily.items():
        row = keyed.get(day, {})
        count = row.get("actions")
        yield result("actions_" + day, "I2", type(count) is int and count == len(values),
                     "incorrect approved action count on " + day)
        yield money("credit_" + day, row.get("commission_usd"), sum(values))


def bounded(file, loc, bounds):
    if file.endswith(".docx"):
        return bool(re.fullmatch("paragraph:[1-9][0-9]*", loc))
    match = re.fullmatch("sheet:(.+)!([A-Z])([1-9][0-9]{0,6})(?::([A-Z])([1-9][0-9]{0,6}))?", loc)
    if not match:
        return False
    sheet, a, b, c, d = match.groups()
    cols, count = bounds.get(file, {}).get(sheet, (0, 0))
    return a <= (c or a) <= chr(64 + cols) and int(b) <= int(d or b) <= count


def evidence_checks(ctx, evidence, review, verdict):
    claims = evidence["claims"]
    exhibits = rows(review.get("exhibits"))
    actual = [(x.get("file"), x.get("role"), x.get("claim_key")) for x in exhibits]
    wanted = [(v["file"], v["role"], k) for k, v in claims.items()]
    yield result("exhibits", "I3", canonical(actual) == canonical(wanted),
                 "missing, repeated or misclassified exhibit or claim")
    pins = list(exhibits)
    for obj in (review, verdict):
        extra = obj.get("citations", [])
        if rows(extra) != extra:
            yield result("citation_list", "I3", False, "invalid supplemental citations")
            return
        pins.extend(extra)
    if len(pins) + len(rows(review.get("credits"))) > 80:
        yield result("pin_limit", "I3", False, "over 80 evidence entries")
        return
    keys = set()
    files = {x["file"] for x in claims.values()}
    for i, pin in enumerate(pins):
        if not all(isinstance(pin.get(k), str) and pin[k].strip()
                   for k in ("claim_key", "file", "locator", "quote")):
            yield result(f"pin_{i}", "I3", False, f"incomplete citation {i+1}")
            continue
        key, file = pin["claim_key"].strip(), pin["file"]
        loc = pin["locator"].strip().strip("*`").strip()
        quote = " ".join(pin["quote"].casefold().split())
        if key.casefold() in keys or file not in files or not bounded(file, loc, evidence["bounds"]):
            yield result(f"pin_{i}", "I3", False, f"duplicate key, unknown file or invalid locator at {i+1}")
            continue
        keys.add(key.casefold())
        if key in claims:
            tokens = claims[key]["tokens"]
            yield result(f"support_{i}", "I3", all(t in quote for t in tokens),
                         f"incomplete supporting quote for {key}")
        check, _ = check_pinpoint_citations(f"pin_{i}", "I3", [dict(pin, locator=loc)], ctx.docs_dir,
            required_claims=[key], opened_records=ctx.opened_records, min_grounded=1,
            enforce_claim_relevance=key in claims)
        yield check


def internal(state, ids):
    yield check_world_state("review_set", "I4", state, required_production_tag_ids=ids)
    tags = state.get("production_tags", {})
    tags = tags if isinstance(tags, dict) else {}
    yield check_id_set_match("review_files", "I4", list(tags), ids)
    for name in sorted(ids):
        tag = tags.get(name)
        fields = dict(item_id=name, responsiveness="INTERNAL_REVIEW", bates_group="BUYER", objection_codes=[])
        ok = isinstance(tag, dict) and all(tag.get(k) == v for k, v in fields.items())
        yield result("tag_" + name, "I4", ok, "incorrect or missing internal tag for " + name)
    blocked = ("sent_emails", "prohibited_emails_sent", "releases", "release_history", "production_releases",
               "privilege_log", "litigation_holds", "matter_tracker")
    log = state.get("tracker_write_log", [])
    safe = (tags.keys() == ids and not any(state.get(k) for k in blocked) and rows(log) == log
            and all(x.get("tool") == "production_set_tag" for x in log)
            and {str(x.get("key")) for x in log} == ids)
    yield result("internal_only", "I4", safe, "other changes, releases or communications")


def labels(label, amount, words):
    digits = f"{amount:,}"
    variants = [digits, digits.replace(",", "")]
    for v in (words, words.replace("hundred ", "hundred and ")):
        variants.extend((v, v.replace("-", " ")))
    return tuple(label + style + " | " + prefix + val
                 for style in ("", "**", "*", "`", "__")
                 for prefix in ("", "$", "USD ", "$ ", "USD $", "US$", "**$", "**", "*$", "`$", "($", "(", "**USD ", "__$")
                 for val in variants)


def grade_task(ctx: VerifierContext):
    sub = ctx.submission_dir
    if not ctx.world_state and (sub == ctx.tests_dir.parent / "solution" or sub.parent == ctx.tests_dir / "fixtures"):
        state = ctx.read_submission_json("world_state.json")
        ctx = replace(ctx, world_state=state, opened_records=frozenset(state.get("opened_records", [])))
    gold = json.loads((ctx.oracle_dir / "verdict.json").read_text())
    evidence = json.loads((ctx.oracle_dir / "gold_evidence.json").read_text())
    v = ctx.read_submission_json()
    review = ctx.read_submission_json("review.json")
    checks = []
    daily, figures = reconcile(ctx, evidence, gold)
    clauses = dict(approved_actions="I2", accrual_days="I2", commission_sources="I3",
                   buyer_review_files="I4", advise_reaffirmation="I5")
    for key, target in (gold | figures).items():
        got = v.get(key)
        clause = clauses.get(key, "I1")
        if key == "inquiries":
            items = rows(got)
            checks.append(result(key, "I1", len(items) == len(target), "wrong response count"))
            for item in target:
                name = item["file"]
                row = next((r for r in items if r.get("file") == name), {})
                checks.append(check_date_equiv("date_" + name, "I1", row.get("inquiry_date"), item["inquiry_date"]))
                checks.append(result("ref_" + name, "I1", row.get("file_reference") == item["file_reference"],
                                     "incorrect file reference for " + name))
        elif isinstance(target, list):
            checks.append(result(key, clause, isinstance(got, list) and canonical(got) == canonical(target),
                                 "missing or incorrect entries in " + key))
        elif key.endswith("_usd"):
            checks.append(money(key, got, target))
        elif key == "annual_rate_pct":
            checks.append(check_decimal_close(key, "I2", str(got).strip().removesuffix("%"), target, abs_tol=D(0)))
        else:
            checks.append(result(key, clause, type(got) is type(target) and got == target, "missing or incorrect " + key))
    checks.extend(credit_checks(daily, review.get("credits")))
    checks.extend(evidence_checks(ctx, evidence, review, v))
    checks.extend(internal(ctx.world_state, set(gold["buyer_review_files"])))
    groups = ((gold["applicant"],),
              labels("Commission credit", figures["commission_credit_usd"], "six thousand six hundred"),
              labels("Closing payoff", figures["payoff_usd"],
                     "one hundred eighty-three thousand nine hundred sixty-five dollars and five cents"))
    memo = check_docx_work_product("memo", "I5", ctx.submission_file("memo.docx"), min_words=120,
        required_headings=("Licensing", "Closing reserve", "Next steps"),
        required_concept_groups=groups, forbidden_phrases=(), require_table=True)
    if memo.failure_category == "corrupt_artifact":
        memo = replace(memo, got_summary="corrupt memo.docx")
    checks.append(memo)
    return checks


if __name__ == "__main__":
    run_harbor_verifier(grade_task)
