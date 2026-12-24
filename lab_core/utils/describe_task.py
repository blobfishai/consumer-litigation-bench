#!/usr/bin/env python3
"""Show detailed specification for a specific Blobfish Legal Estate task.

Usage:
    python -m lab_core.utils.describe_task L-02-01
    python -m lab_core.utils.describe_task 01-public-privilege-log-mediation-waiver
    python -m lab_core.utils.describe_task L-02-01 --view view_b
"""
from __future__ import annotations

import argparse
import textwrap

from lab_core.paths import LAB_ROOT, task_dir
from lab_core.schema import spec
from lab_core.tools.filesystem import evidence


def describe(task_key: str, view: str = "view_a_base") -> str:
    td = task_dir(task_key)
    cfg = spec(td)
    if view not in cfg.view_contracts:
        available = ", ".join(cfg.view_contracts.keys())
        raise SystemExit(f"Error: view '{view}' not found for {cfg.task_id} (available: {available})")

    contract = cfg.view_contracts[view]
    docs = evidence(td, view)
    rel_td = td.relative_to(LAB_ROOT).as_posix()

    lines = [
        f"Task ID:         {cfg.task_id}",
        f"Practice Domain: {cfg.wing}",
        f"Category:        {cfg.category}",
        f"Task Slug:       {cfg.task_slug}",
        f"Path:            {rel_td}",
        f"Schema Version:  {cfg.schema_version}",
        f"Deliverables:    {cfg.deliverable}, verdict.json",
        f"Views:           {', '.join(cfg.view_contracts.keys())} (showing {view})",
        "",
        "Instructions:",
        textwrap.indent(textwrap.fill(cfg.instructions, width=88), "  "),
        "",
        f"Active Evidence Packet ({len(docs)} files):",
    ]
    for rel, path in sorted(docs.items()):
        size_kb = path.stat().st_size / 1024.0
        lines.append(f"  - {rel:<42} ({size_kb:7.1f} KB)")

    lines.append("")
    lines.append(f"Deterministic Checks ({len(contract.deterministic_checks)}):")
    for idx, chk in enumerate(contract.deterministic_checks, 1):
        extra = ""
        if chk.kind == "enum" and chk.options:
            extra = f" [{', '.join(o.id for o in chk.options)}]"
        elif chk.kind == "number" and chk.tolerance is not None:
            extra = f" (tol={chk.tolerance})"
        lines.append(f"  {idx:>2}. {chk.key} ({chk.kind}, weight={chk.weight:g}){extra}")

    lines.append("")
    lines.append(
        f"Required Pinpoint Citation Claims ({len(contract.citation_rule.required_claim_keys)}):"
    )
    for key in contract.citation_rule.required_claim_keys:
        lines.append(f"  - {key}")

    lines.append("")
    lines.append(f"Rubric Criteria ({len(cfg.criteria)}):")
    for idx, c in enumerate(cfg.criteria, 1):
        desc = " ".join(c.description.split())
        if len(desc) > 100:
            desc = desc[:97] + "..."
        lines.append(f"  {idx:>2}. [{c.id}] {desc}")

    if cfg.counterfactual:
        lines.append("")
        lines.append(
            f"Counterfactual Intervention: view={cfg.counterfactual.view_id} | "
            f"flip_keys={', '.join(cfg.counterfactual.flip_keys)}"
        )

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a Blobfish Legal Estate task.")
    parser.add_argument("task", help="Task ID (e.g. L-02-01), task slug, or wing/category/slug")
    parser.add_argument("--view", default="view_a_base", help="Evidence packet view (default: view_a_base)")
    args = parser.parse_args()
    print(describe(args.task, args.view))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
