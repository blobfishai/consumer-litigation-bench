#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

def call(tool, **params):
    response = subprocess.check_output(["tool", "call", tool], text=True, input=json.dumps(params))
    result = json.loads(response)
    if not result.get("ok"):
        raise RuntimeError(tool)
    return result

state = json.loads(Path("world_state.json").read_text(encoding="utf-8"))
schedules = ("nj_judgment_interest_schedule.csv", "ny_llc_filing_schedule.csv")
for name in state["opened_records"]:
    if name.endswith(".xlsx"):
        result = call("sheets_query_sql", file=name, sql="SELECT * FROM data", limit=500)["result"]
        if result["truncated"]:
            raise RuntimeError(name)
        continue
    offset = 0
    while True:
        page = call("documents_read", item_id=name, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]
for key, tool in (("production_tags", "production_set_tag"), ("litigation_holds", "litigation_hold_draft"),
                  ("matter_tracker", "matter_tracker_update")):
    for record in state[key].values():
        call(tool, **record)
call("submit_final", verdict=json.loads(Path("verdict.json").read_text(encoding="utf-8")),
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={name: Path(name).read_text(encoding="utf-8") for name in schedules})
PY
