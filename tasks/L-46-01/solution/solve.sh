#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
from pathlib import Path
from subprocess import check_output


def invoke(method, **fields):
    data = check_output(["tool", "call", method], input=json.dumps(fields), text=True)
    result = json.loads(data)
    if not result.get("ok"):
        raise RuntimeError((method, result.get("error")))
    return result


state = json.loads(Path("world_state.json").read_text())
verdict = json.loads(Path("verdict.json").read_text())
for name in state["opened_records"]:
    read = "sheets_read" if name.endswith((".xlsx", ".csv")) else "documents_read"
    spans = {}
    while True:
        page = invoke(read, item_id=name, offset=len(spans), limit=50)
        spans.update(page["spans"])
        # The annual detail precedes thousands of unrelated payroll cells.
        if not page["truncated"] or "sheet:Detail4!L3" in spans:
            break
    for citation in verdict["citations"]:
        if citation["file"] != name:
            continue
        loc = citation["locator"]
        if "!" in loc:
            tab, cells = loc.split("!")
            loc = tab + "!" + cells.split(":")[-1]
        if loc not in spans:
            raise ValueError((name, loc))

for table, action in (("production_tags", "production_set_tag"),
                      ("privilege_log", "privilege_log_upsert"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")):
    for fields in state[table].values():
        invoke(action, **fields)
invoke("submit_final", verdict=verdict,
       deliverable_markdown=Path("deliverable.md").read_text(),
       artifacts={f: Path(f).read_text() for f in ("nj_payoff.csv", "ny_retention.csv")})
PY
