#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **args):
    text = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(text)
    if not result.get("ok"):
        raise SystemExit(f"{name} failed")
    return result

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
memo = Path("deliverable.md").read_text(encoding="utf-8")
plan = Path("exam_plan.csv").read_text(encoding="utf-8")
for source in sorted({c["file"] for c in verdict["citations"]}):
    offset = 0
    while True:
        page = call("documents_read", item_id=source, offset=offset, limit=50)
        if not page["truncated"]:
            break
        offset += page["returned"]

invoice = next(c for c in verdict["citations"] if c["claim_key"] == "invoice")
call("matter_tracker_update", matter_field="INV-23366", status=verdict["balance_usd"],
     evidence_ref=invoice["file"] + "@" + invoice["locator"])
call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts={"exam_plan.csv": plan})
PY
