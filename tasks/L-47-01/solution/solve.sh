#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

def call(tool, **arguments):
    raw = subprocess.check_output(["tool", "call", tool], input=json.dumps(arguments), text=True)
    result = json.loads(raw)
    if "error" in result or not result.get("ok", True):
        raise RuntimeError(tool + " failed")
    return result

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
schedule = Path("compensation.csv").read_text(encoding="utf-8")
if shutil.which("tool"):
    sources = {row["source"].split("#")[0] for row in csv.DictReader(schedule.splitlines())}
    for name in sorted(sources):
        read = "sheets_read" if name.endswith(".xlsx") else "documents_read"
        offset = 0
        while True:
            page = call(read, item_id=name, offset=offset, limit=50)
            if not page.get("truncated"):
                break
            offset += page["returned"]
    pin = next(c for c in verdict["citations"] if c["claim_key"] == "timing_13")
    field = "presumptive_access_date"
    ref = pin["file"] + "@" + pin["locator"]
    entry = dict(matter_field=field, status=verdict[field], evidence_ref=ref)
    saved = call("matter_tracker_update", **entry)["entry"]
    if any(saved.get(k) != value for k, value in entry.items()):
        raise RuntimeError("Calendar entry was not saved as requested")
    call("submit_final", verdict=verdict, artifacts={"compensation.csv": schedule},
         deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"))
else:
    out = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    out.mkdir(exist_ok=True, parents=True)
    for name in ("verdict.json", "compensation.csv", "deliverable.md", "memorandum.docx"):
        shutil.copyfile(name, out / name)
PY
