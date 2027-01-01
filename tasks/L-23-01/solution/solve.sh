#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(tool, **args):
    response = subprocess.check_output(["tool", "call", tool], input=json.dumps(args), text=True)
    result = json.loads(response)
    if not result.get("ok"):
        raise RuntimeError(result.get("error", tool))
    return result


def read(name):
    return Path(name).read_text(encoding="utf-8")


state = json.loads(read("world_state.json"))
for name in state["opened_records"]:
    offset = 0
    while True:
        page = call("sheets_read", item_id=name, offset=offset, limit=50)
        if not page["returned"]:
            raise RuntimeError("Missing worksheet content")
        if not page["truncated"]:
            break
        offset += page["returned"]

for record in state["production_tags"].values():
    tag = {k: record[k] for k in ("item_id", "responsiveness", "bates_group", "objection_codes")}
    saved = call("production_set_tag", **tag)["entry"]
    if any(saved[k] != value for k, value in tag.items()):
        raise RuntimeError("Production tag was not saved")

receipt = call("submit_final", verdict=json.loads(read("verdict.json")),
               deliverable_markdown=read("deliverable.md"), artifacts={"exhibits.csv": read("exhibits.csv")})
if receipt.get("submitted_artifacts") != ["exhibits.csv"]:
    raise RuntimeError("Missing exhibit schedule")
PY
