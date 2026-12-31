#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import csv
import json
import subprocess
from collections import defaultdict
from pathlib import Path


def call(name, **arguments):
    output = subprocess.check_output(["tool", "call", name], input=json.dumps(arguments), text=True)
    response = json.loads(output)
    if response.get("ok") is not True:
        raise SystemExit(f"{name} failed")
    return response


def sheet(name):
    rows = {}
    while True:
        page = call("sheets_read", item_id=name, offset=len(rows), limit=50)
        if not page["spans"] or rows.keys() & page["spans"].keys():
            raise SystemExit("Unexpected sheet pagination")
        rows.update(page["spans"])
        if not page["truncated"]:
            return rows


verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
audit = Path("commission_audit.csv").read_text(encoding="utf-8")
transcript_ids = set()
for name in ("EX_01_structured.csv", "ccb933d5_EX_01_structured.csv"):
    for raw in sheet(name).values():
        call_id = raw.partition("|")[0].strip()
        if call_id.isdigit():
            transcript_ids.add(call_id)

# The reviewed schedule is in A through D assignment order.
assigned, credited = set(), set()
for summary in csv.DictReader(audit.splitlines()):
    name = summary["doc_id"]
    rows = sheet(name)
    for pin in verdict["citations"]:
        if pin["file"] == name and rows[pin["locator"]].strip() != pin["quote"].strip():
            raise SystemExit("Tracker row differs from the reviewed export")
    labels = [s.strip() for s in rows.pop("row:1").split("|")]
    columns = [labels.index(k) for k in ("SFA Compliance", "SFA Multiple Banks", "JFA Monthly Revenue")]
    readings = defaultdict(list)
    for raw in rows.values():
        cells = [s.strip() for s in raw.split("|")]
        if cells[0] not in assigned:
            readings[cells[0]].append(cells)
    assigned.update(readings)
    totals = dict(candidate=0, excluded=0, reinstated=0, credited=0)
    for key, records in readings.items():
        hits, banks, revenue = (max((int(r[j]) for r in records if r[j]), default=None)
                               for j in columns)
        if (hits or 0) <= 0:
            continue
        totals["candidate"] += 1
        if banks != 0 and (revenue or 0) <= 0:
            totals["excluded"] += 1
            continue
        totals["reinstated"] += int(banks != 0)
        totals["credited"] += 1
        credited.add(key)
    if any(totals[k] != int(summary[k]) for k in totals):
        raise SystemExit("Tracker reconciliation differs from the reviewed schedule")
if len(credited) != verdict["unique_count"]:
    raise SystemExit("Distinct credit count differs from the reviewed total")
if len(transcript_ids - assigned) != verdict["unmatched_transcript_count"]:
    raise SystemExit("Transcript coverage differs from the reviewed exports")
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"commission_audit.csv": audit})
PY
