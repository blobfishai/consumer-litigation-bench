#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json
import os
import shutil
import subprocess
from pathlib import Path

def call(tool, **args):
    raw = subprocess.check_output(["/usr/local/bin/tool", "call", tool],
                                  input=json.dumps(args), text=True)
    reply = json.loads(raw)
    if not reply.get("ok"):
        raise RuntimeError(f"{tool} failed")
    return reply

state = json.loads(Path("world_state.json").read_text())
if Path("/usr/local/bin/tool").is_file():
    call("world_info")
    for item in call("mail_list")["items"]:
        call("mail_read", item_id=item["item_id"])
    for group, tool in (("privilege_log", "privilege_log_upsert"),
                        ("production_tags", "production_set_tag"),
                        ("litigation_holds", "litigation_hold_draft"),
                        ("matter_tracker", "matter_tracker_update")):
        for entry in state[group].values():
            call(tool, **{k: v for k, v in entry.items() if k != "revision"})
    call("submit_final", verdict=json.loads(Path("verdict.json").read_text()),
         deliverable_markdown=Path("deliverable.md").read_text(),
         artifacts={k: Path(k).read_text() for k in state["submitted_artifacts"]})
else:
    out = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    out.mkdir(parents=True, exist_ok=True)
    for name in ("verdict.json", "world_state.json", "deliverable.md",
                 "partner_memo.docx", *state["submitted_artifacts"]):
        shutil.copyfile(name, out / name)
PY
