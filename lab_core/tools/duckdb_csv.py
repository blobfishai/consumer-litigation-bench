"""Trusted CSV imports and read-only analysis on in-memory tables."""
import csv
import re
from io import StringIO
import duckdb


def inspect(data):
    rows = csv.reader(StringIO(data.decode("utf-8-sig")))
    return {f"row:{i}": " | ".join(row) for i, row in enumerate(rows, 1)}


BLOCKED = re.compile(
    r"(?i)\b(?:copy|attach|detach|pragma|install|load|create|drop|insert|update|delete|alter|"
    r"read_\w+|http[s]?|s3|file|set|reset|export|import|query|query_table|glob|"
    r"sqlite_scan|parquet_scan|csv_scan|write_csv|current_setting|getenv)\b|;|--|/\*|\x00"
)


def query_csv(documents, file, sql, limit=200):
    if type(file) is not str or type(sql) is not str or type(limit) is not int or not 1 <= limit <= 10000:
        raise ValueError("Expected CSV path, SQL string and limit 1..10000")
    name = file.removeprefix("documents/")
    paths = {k: v for k, v in documents.items() if k.lower().endswith(".csv")}
    sql = sql.strip().removesuffix(";")
    if name not in paths or not re.match(r"(?i)^(select|with)\b", sql) or BLOCKED.search(sql):
        raise ValueError("Expected one read-only SELECT or WITH on an active CSV")
    with duckdb.connect(":memory:", config={"threads": "1", "memory_limit": "512MB",
                                           "allow_unsigned_extensions": "false"}) as db:
        for key, path in paths.items():
            table = '"' + path.stem.replace('"', '""') + '"'
            db.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv(?, "
                       "all_varchar=true, nullstr='__NULL__')", [str(path)])
            if key == name:
                db.execute(f"CREATE VIEW data AS SELECT * FROM {table}")
        db.execute("SET enable_external_access = false")
        db.execute("SET lock_configuration = true")
        try:
            records = db.execute(f"SELECT * FROM ({sql}\n) AS result LIMIT {limit+1}")
            rows = records.fetchall()
            return dict(columns=[x[0] for x in records.description], rows=rows[:limit],
                        total_returned=min(len(rows), limit), truncated=len(rows) > limit)
        except duckdb.Error as exc:
            raise ValueError("Invalid read-only CSV query") from exc
