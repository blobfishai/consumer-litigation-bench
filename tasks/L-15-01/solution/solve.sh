#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, args):
    response = json.loads(subprocess.check_output(
        ["tool", "call", name], input=json.dumps(args), text=True))
    if not response.get("ok"):
        raise SystemExit(f"{name} failed")
    return response


def read(name):
    return Path(name).read_text(encoding="utf-8")


state = json.loads(read("world_state.json"))
for filename in state["opened_records"]:
    call("documents_read", {"item_id": filename, "limit": 50})
for entry in state["production_tags"].values():
    call("production_set_tag", {k: v for k, v in entry.items() if k != "revision"})
call("submit_final", {
    "verdict": json.loads(read("verdict.json")),
    "deliverable_markdown": read("deliverable.md"),
    "artifacts": {"evidence.json": read("evidence.json")},
})
PY
