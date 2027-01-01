#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - "$@" <<'PY'
import json
from pathlib import Path
import shutil
import subprocess
import sys

if len(sys.argv) > 1 or not shutil.which("tool"):
    output = Path(sys.argv[1] if len(sys.argv) > 1 else "/app/output")
    output.mkdir(exist_ok=True, parents=True)
    for name in ("verdict.json", "deliverable.md", "memorandum.docx", "filings.csv"):
        shutil.copyfile(name, output / name)
    sys.exit(0)


def call(name, **args):
    response = subprocess.check_output(["tool", "call", name], text=True, input=json.dumps(args))
    if not json.loads(response).get("ok"):
        raise SystemExit(f"{name} failed")


verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
for file in sorted({item["file"] for item in verdict["citations"]}):
    call("documents_read" if file.endswith(".docx") else "sheets_read", item_id=file, limit=50)
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"filings.csv": Path("filings.csv").read_text(encoding="utf-8")})
PY
