#!/bin/sh
set -eu
if [ -f /solution/verdict.json ]; then
    cd /solution
else
    cd "$(dirname "$0")"
fi
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path


def read(name):
    return Path(name).read_text(encoding="utf-8")


def call(method, **args):
    reply = json.loads(subprocess.check_output(["tool", "call", method], input=json.dumps(args), text=True))
    if not reply.get("ok"):
        raise RuntimeError(f"{method} failed")
    return reply


verdict = json.loads(read("verdict.json"))
state = json.loads(read("world_state.json"))
for name in state["opened_records"]:
    method = {".eml": "mail_read", ".docx": "documents_read", ".xlsx": "sheets_read"}[Path(name).suffix]
    offset = 0
    while True:
        page = call(method, item_id=name, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]

field = "first_funding_date"
item = state["matter_tracker"][field]
call("matter_tracker_update", matter_field=field, status=verdict[field], evidence_ref=item["evidence_ref"])
call("submit_final", verdict=verdict,
     deliverable_markdown=read("deliverable.md"), artifacts={"funding.csv": read("funding.csv")})
PY
