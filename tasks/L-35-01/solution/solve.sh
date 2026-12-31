#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
from pathlib import Path
from subprocess import check_output

def read(name):
    return Path(name).read_text(encoding="utf-8")

def call(name, **args):
    data = check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(data)
    if not result.get("ok"):
        raise RuntimeError((name, result.get("error")))
    return result

state = json.loads(read("world_state.json"))
verdict = json.loads(read("verdict.json"))
schedule = "pa_invoice_audit.csv"
artifacts = {schedule: read(schedule)}
memo = read("deliverable.md")

for item in state["opened_records"]:
    method = "mail_read" if item.endswith(".eml") else "documents_read"
    offset = 0
    while True:
        batch = call(method, item_id=item, offset=offset, limit=50)
        if not batch.get("truncated"):
            break
        offset += batch["returned"]

for table, method in [
    ("litigation_holds", "litigation_hold_draft"),
    ("privilege_log", "privilege_log_upsert"),
    ("production_tags", "production_set_tag"),
    ("matter_tracker", "matter_tracker_update"),
]:
    for entry in state[table].values():
        call(method, **entry)

call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts=artifacts)
PY
