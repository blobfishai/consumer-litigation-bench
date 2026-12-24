#!/usr/bin/env python3
"""List available tasks in Blobfish Legal Estate.

Usage:
    python -m lab_core.utils.list_tasks
    python -m lab_core.utils.list_tasks --wing wing-1
    python -m lab_core.utils.list_tasks --modality .pdf
    python -m lab_core.utils.list_tasks --json
"""
from __future__ import annotations

import argparse
import json
from collections import Counter

from lab_core import paths
from lab_core.schema import spec
from lab_core.tools.filesystem import evidence


def discover_tasks() -> list[dict]:
    """Scan tasks/*/*/*/task.json and return task metadata."""
    rows: list[dict] = []
    tasks_root = paths.tasks_dir()
    for td in paths.task_dirs():
        cfg = spec(td)
        docs = evidence(td, "view_a_base")
        exts = sorted({p.suffix.lower().lstrip(".") for p in docs.values() if p.suffix})
        checks = len(cfg.view_contracts["view_a_base"].deterministic_checks)
        rows.append(
            {
                "task_id": cfg.task_id,
                "wing": cfg.wing,
                "category": cfg.category,
                "task_slug": cfg.task_slug,
                "path": td.relative_to(tasks_root).as_posix(),
                "deliverable": cfg.deliverable,
                "documents": len(docs),
                "modalities": exts,
                "checks": checks,
                "criteria": len(cfg.criteria),
                "views": list(cfg.view_contracts.keys()),
                "has_counterfactual": cfg.counterfactual is not None,
            }
        )
    return rows


def print_table(rows: list[dict]) -> None:
    if not rows:
        print("No tasks found.")
        return

    w_id = max(max(len(r["task_id"]) for r in rows), len("Task ID"))
    w_cat = max(max(len(r["category"]) for r in rows), len("Category"))
    w_deliv = max(max(len(r["deliverable"]) for r in rows), len("Deliverable"))

    header = (
        f"{'Task ID':<{w_id}}  "
        f"{'Category':<{w_cat}}  "
        f"{'Docs':>4}  "
        f"{'Checks':>6}  "
        f"{'Views':>5}  "
        f"{'Deliverable':<{w_deliv}}  "
        "Modalities"
    )
    print(header)
    print("-" * len(header))

    current_wing = None
    for r in rows:
        if r["wing"] != current_wing:
            if current_wing is not None:
                print()
            current_wing = r["wing"]
        mods = ", ".join(m.upper() for m in r["modalities"])
        print(
            f"{r['task_id']:<{w_id}}  "
            f"{r['category']:<{w_cat}}  "
            f"{r['documents']:>4}  "
            f"{r['checks']:>6}  "
            f"{len(r['views']):>5}  "
            f"{r['deliverable']:<{w_deliv}}  "
            f"{mods}"
        )

    wings = Counter(r["wing"] for r in rows)
    total_docs = sum(r["documents"] for r in rows)
    print()
    print(
        f"{len(rows)} tasks across {len(wings)} practice domains "
        f"({total_docs} active packet exhibits)"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="List available Blobfish Legal Estate tasks.")
    parser.add_argument("--wing", help="Filter by practice domain/wing slug (substring match)")
    parser.add_argument("--category", help="Filter by category slug (substring match)")
    parser.add_argument("--modality", help="Filter by active exhibit extension (e.g. pdf, docx, xlsx, csv)")
    parser.add_argument("--counterfactual", action="store_true", help="Only show tasks with paired View A/B counterfactual packets")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    rows = discover_tasks()
    if args.wing:
        rows = [r for r in rows if args.wing.lower() in r["wing"].lower()]
    if args.category:
        rows = [r for r in rows if args.category.lower() in r["category"].lower()]
    if args.modality:
        want = args.modality.lower().lstrip(".")
        rows = [r for r in rows if want in r["modalities"]]
    if args.counterfactual:
        rows = [r for r in rows if r["has_counterfactual"]]

    if args.as_json:
        print(json.dumps(rows, indent=2))
    else:
        print_table(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
