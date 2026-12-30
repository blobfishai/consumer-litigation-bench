#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
from pathlib import Path
from subprocess import check_output


def call(tool, **args):
    reply = json.loads(check_output(["tool", "call", tool], text=True, input=json.dumps(args)))
    if not reply.get("ok"):
        raise RuntimeError(f"{tool} failed with {reply.get('error')}")
    return reply


state = json.loads(Path("world_state.json").read_text())
for file in state["opened_records"]:
    reader = "documents_read" if file.endswith(".docx") else "sheets_read"
    start = 0
    while True:
        page = call(reader, item_id=file, offset=start, limit=50)
        if not page["truncated"]:
            break
        start += page["returned"]
for table, tool in (("litigation_holds", "litigation_hold_draft"),
                    ("production_tags", "production_set_tag"),
                    ("matter_tracker", "matter_tracker_update")):
    for entry in state[table].values():
        call(tool, **entry)
call("submit_final", verdict=json.loads(Path("verdict.json").read_text()),
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={p.name: p.read_text() for p in Path(".").glob("*.csv")})
PY
