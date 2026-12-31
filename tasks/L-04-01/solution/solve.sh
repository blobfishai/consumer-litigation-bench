#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, args):
    raw = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(raw)
    if result.get("ok") is not True:
        raise RuntimeError(f"{name} failed: {result.get('error')}")


def read(name):
    return Path(name).read_text(encoding="utf-8")


state = json.loads(read("world_state.json"))
for item in state["opened_records"]:
    reader = {".eml": "mail_read", ".xlsx": "sheets_read", ".docx": "documents_read"}
    call(reader[Path(item).suffix], {"item_id": item})
for section, action in (
    ("litigation_holds", "litigation_hold_draft"),
    ("privilege_log", "privilege_log_upsert"),
    ("production_tags", "production_set_tag"),
    ("matter_tracker", "matter_tracker_update"),
):
    for entry in state[section].values():
        call(action, entry)

call("submit_final", {
    "verdict": json.loads(read("verdict.json")),
    "deliverable_markdown": read("deliverable.md"),
    "artifacts": {n: read(n) for n in ("edny_rogs.csv", "cfl_reserve.csv")},
})
PY
