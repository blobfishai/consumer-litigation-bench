#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I - <<'PY'
import csv
import json
import os
import shutil
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

def invoke(name, **arguments):
    result = subprocess.check_output(
        ["/usr/local/bin/tool", "call", name], input=json.dumps(arguments), text=True
    )
    reply = json.loads(result)
    if reply.get("ok") is not True:
        raise RuntimeError(f"World call failed for {name}")
    return reply

verdict = json.loads(Path("verdict.json").read_text(encoding="utf-8"))
# C.D. Cal. L.R. 66-5 and Fed. R. Civ. P. 6(a), using the requested judicial calendars.
appointment = date(2026, 2, 11)
period = 5
holidays = {date(2026, 2, 12), date(2026, 2, 16)}
due = appointment + timedelta(days=period)
while due.weekday() >= 5 or due in holidays:
    due += timedelta(days=1)
if (verdict["filing_party"], verdict["creditor_schedule_days"], verdict["filing_due"]) != (
    "defendant", period, due.isoformat()
):
    raise ValueError("Filing advice disagrees with the docket calculation")

if Path("/usr/local/bin/tool").is_file():
    invoke("world_info")
    with open("review.csv", encoding="utf-8", newline="") as stream:
        coverage = {r[0]: list(map(int, r[1:])) for r in list(csv.reader(stream))[1:]}
    query = """
        WITH july AS (
            SELECT DISTINCT "CALL ID", "TIMESTAMP", CAMPAIGN FROM data
            WHERE "TIMESTAMP" LIKE '2019-07-%'
        ), zones AS (
            SELECT "CALL ID", min(consumer_timezone) AS zone
            FROM ESI_02_crm_tz_enrichment
            WHERE consumer_timezone <> ''
            GROUP BY "CALL ID" HAVING count(DISTINCT consumer_timezone) = 1
        )
        SELECT j."CALL ID", j."TIMESTAMP", m."CALL ID", z.zone, m."TALK TIME"
        FROM july j
        LEFT JOIN ESI_01_dialer_2019_07 m USING ("CALL ID", "TIMESTAMP", CAMPAIGN)
        LEFT JOIN zones z ON j."CALL ID" = z."CALL ID"
        WHERE j.CAMPAIGN = 'OB_Manual'
        UNION ALL SELECT NULL, NULL, NULL, NULL, NULL WHERE EXISTS (SELECT 1 FROM july)
    """
    reviewed, missing, unzoned, early = set(), set(), set(), {}
    for item in invoke("sheets_list")["items"]:
        name = item["item_id"]
        if not name.endswith("_structured.csv"):
            continue
        result = invoke("sheets_query_sql", file=name, sql=query)["result"]
        if result["truncated"]:
            raise ValueError("Incomplete extract")
        if not result["rows"]:
            continue
        sampled, matches, before, other = set(), set(), set(), set()
        for cid, stamp, match, zone, duration in result["rows"]:
            if cid is None:  # July coverage marker, even if no manual calls qualify
                continue
            sampled.add(cid)
            if not match:
                missing.add(cid)
                continue
            matches.add(cid)
            if not zone:
                unzoned.add(cid)
                continue
            instant = datetime.fromisoformat(stamp).replace(tzinfo=ZoneInfo("America/New_York"))
            local = instant.astimezone(ZoneInfo(zone))
            if local.hour < 8:
                before.add(cid)
                h, m, s = map(int, duration.split(":"))
                early[cid] = (local.strftime("%Y-%m-%d %H:%M:%S"), 3600*h + 60*m + s)
            else:
                other.add(cid)
        reviewed.update(sampled)
        counts = list(map(len, (sampled, matches, before, other, sampled - before - other)))
        if coverage.pop(name, None) != counts:
            raise ValueError("Extract counts changed")
    if coverage:
        raise ValueError("Missing extract")
    reconciled = dict(minimum_calls=2, window_months=12, earliest_permitted_local="08:00",
                      reviewed_call_count=len(reviewed), distinct_early_calls=len(early),
                      first_early_local=min((t for t, _ in early.values()), default=None),
                      early_talk_seconds=sum(s for _, s in early.values()),
                      ordinary_max_usd=500 * len(early), enhanced_max_usd=1500 * len(early))
    for field, value in reconciled.items():
        if verdict[field] != value:
            raise ValueError(field)
    for field, ids in (("missing_master_ids", missing), ("missing_zone_ids", unzoned),
                       ("reserve_call_ids", early)):
        if sorted(ids) != sorted(verdict[field]):
            raise ValueError(field)
    for citation in verdict["citations"]:
        row = invoke("sheets_read", item_id=citation["file"], locator=citation["locator"])
        if citation["quote"] not in row["text"]:
            raise ValueError("Cited row changed")
    invoke("submit_final", verdict=verdict,
           deliverable_markdown=Path("deliverable.md").read_text(encoding="utf-8"),
           artifacts={"review.csv": Path("review.csv").read_text(encoding="utf-8")})
else:
    output = Path(os.environ.get("OUTPUT_DIR", "/app/output"))
    output.mkdir(parents=True, exist_ok=True)
    for filename in ("verdict.json", "review.csv", "deliverable.md", "memo.docx"):
        shutil.copyfile(filename, output / filename)
PY
