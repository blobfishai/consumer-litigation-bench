#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import csv
import json
import subprocess
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path


def call(name, **arguments):
    output = subprocess.check_output(["tool", "call", name], text=True,
                                     input=json.dumps(arguments))
    response = json.loads(output)
    if not response.get("ok"):
        raise RuntimeError(f"{name} failed: {response.get('error')}")
    return response


verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
book = defaultdict(dict)
for citation in verdict["citations"]:
    name = citation["file"]
    reader = "sheets_read" if name.endswith(".xlsx") else "documents_read"
    offset, spans = 0, {}
    while True:
        page = call(reader, item_id=name, offset=offset, limit=50)
        spans.update(page["spans"])
        if not page.get("truncated"):
            break
        offset += page["returned"]
    source = spans[citation["locator"]]
    assert " ".join(citation["quote"].split()) in " ".join(source.split())
    if reader == "sheets_read":
        for locator, content in spans.items():
            sheet, _, cell = locator.partition("!")
            if cell:
                col = cell.rstrip("0123456789")
                book[sheet, cell[len(col):]][col] = content

# Reconcile the saved schedule against every statement month in the live workbook.
claims = Path("claims.csv").read_text(encoding="utf-8")
labels = {"Consulting Fee", "Application Fee", "Conditions Handling Fee",
          "Early Termination Fee", "Same Day Funding Fee"}
rows = {}
for cells in book.values():
    for col, label in cells.items():
        code, _, description = label.partition(" · ")
        if description in labels:
            months = [v for k, v in cells.items() if k != col]
            assert code not in rows and len(months) == 11
            rows[code] = sum(map(Decimal, months))
assert len(rows) == len(labels)
limit = Decimal(verdict["threshold_usd"])
eligible = {code for code, amount in rows.items() if amount >= limit or verdict["declaratory_exempt"]}
assert eligible == set(verdict["assignment_account_codes"])
for item in csv.DictReader(claims.splitlines()):
    code = item["account_code"]
    revenue = rows.pop(code)
    assert revenue == Decimal(item["period_revenue_usd"])
    assert revenue - limit == Decimal(item["threshold_margin_usd"])
    assert item["ordinary_assignment_eligible"] == str(code in eligible).lower()
assert not rows

deadline = date(2026, 3, 2) + timedelta(days=verdict["assignment_window_days"])
while deadline.weekday() >= 5:
    deadline += timedelta(days=1)
assert verdict["assignment_deadline"] == deadline.isoformat()

reply = next(c for c in verdict["citations"] if c["claim_key"] == "service_reply")
field = "reply_survives_hearsay_objection"
call("matter_tracker_update", matter_field=field, status=str(verdict[field]).lower(),
     evidence_ref=reply["file"] + "#" + reply["locator"])
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"claims.csv": claims})
PY
