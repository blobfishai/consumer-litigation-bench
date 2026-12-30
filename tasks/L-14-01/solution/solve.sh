#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(tool, **arguments):
    output = subprocess.check_output(["tool", "call", tool], text=True, input=json.dumps(arguments))
    result = json.loads(output)
    if not result.get("ok"):
        raise RuntimeError(f"{tool} failed: {result.get('error')}")
    return result


state = json.loads(Path("world_state.json").read_text(encoding="utf-8"))
for filename in state["opened_records"]:
    page = call("documents_read", item_id=filename, limit=50)
    while page["truncated"]:
        offset = page["offset"] + page["returned"]
        page = call("documents_read", item_id=filename, offset=offset, limit=50)
for section, tool in (("litigation_holds", "litigation_hold_draft"),
                      ("production_tags", "production_set_tag"),
                      ("matter_tracker", "matter_tracker_update")):
    for record in state[section].values():
        call(tool, **record)

call("submit_final", verdict=json.loads(Path("verdict.json").read_text(encoding="utf-8")),
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={name: Path(name).read_text(encoding="utf-8")
                for name in ("edny_rogs.csv", "media_audit.csv")})
PY
