#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B -X utf8 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(tool, **values):
    raw = subprocess.check_output(["tool", "call", tool], encoding="utf-8",
                                  input=json.dumps(values, ensure_ascii=False))
    answer = json.loads(raw)
    if not answer.get("ok"):
        raise RuntimeError(f"{tool} failed")


state = json.loads(Path("world_state.json").read_text())
schedule = Path("hosting_reimbursement_and_ca_dnc_schedule.csv")
payload = {
    "verdict": json.loads(Path("verdict.json").read_text()),
    "deliverable_markdown": Path("deliverable.md").read_text(),
    "artifacts": {schedule.name: schedule.read_text()},
}
opened = state["opened_records"]
if {pin["file"] for pin in payload["verdict"]["citations"]} != set(opened):
    raise ValueError("Check the reference citation inventory before submission")
for item in opened:
    call("mail_read" if item.endswith(".eml") else "documents_read", item_id=item)
for section, tool in (("privilege_log", "privilege_log_upsert"),
                      ("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")):
    for row in state[section].values():
        call(tool, **row)
call("submit_final", **payload)
PY
