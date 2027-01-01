#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I -B - <<'PY'
import json
from pathlib import Path
from subprocess import check_output

def call(tool, **args):
    data = check_output(["tool", "call", tool], text=True, input=json.dumps(args))
    reply = json.loads(data)
    if not reply.get("ok"):
        raise SystemExit(reply.get("error", tool))
    return reply

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
for row in verdict["brief_exhibits"]:
    name = row["file"]
    reader = "sheets_read" if name.endswith(".xlsx") else "documents_read"
    page = call(reader, item_id=name, limit=50)
    while page["truncated"]:
        offset = page["offset"] + page["returned"]
        page = call(reader, item_id=name, offset=offset, limit=50)
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"activity.csv": Path("activity.csv").read_text(encoding="utf-8")})
PY
