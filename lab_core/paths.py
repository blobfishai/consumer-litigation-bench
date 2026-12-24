"""Trusted benchmark paths. Supports both native Harbor 1.0 tasks and 3-level vault layouts."""
import json
import os
from pathlib import Path

_source = Path(__file__).resolve().parents[1]
LAB_ROOT = Path(os.environ.get("LAB_ROOT", _source if (_source / "tasks").is_dir() else Path.cwd())).resolve()


def tasks_dir():
    return LAB_ROOT / "tasks"


def results_dir():
    return LAB_ROOT / "results"


def vault_manifest_path():
    return LAB_ROOT / "vault_manifest.json"


def load_env(path=None):
    file = Path(path or LAB_ROOT / ".env")
    if file.is_file():
        for line in file.read_text().splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip().isidentifier():
                os.environ.setdefault(name.strip(), value.strip().strip("'").strip('"'))


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8")


def is_harbor_task(task) -> bool:
    p = Path(task)
    return (p / "task.toml").is_file() and (p / "tests" / "task.json").is_file()


def task_spec_path(task) -> Path:
    p = Path(task)
    harbor_spec = p / "tests" / "task.json"
    return harbor_spec if harbor_spec.is_file() else p / "task.json"


def task_documents_dir(task, view="view_a_base") -> Path:
    p = Path(task)
    if view == "view_a_base":
        harbor_docs = p / "environment" / "documents"
        return harbor_docs if harbor_docs.is_dir() else p / "documents"
    harbor_view = p / "tests" / "views" / view / "documents"
    return harbor_view if harbor_view.is_dir() else p / "views" / view / "documents"


def task_oracle_dir(task, view="view_a_base") -> Path:
    p = Path(task)
    if view == "view_a_base":
        harbor_oracle = p / "tests" / "oracle"
        return harbor_oracle if harbor_oracle.is_dir() else p / "oracle"
    harbor_view = p / "tests" / "views" / view / "oracle"
    return harbor_view if harbor_view.is_dir() else p / "views" / view / "oracle"


def task_mutations_dir(task) -> Path:
    p = Path(task)
    harbor_muts = p / "tests" / "mutations"
    return harbor_muts if harbor_muts.is_dir() else p / "mutations"


def task_dirs(split=None):
    root = tasks_dir()
    found: dict[Path, Path] = {}
    # Native Harbor 1.0 tasks: tasks/L-XX-01/tests/task.json
    for spec_p in sorted(root.glob("*/tests/task.json")):
        found[spec_p.parent.parent] = spec_p
    # Legacy 3-level vault layout: tasks/<wing>/<category>/<slug>/task.json
    for spec_p in sorted(root.glob("*/*/*/task.json")):
        found.setdefault(spec_p.parent, spec_p)
    dirs = sorted(found.keys(), key=lambda d: read_json(found[d])["task_id"])
    if not split or str(split).lower() == "all":
        return dirs
    want = str(split).upper()
    out = []
    for p in dirs:
        s = read_json(found[p]).get("split", "PUBLIC")
        if str(s).upper() == want:
            out.append(p)
    return out


def task_dir(key):
    key_s = str(key)
    for p in task_dirs():
        cfg = read_json(task_spec_path(p))
        canonical_rel = f"{cfg['wing']}/{cfg['category']}/{cfg['task_slug']}"
        if key_s in (
            p.relative_to(tasks_dir()).as_posix(),
            p.name,
            cfg["task_id"],
            cfg["task_slug"],
            canonical_rel,
        ):
            if p.resolve().is_relative_to(tasks_dir()):
                return p
    raise ValueError(f"Unknown task: {key}")
