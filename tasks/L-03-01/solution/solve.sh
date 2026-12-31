#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **args):
    response = subprocess.check_output(
        ["tool", "call", name], input=json.dumps(args), text=True)
    data = json.loads(response)
    if not data.get("ok"):
        raise RuntimeError(f"{name} failed: {data.get('error', 'unknown')}")
    return data


verdict = json.loads(Path("verdict.json").read_text())
state = json.loads(Path("world-state.json").read_text())
for pin in verdict["citations"]:
    file = pin["file"]
    tool = {".csv": "sheets_read", ".xlsx": "sheets_read", ".eml": "mail_read"}.get(
        Path(file).suffix, "documents_read")
    source = call(tool, item_id=file, locator=pin["locator"])
    if " ".join(pin["quote"].split()) not in " ".join(source["text"].split()):
        raise RuntimeError(f"Source changed for {pin['claim_key']}")
for section, tool in [("production_tags", "production_set_tag"),
                      ("litigation_holds", "litigation_hold_draft"),
                      ("matter_tracker", "matter_tracker_update")]:
    for row in state[section].values():
        call(tool, **row)
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={name: Path(name).read_text() for name in ("rog_scope.csv", "ny_retention.csv")})
PY
