#!/bin/sh
set -eu
cd "$(dirname "$0")"

python3 -I -B - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **args):
    response = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    data = json.loads(response)
    if not data.get("ok"):
        raise RuntimeError(data.get("error", name))
    return data


def read(name):
    return Path(name).read_text(encoding="utf-8")


for item in call("documents_list")["items"]:
    page = call("documents_read", item_id=item["item_id"], limit=20)
    if page["truncated"]:
        raise RuntimeError("Incomplete exhibit")

verdict = json.loads(read("verdict.json"))
trigger = next(c for c in verdict["citations"] if c["claim_key"] == "fee_trigger")
call("matter_tracker_update", matter_field="cost_objections_due",
     status=verdict["file_and_serve_by"], evidence_ref=trigger["file"] + "#" + trigger["locator"])
call("submit_final", verdict=verdict, deliverable_markdown=read("deliverable.md"),
     artifacts={"quotes.csv": read("quotes.csv")})
PY
