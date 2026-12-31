#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import os
from pathlib import Path
import shutil
import subprocess

def call(name, **args):
    reply = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    result = json.loads(reply)
    if not result.get("ok"):
        raise RuntimeError(f"World rejected {name}")
    return result

files = ("hearings.csv", "exceptions.json")
if shutil.which("tool"):
    verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
    for name in sorted({c["file"] for c in verdict["citations"]}):
        reader = "sheets_read" if name.endswith(".xlsx") else "documents_read"
        offset = 0
        while True:
            page = call(reader, item_id=name, offset=offset, limit=50)
            if not page.get("truncated"):
                break
            offset += page["returned"]
    call("submit_final", verdict=verdict,
         deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
         artifacts={n: Path(n).read_text(encoding="utf-8") for n in files})
else:
    dest = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    dest.mkdir(parents=True, exist_ok=True)
    for name in (*files, "verdict.json", "deliverable.md", "partner.docx"):
        shutil.copyfile(name, dest / name)
PY
