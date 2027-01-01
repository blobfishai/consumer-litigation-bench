#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I -B - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **fields):
    result = json.loads(subprocess.check_output(
        ["tool", "call", name], input=json.dumps(fields), text=True))
    if not result.get("ok"):
        raise RuntimeError(result.get("error", name))
    return result

state = json.loads(Path("world_state.json").read_text())
verdict = json.loads(Path("verdict.json").read_text())

def rows(file, sql):
    return call("sheets_query_sql", file=file, sql=sql)["result"]["rows"]

for doc in state["opened_records"]:
    if doc == "EX_07_workbook.xlsx":
        groups = rows(doc, f"""
            SELECT CAST("Date Applied" AS DATE) + 60 >= DATE '{verdict["amendment_date"]}' AS repriced,
                   count(*), count(*) FILTER (WHERE State = 'CA'),
                   count(*) FILTER (WHERE State = 'CA' AND TRY_CAST("Desired Loan Amount" AS DOUBLE) >= 50000)
            FROM data GROUP BY 1 ORDER BY 1""")
        fees = 0
        losses = []
        for amended, total, ca, large in groups:
            fees += total * verdict["amended_fee_usd" if amended else "original_fee_usd"]
            losses.extend([1180] * large + [65] * (ca-large) if amended else [315] * ca)
        assert fees == verdict["batch_fees_usd"] and len(losses) == verdict["export_count"]
        shortfall = fees - 1501
        cost = 625 if 100 * shortfall >= 5 * fees else 0
        assert cost == verdict["audit_cost_due_usd"] and cost + shortfall == verdict["audit_balance_usd"]
        for edge, rate in (("min", 107), ("max", 799)):
            assert (len(losses) + 4) * rate == verdict[f"private_{edge}_usd"]
            claims = sum(max(rate, loss) for loss in losses) + sum([65, 310, 940, 2050])
            assert claims == verdict[f"claims_{edge}_usd"]
        assert 2663 * len(losses) + 7988 * 4 == verdict["admin_max_usd"]
    elif doc == "EX_08_workbook.xlsx":
        assert rows(doc, 'SELECT sum(CAST(Amount AS BIGINT)) FROM "Entity-03A3 SEP16"') == [[verdict["september_funding_usd"]]]
    else:
        call("mail_read" if doc.endswith(".eml") else "documents_read", item_id=doc, limit=50)
for group, tool in [("litigation_holds", "litigation_hold_draft"), ("matter_tracker", "matter_tracker_update")]:
    for entry in state[group].values():
        call(tool, **{k:v for k,v in entry.items() if k != "revision"})
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={p.name:p.read_text(encoding="utf-8") for p in Path(".").glob("*.csv")})
PY
