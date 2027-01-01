#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

def call(name, **args):
    data = json.loads(subprocess.check_output(
        ["tool", "call", name], input=json.dumps(args), text=True))
    if not data.get("ok"):
        raise RuntimeError((name, data.get("error")))
    return data

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
for item in call("documents_list")["items"]:
    offset = 0
    while True:
        result = call("documents_read", item_id=item["item_id"], offset=offset, limit=50)
        if not result["truncated"]:
            break
        offset += result["returned"]

exports, annual, collection = [], [], []
by_year = defaultdict(lambda: defaultdict(list))
# Judicial Council EJ-156 amounts under CCP § 704.220 for the two levy dates.
limit = Decimal("2244")
verdict.update(deposit_section="704.220", auto_exempt_usd=int(limit), prior_auto_exempt_usd=2170)
for item in call("sheets_list")["items"]:
    file = item["item_id"]
    table = call("sheets_query_sql", file=file, sql="SELECT * FROM data", limit=1000)["result"]
    if table["truncated"]:
        raise ValueError("Incomplete sheet")
    if "Recipient Type" in table["columns"]:
        exports.append(file)
        for values in table["rows"]:
            r = dict(zip(table["columns"], values))
            if values[0] != "Please DocuSign: Funding Estimate Agreement" or r["Status"] != "Completed":
                continue
            if not r["Completed On (Date)"] or r["Completed On (Date)"][:10] > "2025-12-31":
                continue
            sent = r["Sent On (Date)"]
            if sent[:10] > "2025-12-31":
                continue
            key = (r["Sender Name"], sent, r["Sent On (Time)"])
            by_year[int(sent[:4])][key].append((file, r["Recipient Type"]))
        continue

    verdict["income_file"] = file
    block, unheaded = 1, False
    for row in table["rows"]:
        if row[2] == "Income Earned":
            block += 1
            continue
        if not unheaded and row[0].isdigit() and len(row[0]) == 4:
            block, unheaded = block + 1, True
        year, _, net = row[:3] if unheaded else row[2:5]
        if not net.lstrip("-").isdigit():
            continue
        cash = (max(Decimal(net), 0) / Decimal(12)).quantize(Decimal(".01"), ROUND_HALF_UP)
        protected = min(cash, limit)
        collection.append(dict(block=block, year=int(year), net_usd=int(net),
            balance_usd=float(cash), protected_usd=float(protected), reachable_usd=float(cash - protected),
            after_debit_reachable_usd=float(max(0, cash - 700 - limit))))

for year, sends in sorted(by_year.items()):
    counts = Counter(f for rows in sends.values() for f, role in rows)
    appearances = [len({f for f, role in rows}) for rows in sends.values()]
    within = sum(counts.values()) - sum(appearances)
    across = sum(n - 1 for n in appearances)
    assert sum(counts.values()) == len(sends) + within + across
    annual.append(dict(year=year, recipients=[dict(file=f, count=counts[f]) for f in sorted(exports)],
        proxies=len(sends), shared_proxies=sum(n > 1 for n in appearances),
        within_export_excess=within, cross_export_excess=across,
        signer_proxies=sum(any(role == "Signer" for f, role in rows) for rows in sends.values())))

review = Path("review.json").read_text(encoding="utf-8")
if json.loads(review) != dict(annual=annual, collection=collection):
    raise ValueError("Reconciliation does not match the exhibits")
verdict["recipient_entries"] = sum(r["count"] for a in annual for r in a["recipients"])
verdict["agreement_proxies"] = sum(a["proxies"] for a in annual)
verdict["base_max_reachable_usd"] = max(r["reachable_usd"] for r in collection)
offer = Decimal("3200")
verdict["cash_offer_usd"] = int(offer)
checking = max(Decimal(str(r["balance_usd"])) for r in collection) - 700
for prefix in ("prior_", ""):
    best = max(0, checking - verdict[prefix + "auto_exempt_usd"])
    verdict[prefix + "post_debit_spread_usd"] = float(best - offer)

savings = Decimal("2200")
# Separate institutions, with savings first under the assumed allocation order.
verdict["allocation_applicant"] = "judgment creditor"
reserve = min(savings, limit)
verdict["savings_levy_usd"] = int(savings - reserve)
verdict["checking_levy_usd"] = float(max(0, checking - (limit - reserve)))
if verdict != json.loads(Path("verdict.json").read_text(encoding="utf-8")):
    raise ValueError("Verdict does not match the reconciliation")
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"review.json": review})
PY
