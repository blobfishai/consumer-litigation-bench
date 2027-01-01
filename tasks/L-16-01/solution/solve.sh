#!/bin/sh
set -eu
python3 - "$(dirname "$0")" <<'PY'
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path


def call(name, **args):
    payload = subprocess.check_output(["tool", "call", name], input=json.dumps(args), text=True)
    reply = json.loads(payload)
    if not reply.get("ok"):
        raise RuntimeError(reply.get("error", name))
    return reply


def render(v, cases, files):
    dates = {r["audit_id"]: r["replay_date"] for r in cases["levies"]}
    stale = ", ".join(r["replay_date"] for r in cases["levies"] if r["fresh"] is False)
    missing = sum(day is None for day in dates.values())
    rows = []
    for pair in sorted(cases["repeats"], key=lambda r: dates[r["service_id"]]):
        a, b = pair["service_id"], pair["termination_id"]
        ends = {a: date.fromisoformat(dates[a]) + timedelta(days=v["service_days"]),
                b: date.fromisoformat(dates[b]) + timedelta(days=v["termination_days"])}
        labels = {a: "Service", b: "Termination"}
        control = " and ".join(labels[k] for k in (a, b) if k in pair["controls"])
        last = ends[pair["controls"][0]]
        rows.append(f"| {dates[a]} | {dates[b]} | {control} | {last} | {pair['first_open']} |")
    reviews = "\n".join(rows)
    decision = "Authorize release." if v["release"] else "Withhold release."
    acts = {"verified": "debtor address verification", "served": "service on the employer",
            "terminated": "court termination of the prior order"}
    absent = [label for key, label in acts.items() if not v[key]]
    missing_acts = ", ".join(absent[:-1]) + " or " + absent[-1] if len(absent) > 1 else "".join(absent)
    proof = f"The exhibits do not establish {missing_acts}." if absent else ""
    risk = ("Escalate the evidence of intentional bypass." if v["evasion"] else
            "No exhibit establishes that sales staff knowingly bypassed safeguards or told others to do so.")
    products = []
    if v["business"]:
        products.append("business funding")
    if v["personal_offer"]:
        products.append("an alternative personal loan")
    return f"""# Calendar

| Event | Duration |
| --- | --- |
| Lookback | {v['months']} months |
| Service | {v['service_days']} days |
| Termination | {v['termination_days']} days |

For the February 20, 2026 instructions, California Code of Civil Procedure § 684.130(b) requires the creditor to give the levying officer a declaration describing the dates and methods of diligent address verification. The earliest qualifying date is {v['cutoff']}, inclusive. Of the {len(dates)-missing} modeled verifications, {v['current_count']} qualify. Only {stale} falls outside the window. The first two recordings are one second apart and receive dates on opposite sides of the eligibility boundary. The {missing} undated files supply no test dates.

Under § 706.105(h), the later period controls reapplication against the same employer for this debtor. Count from the day after each event. The second review moves past a Saturday. In the third case both periods end on Sunday and the court closes Monday for Labor Day. Confirm the full restriction has expired before filing, even when the review flag falls on the last counted day.

| Service date | Court termination | Controlling event | Last counted day | Review |
| --- | --- | --- | --- | --- |
{reviews}

# Evidence

{decision} {proof} {risk}

{files[v['home'][0]]} directs staff to open a home address field during notarization. That instruction leaves the verification date and method unknown. EX_01_document.docx covers calendar invitations and sharing. The script in {files[v['notice'][0]]} includes a recording disclosure and pitches {" and ".join(products)}. It proves neither the purpose of a particular judgment debt nor what a salesperson said.

The audits identify {len(v['dated_video'])} dated videos. Preserve all {len(dates)} tagged originals separately, including the near-simultaneous audio and video. Obtain hashes, provenance, complete recordings and time-aligned transcripts before assessing what staff said. Request the underlying judgment, verification records and signed declaration, employer service return and court termination order before reconsidering release.
"""


files = {}
for item in call("documents_list")["items"]:
    name = item["item_id"]
    files[item["sha256"]] = name
    response = call("documents_read", item_id=name, limit=50)
    while response["truncated"]:
        offset = response["offset"] + response["returned"]
        response = call("documents_read", item_id=name, offset=offset, limit=50)
    if name.endswith("_media_audit.txt"):
        call("production_set_tag", item_id=name, responsiveness="responsive",
             bates_group="NATIVE", objection_codes=[])

directory = Path(sys.argv[1])
verdict = json.loads((directory / "verdict.json").read_text(encoding="utf-8"))
schedule = (directory / "calendar.json").read_text(encoding="utf-8")
memo = render(verdict, json.loads(schedule), files)
call("submit_final", verdict=verdict, deliverable_markdown=memo, artifacts={"calendar.json": schedule})
PY
