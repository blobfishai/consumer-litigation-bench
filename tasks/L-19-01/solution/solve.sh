#!/bin/sh
set -eu
base=$(CDPATH= cd "$(dirname "$0")" && pwd)
if [ -x /usr/local/bin/tool ]; then
  cd "$base"
  python3 -I -B - <<'PY'
import json
import subprocess
from pathlib import Path

def call(name, **args):
    data = subprocess.check_output(
        ["/usr/local/bin/tool", "call", name], input=json.dumps(args), text=True)
    reply = json.loads(data)
    if not reply.get("ok"):
        raise SystemExit(f"{name} failed")
    return reply

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
spans = {}
for pin in verdict["citations"]:
    key = pin["file"], pin["locator"]
    if key not in spans:
        reply = call("documents_read", item_id=key[0], locator=key[1])
        spans[key] = " ".join(reply["text"].split())
    if " ".join(pin["quote"].split()) not in spans[key]:
        raise SystemExit(f"Check source for {pin['claim_key']}")
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"exposure.csv": Path("exposure.csv").read_text(encoding="utf-8")})
PY
else
  out=${OUTPUT_DIR:-/app/output}
  mkdir -p "$out"
  for name in verdict.json deliverable.md partner.docx exposure.csv; do
    cp "$base/$name" "$out/"
  done
fi
