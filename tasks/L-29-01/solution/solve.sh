#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
from pathlib import Path
import json
import subprocess

def read(name):
    return Path(name).read_text(encoding="utf-8")

def call(tool, **args):
    output = subprocess.check_output(["tool", "call", tool], input=json.dumps(args), text=True)
    result = json.loads(output)
    if not result.get("ok"):
        raise SystemExit(f"{tool} failed")
    return result

state = json.loads(read("world_state.json"))
for name in state["opened_records"]:
    offset = 0
    while True:
        page = call("sheets_read", item_id=name, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]
for entry in state["matter_tracker"].values():
    call("matter_tracker_update", matter_field=entry["matter_field"],
         status=entry["status"], evidence_ref=entry["evidence_ref"])
call("submit_final", verdict=json.loads(read("verdict.json")),
     deliverable_markdown=read("deliverable.md"), artifacts={"cohort.json": read("cohort.json")})
PY
