#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
from pathlib import Path
import subprocess


def call(tool, args):
    raw = subprocess.check_output(["tool", "call", tool], input=json.dumps(args), text=True)
    reply = json.loads(raw)
    if not reply.get("ok"):
        raise RuntimeError(f"Failed {tool} on {args.get('item_id', 'submission')}")
    return reply


def read(name):
    return Path(name).read_text(encoding="utf-8")


state = json.loads(read("world_state.json"))
for name in state["opened_records"]:
    if name == "EX_02_workbook.xlsx":
        for cell in ("C3", "B6", "D6", "B34"):
            call("sheets_read", dict(item_id=name, locator="sheet:Unit Economics!" + cell))
        continue
    reader = "sheets_read" if name.endswith(".xlsx") else "documents_read"
    offset = 0
    while True:
        page = call(reader, dict(item_id=name, offset=offset, limit=50))
        if not page["truncated"]:
            break
        offset += page["returned"]
for tag in state["production_tags"].values():
    call("production_set_tag", tag)
call("submit_final", dict(verdict=json.loads(read("verdict.json")),
                          deliverable_markdown=read("deliverable.md"),
                          artifacts={"assumptions.json": read("assumptions.json")}))
PY
