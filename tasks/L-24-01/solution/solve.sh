#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import csv
import io
import json
import shutil
import subprocess
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# Use the same MCP dispatcher in memory for a local reference run.
local = None
if not shutil.which("tool"):
    from lab_core.world.dated_world import DatedWorld
    from lab_core.world.mcp_server import LegalWorldMCPServer
    local = LegalWorldMCPServer(DatedWorld.from_config("../environment/world_config.json",
                                                       "../environment/documents"))

def call(name, **args):
    if local:
        out = local.call_tool(name, args)
    else:
        raw = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
        out = json.loads(raw)
    if not out.get("ok"):
        raise RuntimeError(f"{name} failed: {out.get('error')}")
    return out

v = json.loads(Path("verdict.json").read_text())
pages = {}
for item in call("documents_list")["items"]:
    name = item["item_id"]
    pages[name] = call("documents_read", item_id=name, locator="page:1")["text"]
ledger, = [x["item_id"] for x in call("sheets_list")["items"]]
balance, = [p for p in pages if "As of December 31, 2022" in pages[p]]
income, = [p for p in pages if "Profit & Loss" in pages[p] and "December 2022" in pages[p]]
flows, = [p for p in pages if "Statement of Cash Flows" in pages[p] and "December 2022" in pages[p]]

# 8th Cir. R. 47C(a) and Fed. R. App. P. 25(c), 26(a), (c).
service = datetime.strptime(pages[balance].splitlines()[2], "%m/%d/%y").date()
due = service + timedelta(days=7)
assert due.weekday() == 3  # A Thursday, no holiday or closure.
v.update(service_date=service.isoformat(), objection_days=7, service_days_added=0, deadline=due.isoformat())

def figure(file, label):
    line, = [x for x in pages[file].splitlines() if x.startswith(label + " ")]
    return Decimal(line.split()[-1].replace(",", ""))

def fee(amount):
    return (amount * Decimal("0.08")).quantize(Decimal("0.01"), ROUND_HALF_UP)

query = """SELECT left(DateString, 7) AS month, count(*),
  sum(cast(Total AS DECIMAL(18,2))), sum(cast(AmountPaid AS DECIMAL(18,2))),
  sum(cast(AmountCredited AS DECIMAL(18,2))) FROM data
  WHERE Type = 'ACCREC' AND year(cast(DateString AS TIMESTAMP)) = 2022
  AND year(try_cast(FullyPaidOnDate AS TIMESTAMP)) = 2022 GROUP BY 1 ORDER BY 1"""
data = call("sheets_query_sql", file=ledger, sql=query)["result"]
assert not data["truncated"]
buf = io.StringIO()
writer = csv.writer(buf, lineterminator="\n")
writer.writerow(["month", "count", "face", "paid", "credited"])
cash = Decimal(0)
count = 0
for month, n, face, paid, credited in data["rows"]:
    assert Decimal(face) == Decimal(paid) + Decimal(credited)
    count += n
    cash += Decimal(paid)
    writer.writerow([month, n, face, paid, credited])
v.update(eligible_count=count, cash_recovery=float(cash), allowed_fee=float(fee(cash)))
bases = {"net_income": figure(income, "Net Income"),
         "operating_cash_flow": figure(flows, "Net cash provided by Operating Activities")}
assert bases["net_income"] == figure(balance, "Net Income") == figure(flows, "Net Income")
for key, base in bases.items():
    v["proposed_base"][key] = float(base)
    v["proposed_fee"][key] = float(fee(base))
    v["disputed_excess"][key] = float(fee(base) - fee(cash))

for pin in v["citations"]:
    file = pin["file"]
    text = (call("sheets_read", item_id=file, locator=pin["locator"])["text"]
            if file == ledger else pages[file])
    assert pin["quote"] in " ".join(text.split())
assert v == json.loads(Path("verdict.json").read_text())
assert buf.getvalue() == Path("collections.csv").read_text()
for name in (ledger, balance, income, flows):
    call("production_set_tag", item_id=name, responsiveness="RESPONSIVE",
         bates_group="FUND", objection_codes=[])
print(call("submit_final", verdict=v, deliverable_markdown=Path("deliverable.md").read_text(),
           artifacts={"collections.csv": buf.getvalue()}))
PY
