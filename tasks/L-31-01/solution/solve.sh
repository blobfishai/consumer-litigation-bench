#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
from pathlib import Path
from subprocess import check_output


def call(name, **arguments):
    raw = check_output(["tool", "call", name], input=json.dumps(arguments), text=True)
    answer = json.loads(raw)
    if not answer.get("ok"):
        raise RuntimeError((name, answer.get("error")))
    return answer


verdict = json.loads(Path("verdict.json").read_text())
state = json.loads(Path("world_state.json").read_text())
for pin in verdict["citations"]:
    file, locator = pin["file"], pin["locator"]
    if file.endswith(".xlsx"):
        # The read API returns individual cells, while a citation may cover their range.
        sheet, area = locator.split("!")
        start, end = area.split(":")
        cells = [sheet + "!" + start[0] + str(i) for i in range(int(start[1:]), int(end[1:])+1)]
        span = " ".join(call("sheets_read", item_id=file, locator=c)["text"] for c in cells)
    else:
        reader = "sheets_read" if file.endswith(".csv") else "documents_read"
        span = call(reader, item_id=file, locator=locator)["text"]
    if pin["quote"] not in " ".join(span.split()):
        raise ValueError(pin["claim_key"])

for group, action in [("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")]:
    for entry in state[group].values():
        call(action, **entry)
call("submit_final", verdict=verdict, deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={p.name: p.read_text() for p in Path(".").glob("*.csv")})
PY
