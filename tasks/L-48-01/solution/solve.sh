#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **args):
    reply = subprocess.run(["/usr/local/bin/tool", "call", name], input=json.dumps(args),
                           text=True, check=True, capture_output=True)
    data = json.loads(reply.stdout)
    if not data.get("ok"):
        raise SystemExit("MCP action failed in " + name)
    return data

state = json.loads(Path("world_state.json").read_text())
for item in state["opened_records"]:
    reader = "sheets_read" if item.endswith(".xlsx") else "documents_read"
    offset = 0
    while True:
        page = call(reader, item_id=item, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]
for table, tool in (("privilege_log", "privilege_log_upsert"), ("production_tags", "production_set_tag"),
                    ("litigation_holds", "litigation_hold_draft"), ("matter_tracker", "matter_tracker_update")):
    for entry in state[table].values():
        call(tool, **entry)
call("submit_final", verdict=json.loads(Path("verdict.json").read_text()),
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={p.name: p.read_text() for p in Path(".").glob("*.csv")})
PY
