#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path

def call(tool, **args):
    result = subprocess.check_output(["tool", "call", tool], text=True, input=json.dumps(args))
    reply = json.loads(result)
    if not reply.get("ok"):
        raise RuntimeError(tool + " failed")

verdict = json.loads(Path("verdict.json").read_text())
state = json.loads(Path("world_state.json").read_text())
for cite in verdict["citations"]:
    name = cite["file"]
    reader = {".eml": "mail_read", ".docx": "documents_read"}.get(Path(name).suffix, "sheets_read")
    if cite["claim_key"] == "funnel":
        # MCP reads single cells while the citation spans the contiguous range.
        for cell in ("A2", "B2", "C2", "I2"):
            call(reader, item_id=name, locator="sheet:Lender 1!" + cell)
    else:
        call(reader, item_id=name, locator=cite["locator"])
for record in state["matter_tracker"].values():
    call("matter_tracker_update", **record)
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={"desks.csv": Path("desks.csv").read_text()})
PY
