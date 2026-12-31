#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **args):
    response = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(response)
    if not result.get("ok"):
        raise SystemExit(f"{name} failed: {result.get('error')}")
    return result

verdict = json.loads(Path("verdict.json").read_text())
for cite in verdict["citations"]:
    row = call("sheets_read", item_id=cite["file"], locator=cite["locator"])
    if cite["quote"] not in row["text"]:
        raise SystemExit("Source excerpt does not match the cited record")
for item in json.loads(Path("world_state.json").read_text())["matter_tracker"].values():
    call("matter_tracker_update", **{k: item[k] for k in ("matter_field", "status", "evidence_ref")})
call("submit_final", verdict=verdict, deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={"support.csv": Path("support.csv").read_text()})
PY
