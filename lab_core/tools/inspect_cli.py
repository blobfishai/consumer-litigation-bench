"""Container entry point exposing the same active document locators and CSV engine."""
import argparse
import json
from pathlib import Path

from . import locate, spans
from .duckdb_csv import query_csv
from .filesystem import files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?")
    parser.add_argument("--locator")
    parser.add_argument("--sql")
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int, default=120)
    args = parser.parse_args()
    docs = files(Path("/app/documents"))
    if not args.file:
        result = sorted(docs)
    else:
        key = args.file.removeprefix("/app/").removeprefix("documents/")
        if key not in docs or args.offset < 0 or args.limit < 1:
            parser.error("Invalid active path or page")
        if args.sql:
            result = query_csv(docs, key, args.sql, args.limit)
        elif args.locator:
            result = {args.locator: locate(docs[key], args.locator)}
        else:
            index = spans(docs[key])
            keys = list(index)[args.offset:args.offset + args.limit]
            end = args.offset + len(keys)
            result = dict(total_spans=len(index), shown_offset=args.offset, shown_count=len(keys),
                          truncated=end < len(index), next_offset=end if end < len(index) else None,
                          spans={k: index[k] for k in keys})
    print(json.dumps(result, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
