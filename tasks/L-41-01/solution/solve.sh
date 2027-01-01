#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import subprocess
from pathlib import Path


def call(name, **args):
    result = json.loads(subprocess.check_output(
        ["tool", "call", name], input=json.dumps(args), text=True
    ))
    if not result.get("ok"):
        raise SystemExit(f"{name} failed")
    return result


for item in call("mail_list")["items"]:
    call("mail_read", item_id=item["item_id"])
call("submit_final",
     verdict=json.loads(Path("verdict.json").read_text(encoding="utf-8")),
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"outstanding.csv": Path("outstanding.csv").read_text(encoding="utf-8")})
PY
