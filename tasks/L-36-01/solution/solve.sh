#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I -B - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **args):
    out = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    reply = json.loads(out)
    if not reply.get("ok"):
        raise RuntimeError((name, reply.get("error")))
    return reply


verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
review = Path("review.json").read_text(encoding="utf-8")
for row in json.loads(review)["exhibits"]:
    name = row["file"]
    reader = "sheets_read" if name.endswith(".xlsx") else "documents_read"
    offset = 0
    while True:
        result = call(reader, item_id=name, offset=offset, limit=50)
        if not result["truncated"]:
            break
        offset += result["returned"]
for name in verdict["buyer_review_files"]:
    call("production_set_tag", item_id=name, responsiveness="INTERNAL_REVIEW",
         bates_group="BUYER", objection_codes=[])
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"review.json": review})
PY
