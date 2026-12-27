"""Trusted CSV & Excel workbook imports and read-only SQL analysis on in-memory tables."""
import csv
import re
from io import StringIO
from pathlib import Path
import duckdb
import openpyxl


def inspect(data):
    rows = csv.reader(StringIO(data.decode("utf-8-sig")))
    return {f"row:{i}": " | ".join(row) for i, row in enumerate(rows, 1)}


_SQL_SINGLE_QUOTED_RE = re.compile(r"'(?:''|[^'])*'")

BLOCKED = re.compile(
    r"(?i)\b(?:copy|attach|detach|pragma|install|load|create|drop|insert|update|delete|alter|"
    r"read_\w+|http[s]?|s3|file|set|reset|export|import|query|query_table|glob|"
    r"sqlite_scan|parquet_scan|csv_scan|write_csv|current_setting|getenv)\b|;|--|/\*|\x00"
)


def _strip_sql_string_literals(sql: str) -> str:
    """Replace single-quoted SQL literals with empty quotes before keyword guarding."""
    return _SQL_SINGLE_QUOTED_RE.sub("''", sql)


def _load_xlsx_sheets(db, path: Path, prefix: str = "") -> list[str]:
    """Load every non-empty worksheet of an .xlsx workbook into DuckDB as all-VARCHAR tables."""
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    loaded: list[str] = []
    try:
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            raw_rows = [list(r) for r in ws.iter_rows(values_only=True)]
            # Drop completely empty leading/trailing rows
            non_empty = [r for r in raw_rows if any(c is not None and str(c).strip() != "" for c in r)]
            if not non_empty:
                continue
            width = max(len(r) for r in non_empty)
            if width == 0:
                continue
            hdr_row = non_empty[0]
            seen_cols: dict[str, int] = {}
            cols: list[str] = []
            for idx in range(width):
                raw_h = hdr_row[idx] if idx < len(hdr_row) else None
                base = str(raw_h).strip() if raw_h is not None and str(raw_h).strip() else f"col_{idx + 1}"
                base = re.sub(r"[\r\n\t]+", " ", base)[:80]
                if base in seen_cols:
                    seen_cols[base] += 1
                    col = f"{base}_{seen_cols[base]}"
                else:
                    seen_cols[base] = 1
                    col = base
                cols.append(col)
            # Check if first row looks like data or headers; include row 1 as header always,
            # and also keep row 1 in data only when there is a single row.
            data_rows = non_empty[1:] if len(non_empty) > 1 else non_empty
            tname = f"{prefix}{sheet_name}" if prefix else sheet_name
            q_tname = '"' + tname.replace('"', '""') + '"'
            col_defs = ", ".join('"' + c.replace('"', '""') + '" VARCHAR' for c in cols)
            db.execute(f"CREATE OR REPLACE TABLE {q_tname} ({col_defs})")
            placeholders = ", ".join(["?"] * width)
            batch = []
            for r in data_rows:
                vals = []
                for idx in range(width):
                    v = r[idx] if idx < len(r) else None
                    vals.append("" if v is None else str(v))
                batch.append(vals)
            if batch:
                db.executemany(f"INSERT INTO {q_tname} VALUES ({placeholders})", batch)
            loaded.append(tname)
    finally:
        wb.close()
    return loaded


def query_csv(documents, file, sql, limit=200, *, sheet: str | None = None):
    if type(file) is not str or type(sql) is not str or type(limit) is not int or not 1 <= limit <= 10000:
        raise ValueError("Expected CSV/XLSX path, SQL string and limit 1..10000")
    name = file.removeprefix("documents/")
    csv_paths = {k: v for k, v in documents.items() if k.lower().endswith(".csv")}
    xlsx_paths = {k: v for k, v in documents.items() if k.lower().endswith(".xlsx")}
    sql_clean = sql.strip().removesuffix(";")
    sql_guard_surface = _strip_sql_string_literals(sql_clean)
    if (
        (name not in csv_paths and name not in xlsx_paths)
        or not re.match(r"(?i)^(select|with)\b", sql_clean)
        or BLOCKED.search(sql_guard_surface)
    ):
        raise ValueError("Expected one read-only SELECT or WITH on an active CSV or XLSX workbook")
    with duckdb.connect(":memory:", config={"threads": "1", "memory_limit": "512MB",
                                           "allow_unsigned_extensions": "false"}) as db:
        for key, path in csv_paths.items():
            table = '"' + path.stem.replace('"', '""') + '"'
            db.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv(?, "
                       "all_varchar=true, nullstr='__NULL__')", [str(path)])
            if key == name:
                db.execute(f"CREATE VIEW data AS SELECT * FROM {table}")
        loaded_sheets: list[str] = []
        if name in xlsx_paths:
            loaded_sheets = _load_xlsx_sheets(db, xlsx_paths[name])
            if not loaded_sheets:
                raise ValueError(f"Workbook has no queryable sheets: {name}")
            chosen = sheet if (sheet and sheet in loaded_sheets) else loaded_sheets[0]
            if sheet and sheet not in loaded_sheets:
                raise ValueError(f"Unknown worksheet {sheet!r}; available sheets: {loaded_sheets}")
            q_chosen = '"' + chosen.replace('"', '""') + '"'
            db.execute(f"CREATE VIEW data AS SELECT * FROM {q_chosen}")
            # Also register stem alias pointing to chosen sheet
            q_stem = '"' + xlsx_paths[name].stem.replace('"', '""') + '"'
            if xlsx_paths[name].stem not in loaded_sheets:
                db.execute(f"CREATE VIEW {q_stem} AS SELECT * FROM {q_chosen}")
        db.execute("SET enable_external_access = false")
        db.execute("SET lock_configuration = true")
        try:
            records = db.execute(f"SELECT * FROM ({sql_clean}\n) AS result LIMIT {limit+1}")
            rows = records.fetchall()
            out = dict(columns=[x[0] for x in records.description], rows=rows[:limit],
                       total_returned=min(len(rows), limit), truncated=len(rows) > limit)
            if loaded_sheets:
                out["available_sheets"] = loaded_sheets
            return out
        except duckdb.Error as exc:
            raise ValueError(f"Invalid read-only tabular SQL query: {exc}") from exc
