#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path

def call(tool, args):
    response = subprocess.check_output(["tool", "call", tool], input=json.dumps(args), text=True)
    reply = json.loads(response)
    if not reply.get("ok"):
        raise RuntimeError(f"{tool} failed: {reply.get('error')}")
    return reply

world = json.loads(Path("world_state.json").read_text())
for name in world["opened_records"]:
    method = "sheets_read" if name.endswith(".csv") else "documents_read"
    offset = 0
    while True:
        page = call(method, {"item_id": name, "offset": offset, "limit": 50})
        if not page["truncated"]:
            break
        offset += page["returned"]
for group, method in (("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")):
    for entry in world[group].values():
        call(method, {key: val for key, val in entry.items() if key != "revision"})
call("submit_final", {
    "verdict": json.loads(Path("verdict.json").read_text()),
    "deliverable_markdown": Path("deliverable.md").read_text(),
    "artifacts": {name: Path(name).read_text(encoding="utf-8") for name in
                  ("ca_affiliate_schedule.csv", "il_suta_schedule.csv")},
})
PY
