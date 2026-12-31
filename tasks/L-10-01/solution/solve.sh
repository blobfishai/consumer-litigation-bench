#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **args):
    result = json.loads(subprocess.check_output(
        ["/usr/local/bin/tool", "call", name], text=True, input=json.dumps(args)))
    if result.get("ok") is not True:
        raise RuntimeError(name)
    return result

state = json.loads(Path("world_state.json").read_text())
for name in state["opened_records"]:
    offset = 0
    while True:
        page = call("documents_read", item_id=name, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]
for entry in state["matter_tracker"].values():
    call("matter_tracker_update", **{k: entry[k] for k in ("matter_field", "status", "evidence_ref")})
call("submit_final", verdict=json.loads(Path("verdict.json").read_text()),
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={f: Path(f).read_text() for f in ("evidence.json", "filing.csv")})
PY
