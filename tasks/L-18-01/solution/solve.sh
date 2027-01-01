#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

def call(tool, **args):
    result = json.loads(subprocess.check_output(
        ["tool", "call", tool], input=json.dumps(args), text=True))
    if not result.get("ok"):
        raise SystemExit(f"{tool} failed: {result.get('error')}")
    return result

def read(file):
    return Path(file).read_text(encoding="utf-8")

info = call("world_info")
if (info["task_id"], info["as_of_date"]) != ("L-18-01", "2026-02-20"):
    raise SystemExit("Unexpected matter or assessment date")
state = json.loads(read("world_state.json"))
items = {row["item_id"] for row in call("documents_list")["items"]}
if set(state["opened_records"]) != items:
    raise SystemExit("Check the exhibit list before submitting")
for name in sorted(items):
    offset = 0
    while True:
        page = call("documents_read", item_id=name, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]
for entry in state["production_tags"].values():
    call("production_set_tag", **entry)
call("submit_final", verdict=json.loads(read("verdict.json")),
     deliverable_markdown=read("deliverable.md"), artifacts={"orders.csv": read("orders.csv")})
PY
