from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from lab_core.paths import task_dirs
from lab_core.schema import spec


@pytest.fixture
def tmp_path():
    with TemporaryDirectory() as path:
        yield Path(path)


def pytest_generate_tests(metafunc):
    if "packet" in metafunc.fixturenames:
        cases = [(task, view) for task in task_dirs() for view in spec(task).view_contracts]
        metafunc.parametrize("packet", cases, ids=[f"{p.parent.name[:2]}-{v}" for p, v in cases])
