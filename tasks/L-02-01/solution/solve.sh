#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I -B - <<'PY'
import json
import subprocess
from pathlib import Path


def call(tool, **payload):
    raw = subprocess.check_output(["tool", "call", tool], input=json.dumps(payload), text=True)
    result = json.loads(raw)
    if not result.get("ok"):
        raise RuntimeError((tool, result.get("error")))
    return result


state = json.loads(Path("world_state.json").read_text())
verdict = json.loads(Path("verdict.json").read_text())
for name in state["production_tags"]:
    reader = {".eml": "mail_read", ".xlsx": "sheets_read"}.get(Path(name).suffix, "documents_read")
    call(reader, item_id=name, limit=50)
for pin in verdict["citations"]:
    reader = "mail_read" if pin["file"].endswith(".eml") else "documents_read"
    span = call(reader, item_id=pin["file"], locator=pin["locator"])["text"]
    assert pin["quote"] in " ".join(span.split())
for key, tool in [("production_tags", "production_set_tag"), ("privilege_log", "privilege_log_upsert")]:
    for entry in state[key].values():
        call(tool, **{k: v for k, v in entry.items() if k != "revision"})
call("submit_final", verdict=verdict, deliverable_markdown=Path("deliverable.md").read_text(),
     artifacts={"appearances.csv": Path("appearances.csv").read_text()})
PY
