#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **data):
    result = subprocess.check_output(["tool", "call", name], input=json.dumps(data), text=True)
    reply = json.loads(result)
    if not reply.get("ok"):
        raise RuntimeError(name)
    return reply


state = json.loads(Path("world_state.json").read_text())
verdict = json.loads(Path("verdict.json").read_text())
payment = next(c for c in verdict["citations"] if c["claim_key"] == "payment")
for item in state["opened_records"]:
    if item == payment["file"]:
        call("mail_read", item_id=item)
        hits = call("mail_search", query=payment["quote"])["hits"]
        if not any(h["item_id"] == item and h["locator"] == "body" for h in hits):
            raise RuntimeError("Unconfirmed payment citation")
        continue
    reader = "sheets_read" if Path(item).suffix == ".xlsx" else "documents_read"
    offset = 0
    while True:
        part = call(reader, item_id=item, offset=offset, limit=50)
        if not part["truncated"]:
            break
        offset += part["returned"]
for field, tool in [("production_tags", "production_set_tag"), ("litigation_holds", "litigation_hold_draft"),
                    ("matter_tracker", "matter_tracker_update")]:
    for record in state[field].values():
        call(tool, **record)
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={name: Path(name).read_text() for name in ("nj_payoffs.csv", "dc_covenants.csv")})
PY
