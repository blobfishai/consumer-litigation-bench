"""Private population checks derived from the dialer evidence."""
import duckdb


def dialer(path, lookup=None, *, details=False):
    with duckdb.connect(":memory:") as db:
        db.execute("""CREATE TABLE calls AS SELECT *,
              (starts_with("CAMPAIGN",'zz_') OR
               starts_with("DISPOSITION",'z_AutoDialer')) AS dummy,
              hour(CAST("TIMESTAMP" AS TIMESTAMP)) AS h
              FROM read_csv(?, all_varchar=true, nullstr='__NULL__')""", [str(path)])
        db.execute("""CREATE VIEW outgoing AS SELECT * FROM calls
                     WHERE NOT dummy AND "CALL TYPE" IN ('Manual','Outbound')""")
        result = db.execute("""SELECT count(*), count(*) FILTER(dummy),
             count(*) FILTER(NOT dummy AND "AGENT"!='[None]'),
             count(*) FILTER(NOT dummy AND "AGENT"='[None]'), count(*) FILTER(dummy AND "CALL TYPE"='Autodial'),
             count(*) FILTER(NOT dummy AND "CALL TYPE"='Autodial') FROM calls""").fetchone()
        counts = dict(zip(("total_rows","system_dummy_rows","agent_handled_non_dummy_rows","agentless_non_dummy_rows",
                           "autodial_system_rows","autodial_non_dummy_rows"), result))
        counts["hours"] = {f"{group}_{kind.lower()}_{hour:02}": n for group, kind, hour, n in db.execute(
            """SELECT CASE WHEN "AGENT"='[None]' THEN 'agentless' ELSE 'agent' END,
               "CALL TYPE", h, count(*) FROM outgoing WHERE h<8 OR h>=21 GROUP BY ALL"""
        ).fetchall()}
        counts["dnis"] = db.execute(
            "SELECT count(*) FROM outgoing WHERE h<8 AND DNIS!=''").fetchone()[0]
        if details:
            counts["agentless_outgoing_dispositions"] = dict(db.execute(
                """SELECT "DISPOSITION", count(*) FROM outgoing
                WHERE "AGENT"='[None]' GROUP BY 1""").fetchall())
            counts["pre_0800_id_counts"] = dict(zip(
                ("attempts", "populated", "distinct", "unlinked"), db.execute(
                    """SELECT count(*), count(*) FILTER(salesforce_id!=''),
                       count(DISTINCT nullif(salesforce_id,'')), count(*) FILTER(salesforce_id='')
                       FROM outgoing WHERE h<8""").fetchone(), strict=True))
        if lookup:
            db.execute("""CREATE TABLE zones AS SELECT * FROM read_csv(
               ?, all_varchar=true, nullstr='__NULL__')""", [str(lookup)])
            n, distinct, west, valid = db.execute("""
              SELECT count(*), count(DISTINCT c."CALL ID"),
                     count(*) FILTER(z.consumer_timezone='America/Los_Angeles'),
                     count(*) FILTER(z.consumer_timezone IN ('America/Los_Angeles','America/New_York'))
              FROM outgoing c JOIN zones z USING ("CALL ID", salesforce_id)
              WHERE c.h<8""").fetchone()
            expected = db.execute("SELECT count(*) FROM outgoing WHERE h<8").fetchone()[0]
            if n != distinct or n != valid or n != expected:
                raise ValueError("Incomplete or ambiguous time zone join")
            conflicts = db.execute("""
                SELECT salesforce_id FROM zones WHERE salesforce_id!=''
                GROUP BY salesforce_id HAVING count(DISTINCT consumer_timezone)>1
            """).fetchall()
            if conflicts:
                raise ValueError("Inconsistent repeated customer")
            counts["pre_0800_called_party_local_attempts"] = west
        return counts
