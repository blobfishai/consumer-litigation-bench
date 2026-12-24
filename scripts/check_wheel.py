#!/usr/bin/env python3
"""Assert a built lab-core wheel has the expected runtime files and no benchmark data.

Usage:
    python scripts/check_wheel.py dist/lab_core-*.whl
"""
from __future__ import annotations

import re
import sys
import tomllib
import zipfile
from pathlib import Path

REQUIRED_MEMBERS = [
    "lab_core/__init__.py",
    "lab_core/py.typed",
    "lab_core/paths.py",
    "lab_core/schema.py",
    "lab_core/pii_gate.py",
    "lab_core/harness/run.py",
    "lab_core/harness/agent_loop.py",
    "lab_core/harness/system_prompt.md",
    "lab_core/harness/adapters/providers.py",
    "lab_core/evaluation/run_eval.py",
    "lab_core/evaluation/scoring.py",
    "lab_core/evaluation/mutations.py",
    "lab_core/evaluation/counterfactual.py",
    "lab_core/evaluation/compare.py",
    "lab_core/sandbox/harbor_export.py",
    "lab_core/world/dated_world.py",
    "lab_core/world/mcp_server.py",
    "lab_core/utils/list_tasks.py",
    "lab_core/utils/describe_task.py",
]
FORBIDDEN_PREFIXES = (
    "tasks/",
    "tests/",
    "docs/",
    "scripts/",
    "results/",
    "vault_manifest",
    "estate_catalog",
    "source_commitments",
)
FORBIDDEN_PATTERNS = (
    re.compile(r"(^|/)__pycache__/"),
    re.compile(r"\.pyc$"),
    re.compile(r"(^|/)\.env"),
)
SIZE_BOUNDS = (30 * 1024, 2 * 1024 * 1024)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    wheel = Path(argv[1])
    pyproject = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
    expected_version = pyproject["project"]["version"]
    errors: list[str] = []

    size = wheel.stat().st_size
    if not SIZE_BOUNDS[0] <= size <= SIZE_BOUNDS[1]:
        errors.append(f"wheel size {size} bytes outside {SIZE_BOUNDS}")

    with zipfile.ZipFile(wheel) as zf:
        names = zf.namelist()
        for member in REQUIRED_MEMBERS:
            if member not in names:
                errors.append(f"missing {member}")
        for name in names:
            if name.startswith(FORBIDDEN_PREFIXES):
                errors.append(f"must not ship {name}")
            if any(p.search(name) for p in FORBIDDEN_PATTERNS):
                errors.append(f"must not ship {name}")

        dist_info = next((n for n in names if n.endswith(".dist-info/METADATA")), None)
        if dist_info is None:
            errors.append("no METADATA in wheel")
        else:
            metadata = zf.read(dist_info).decode("utf-8")
            if not re.search(r"^Name: lab-core$", metadata, re.M):
                errors.append("METADATA Name is not lab-core")
            m = re.search(r"^Version: (.+)$", metadata, re.M)
            if not m or m.group(1) != expected_version:
                errors.append(
                    f"METADATA Version {m.group(1) if m else None!r} != pyproject {expected_version!r}"
                )
            if re.search(r"^Requires-Dist: pytest(?![^\n]*;\s*extra\s*==)", metadata, re.M):
                errors.append("pytest must not be an unconditional runtime dependency")

    if errors:
        print(f"FAIL {wheel.name}:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK {wheel.name}: {len(names)} members, {size:,} bytes, version {expected_version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
