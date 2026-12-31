#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
from pathlib import Path
from subprocess import check_output


def call(method, **arguments):
    raw = check_output(["tool", "call", method], input=json.dumps(arguments), text=True)
    response = json.loads(raw)
    if not response.get("ok"):
        raise RuntimeError((method, response.get("error")))
    return response


state = json.loads(Path("world_state.json").read_text(encoding="utf-8"))
world = call("world_info")
if world["task_id"] != "L-45-01" or world["as_of_date"] != "2026-02-20":
    raise RuntimeError("Unexpected matter or review date")
for filename in state["opened_records"]:
    method = "sheets_read" if filename.endswith(".xlsx") else "documents_read"
    offset = 0
    while True:
        page = call(method, item_id=filename, offset=offset, limit=50)
        if not page["truncated"]:
            break
        if page["returned"] == 0:
            raise RuntimeError("Incomplete exhibit read")
        offset += page["returned"]

for group, method in (("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")):
    for entry in state[group].values():
        call(method, **{k: v for k, v in entry.items() if k != "revision"})

schedules = ("interrogatory_triage.csv", "producer_retention.csv")
call("submit_final", verdict=json.loads(Path("verdict.json").read_text(encoding="utf-8")),
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={name: Path(name).read_text(encoding="utf-8") for name in schedules})
PY
