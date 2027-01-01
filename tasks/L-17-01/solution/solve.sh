#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(tool, **args):
    out = subprocess.check_output(["tool", "call", tool], input=json.dumps(args), text=True)
    data = json.loads(out)
    if not data.get("ok"):
        raise RuntimeError(f"{tool} failed")


def read(name):
    return Path(name).read_text(encoding="utf-8")


state = json.loads(read("world_state.json"))
verdict = json.loads(read("verdict.json"))
memo = read("deliverable.md")
files = ("media_audit_reconciliation.csv", "compliance_exposure_schedule.json")
artifacts = {name: read(name) for name in files}

for name in state["opened_records"]:
    call("documents_read", item_id=name)
for section, tool in (("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")):
    for entry in state[section].values():
        call(tool, **entry)
call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts=artifacts)
PY
