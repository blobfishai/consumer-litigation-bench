#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **args):
    payload = subprocess.check_output(["tool", "call", name], text=True, input=json.dumps(args))
    result = json.loads(payload)
    if not result.get("ok"):
        raise RuntimeError(name + " failed")
    return result


def read(name):
    return Path(name).read_text(encoding="utf-8")


verdict = json.loads(read("verdict.json"))
references = {}
for pin in verdict["citations"]:
    tool = "sheets_read" if pin["file"].endswith(".xlsx") else "documents_read"
    record = call(tool, item_id=pin["file"], locator=pin["locator"])
    if pin["quote"] not in record["text"]:
        raise ValueError(pin["claim_key"])
    references[pin["claim_key"]] = pin["file"] + "@" + pin["locator"]

for field, claim in (("closing", "conversion"), ("ny_llcta", "parties"), ("il_suta", "salary")):
    call("matter_tracker_update", matter_field=field, status="open", evidence_ref=references[claim])
call("submit_final", verdict=verdict, deliverable_markdown=read("deliverable.md"),
     artifacts={name: read(name) for name in ("ny_llcta_entities.csv", "il_suta_2025.csv")})
PY
