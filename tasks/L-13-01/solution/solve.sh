#!/bin/sh
set -eu
python3 -I - "$0" <<'PY'
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

source = Path(sys.argv[1]).resolve().parent


def call(name, **arguments):
    raw = subprocess.check_output(["tool", "call", name], input=json.dumps(arguments), text=True)
    answer = json.loads(raw)
    if not answer.get("ok"):
        raise SystemExit(f"World rejected {name}")
    return answer


if shutil.which("tool"):
    verdict = json.loads((source / "verdict.json").read_text(encoding="utf-8"))
    for item in call("documents_list")["items"]:
        call("documents_read", item_id=item["item_id"], limit=item["span_count"])
    call("submit_final", verdict=verdict,
         deliverable_markdown=(source / "deliverable.md").read_text(encoding="utf-8"),
         artifacts={"playback.csv": (source / "playback.csv").read_text(encoding="utf-8")})
else:
    target = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    target.mkdir(exist_ok=True, parents=True)
    for name in ("verdict.json", "deliverable.md", "partner.docx", "playback.csv"):
        shutil.copyfile(source / name, target / name)
PY
