#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
from pathlib import Path
import subprocess


def call(name, **args):
    output = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(output)
    if result.get("ok") is not True:
        raise RuntimeError((name, result.get("error")))


state = json.loads(Path("world_state.json").read_text())
verdict = json.loads(Path("verdict.json").read_text())
for citation in verdict["citations"]:
    name = citation["file"]
    call("sheets_read" if name.endswith(".xlsx") else "documents_read",
         item_id=name, locator=citation["locator"])
for group, action in [("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")]:
    for entry in state[group].values():
        call(action, **entry)
call("submit_final", verdict=verdict, deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={"cohort_schedule.csv": Path("cohort_schedule.csv").read_text()})
PY
