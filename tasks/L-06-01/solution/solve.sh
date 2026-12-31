#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import csv
import io
import json
import re
import subprocess
from pathlib import Path


def call(tool, **payload):
    raw = subprocess.check_output(["tool", "call", tool], input=json.dumps(payload), text=True)
    reply = json.loads(raw)
    if not reply.get("ok"):
        raise SystemExit(f"{tool} failed: {reply.get('error')}")
    return reply


# Use declarations from the decoded bodies, including the full quote for a partial shard.
segment = 400_000_000
ranges = []
for item in call("mail_list")["items"]:
    name = item["item_id"]
    text = call("mail_read", item_id=name, locator="body")["text"]
    declaration = re.search(r"\[PST Disjoint Byte Shard ([0-9,]+)\.\.([0-9,]+)\]", text)
    if not declaration:
        raise SystemExit(f"No declaration in {name}")
    first, last = (int(s.replace(",", "")) for s in declaration.groups())
    if first < segment and last >= 0:
        ranges.append((first, min(last, segment - 1), name, declaration[0]))
ranges.sort()
scope = [r[2] for r in ranges]

# In this record every successive right endpoint advances.
rows = []
for (_, end, left, _), (start, stop, right, _) in zip(ranges, ranges[1:]):
    if stop <= end:
        raise SystemExit("Unexpected nested declaration")
    if start > end + 1:
        rows.append((left, right, "gap", end + 1, start - 1))
    elif start <= end:
        rows.append((left, right, "overlap", start, end))


def size(row):
    return row[4] - row[3] + 1


# Ariz. R. Civ. P. 26.2(f)(1) and 36(a)(3), Order R-17-0010, effective July 1, 2018.
# Both defendants draw on the same limits. A separate genuineness request uses one RFA.
def allocation(cap, prior, demand):
    available = cap - prior
    return dict(cap=cap, available=available, demand=demand, defer=max(0, demand - available))


gaps = sorted((r for r in rows if r[2] == "gap"), key=size, reverse=True)
rfa = allocation(cap=10, prior=3 + 1, demand=len(scope))
rfp = allocation(cap=5, prior=1 + 1, demand=len(gaps))
targets = gaps[:rfp["available"]]
neighbors = {name for row in targets for name in row[:2]}
admissions = sorted(scope, key=lambda name: name not in neighbors)[:rfa["available"]]
verdict = dict(
    in_scope_ids=scope, rfa=rfa, rfp=rfp, rfa_now_ids=admissions,
    loss_proven=False, missing_message_count=None,
    byte_totals=dict(gap=sum(map(size, gaps)), overlap=sum(size(r) for r in rows if r[2] == "overlap"),
                     requested_now=sum(map(size, targets))),
    brief=dict(rfas_now=len(admissions), rfps_now=len(targets)),
    citations=[dict(claim_key="shard:" + name, file=name, locator="body", quote=quote)
               for _, _, name, quote in ranges],
)
schedule = io.StringIO()
writer = csv.writer(schedule, lineterminator="\n")
writer.writerow(["left_id", "right_id", "kind", "first_byte", "last_byte", "rfp_now"])
for row in rows:
    writer.writerow([*row, str(row in targets).lower()])

for name in admissions:
    call("production_set_tag", item_id=name, responsiveness="RESPONSIVE",
         bates_group="RFA_NOW", objection_codes=[])
call("submit_final", verdict=verdict,
     deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
     artifacts={"exceptions.csv": schedule.getvalue()})
PY
