#!/bin/bash
# Open the cited spans, calendar the filing deadline and submit once.
set -euo pipefail
python3 -I - <<'PY'
import json
import shutil
import subprocess
import urllib.request
from pathlib import Path

sol = Path("/solution")
verdict = json.loads((sol / "verdict.json").read_text(encoding="utf-8"))
memo = (sol / "deliverable.md").read_text(encoding="utf-8")
schedule = (sol / "discovery.json").read_text(encoding="utf-8")


def world_up():
    try:
        with urllib.request.urlopen("http://127.0.0.1:8972/health", timeout=2) as reply:
            return reply.status == 200
    except OSError:
        return False


def call(name, arguments):
    out = subprocess.check_output(
        ["/usr/local/bin/tool", "call", name], input=json.dumps(arguments, ensure_ascii=False), text=True
    )
    return json.loads(out)


if world_up():
    roster = next(c for c in verdict["citations"] if c["claim_key"] == "corporate_roster")
    caption = call("documents_read", {"item_id": roster["file"], "locator": "table:1:row:1"})
    assert caption.get("ok") and all(
        r["caption_state"] in caption["text"] for r in verdict["ownership_filings"]
    ), "caption check failed"
    for cit in verdict["citations"]:
        reply = call("documents_read", {"item_id": cit["file"], "locator": cit["locator"]})
        assert reply.get("ok") is True, f"could not open {cit['file']}"
    reply = call("matter_tracker_update", {
        "matter_field": "ownership_filing_deadline",
        "status": min(r["due_date"] for r in verdict["ownership_filings"]),
        "evidence_ref": roster["file"] + "@" + roster["locator"],
    })
    assert reply.get("ok") is True, "filing calendar update failed"
    reply = call(
        "submit_final",
        {"verdict": verdict, "deliverable_markdown": memo, "artifacts": {"discovery.json": schedule}},
    )
    assert reply.get("ok") is True, f"submit_final failed: {reply.get('error')}"
else:
    out_dir = Path("/app/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ("verdict.json", "discovery.json", "deliverable.md", "partner.docx", "world_state.json"):
        shutil.copy2(sol / name, out_dir / name)
PY
