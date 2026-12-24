"""Smoke test for an installed lab-core wheel outside the repository checkout.

Invoked both by pytest and directly as a script in CI (`python -I tests/test_package_smoke.py`).
"""
from __future__ import annotations

import importlib.metadata
import os
from pathlib import Path


def test_wheel_imports_and_metadata():
    import lab_core.evaluation.compare
    import lab_core.evaluation.counterfactual
    import lab_core.evaluation.mutations
    import lab_core.evaluation.run_eval
    import lab_core.evaluation.scoring
    import lab_core.harness.run
    import lab_core.pii_gate
    import lab_core.sandbox.harbor_export
    import lab_core.utils.describe_task
    import lab_core.utils.list_tasks
    import lab_core.world.dated_world
    import lab_core.world.mcp_server

    import tomllib
    expected = tomllib.loads(
        (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8")
    )["project"]["version"]
    try:
        assert importlib.metadata.version("lab-core") == expected
    except importlib.metadata.PackageNotFoundError:
        # Allowed only during uninstalled source-tree pytest runs (`pythonpath = ["."]`).
        if __name__ == "__main__":
            raise
    assert lab_core.pii_gate.scan_text("-".join(["123", "45", "6789"])) == {"ssn"}
    assert not lab_core.pii_gate.scan_text("agent_001@meridiancap-example.test 212-555-0101")


def test_task_discovery_when_lab_root_available():
    lab_root = os.environ.get("LAB_ROOT")
    if lab_root and (Path(lab_root) / "tasks").is_dir():
        from lab_core.utils.describe_task import describe
        from lab_core.utils.list_tasks import discover_tasks

        rows = discover_tasks()
        assert len(rows) in (50, 1000)
        summary = describe("L-02-01")
        assert "L-02-01" in summary
        assert "privilege-log.docx" in summary


if __name__ == "__main__":
    test_wheel_imports_and_metadata()
    test_task_discovery_when_lab_root_available()
    print("OK package smoke")
