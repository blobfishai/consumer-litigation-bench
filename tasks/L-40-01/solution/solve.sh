#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **arguments):
    reply = json.loads(subprocess.check_output(
        ["tool", "call", name], input=json.dumps(arguments), text=True))
    if not reply.get("ok"):
        raise SystemExit(f"{name} failed: {reply.get('error')}")
    return reply


state = json.loads(Path("world_state.json").read_text(encoding="utf-8"))
verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
memo = Path("deliverable.md").read_text(encoding="utf-8")
schedules = ("partner_reconciliation_schedule.csv", "co_exempt_classification_schedule.csv",
             "ny_esign_instrument_schedule.csv")
artifacts = {name: Path(name).read_text(encoding="utf-8") for name in schedules}
for item in state["opened_records"]:
    offset = 0
    while True:
        response = call("sheets_read" if item.endswith(".xlsx") else "documents_read",
                        item_id=item, offset=offset, limit=50)
        if not response["truncated"]:
            break
        if not response["returned"]:
            raise SystemExit(f"No progress reading {item}")
        offset += response["returned"]
for section, tool in [("production_tags", "production_set_tag"),
                      ("matter_tracker", "matter_tracker_update"),
                      ("litigation_holds", "litigation_hold_draft")]:
    for entry in state[section].values():
        call(tool, **entry)
receipt = call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts=artifacts)
if set(receipt["submitted_artifacts"]) != set(schedules):
    raise SystemExit("Incomplete schedule submission")
PY
