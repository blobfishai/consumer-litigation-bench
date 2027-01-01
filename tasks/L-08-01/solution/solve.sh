#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import json
import os
from pathlib import Path
import shutil
import subprocess


def call(name, **kwargs):
    output = subprocess.check_output(["tool", "call", name], input=json.dumps(kwargs), text=True)
    reply = json.loads(output)
    if not reply.get("ok"):
        raise RuntimeError(name + " failed")
    return reply


if shutil.which("tool"):
    verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
    raw = Path("exceptions.json").read_text(encoding="utf-8")
    register = json.loads(raw)
    files = [r["file"] for r in register["referrals"] + register["notices"] + verdict["citations"]]
    for file in sorted(set(files)):
        offset = 0
        while True:
            method = "mail_read" if file.endswith(".eml") else "documents_read"
            page = call(method, item_id=file, offset=offset, limit=50)
            if not page["truncated"]:
                break
            offset += page["returned"]
    verdict["brief_counts"] = {key: len(register[key]) for key in ("referrals", "notices")}
    verdict["counsel_review_files"] = []
    for row in register["referrals"]:
        result = call("production_set_tag", item_id=row["file"], responsiveness="REVIEW",
                      bates_group="INTERNAL", objection_codes=["COUNSEL_REVIEW"])
        verdict["counsel_review_files"].append(result["item_id"])
    memo = Path("deliverable.md").read_text(encoding="utf-8")
    call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts={"exceptions.json": raw})
else:
    target = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    target.mkdir(parents=True, exist_ok=True)
    for name in ("verdict.json", "exceptions.json", "deliverable.md", "memorandum.docx", "world_state.json"):
        shutil.copyfile(name, target / name)
PY
