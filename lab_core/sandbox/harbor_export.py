"""Build a Harbor environment containing just the active record and inspection code."""
import argparse
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from lab_core.paths import task_dir, task_dirs
from lab_core.schema import spec
from lab_core.tools.filesystem import evidence
from lab_core.evaluation.deterministic import oracle_dir
from lab_core.world.http_server import (
    ENTRYPOINT_SCRIPT,
    TOOL_CLIENT_SCRIPT,
    WORLD_LAUNCHER_SCRIPT,
    render_dockerfile,
    render_instruction,
    render_solve_sh,
    render_test_sh,
    world_config_for_task,
)

CORE = Path(__file__).resolve().parents[1]
MARKER = ".legal-estate-export"


def instruction(cfg, view):
    return render_instruction(cfg, view)


def build(task, destination, view):
    import hashlib
    from lab_core.paths import task_spec_path, task_documents_dir

    cfg = spec(task)
    paths = evidence(task, view)
    (destination/MARKER).write_text("v3\n", encoding="utf-8")
    (destination/"task.toml").write_text(
        'version = "1.0"\n[agent]\ntimeout_sec = 1800.0\n[verifier]\ntimeout_sec = 300.0\n',
        encoding="utf-8",
    )
    (destination/"instruction.md").write_text(instruction(cfg, view), encoding="utf-8")
    env = destination/"environment"
    env.mkdir(parents=True, exist_ok=True)
    for name, source in paths.items():
        target = env/"documents"/name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    # Bake the canonical DatedWorld + HTTP/JSON-RPC MCP server + `tool` CLI directly inside environment/
    (env/"Dockerfile").write_text(render_dockerfile(), encoding="utf-8")
    tool_p = env/"tool"
    tool_p.write_text(TOOL_CLIENT_SCRIPT, encoding="utf-8")
    tool_p.chmod(0o755)
    world_p = env/"world.py"
    world_p.write_text(WORLD_LAUNCHER_SCRIPT, encoding="utf-8")
    world_p.chmod(0o644)
    entry_p = env/"entrypoint.sh"
    entry_p.write_text(ENTRYPOINT_SCRIPT, encoding="utf-8")
    entry_p.chmod(0o755)
    (env/"world_config.json").write_text(
        json.dumps(world_config_for_task(cfg, view_id=view), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    tests = destination/"tests"
    tests.mkdir(parents=True, exist_ok=True)
    doc_hashes = {
        p.relative_to(env/"documents").as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted((env/"documents").rglob("*"))
        if p.is_file()
    }
    (tests/"documents_sha256.json").write_text(
        json.dumps(doc_hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    shutil.copyfile(task_spec_path(task), tests/"task.json")
    shutil.copytree(oracle_dir(task, "view_a_base"), tests/"oracle")
    if cfg.counterfactual:
        vdir = tests/"views"/cfg.counterfactual.view_id
        shutil.copytree(task_documents_dir(task, cfg.counterfactual.view_id), vdir/"documents")
        shutil.copytree(oracle_dir(task, cfg.counterfactual.view_id), vdir/"oracle")
    runner = tests/"test.sh"
    runner.write_text(render_test_sh(view), encoding="utf-8")
    runner.chmod(0o755)
    # Harbor oracle solver (mounted strictly outside environment/; enables `harbor run -a oracle`)
    sol = destination / "solution"
    sol.mkdir(parents=True, exist_ok=True)
    odir = oracle_dir(task, view)
    shutil.copyfile(odir / "verdict.json", sol / "verdict.json")
    shutil.copyfile(odir / cfg.deliverable, sol / cfg.deliverable)
    solve = sol / "solve.sh"
    solve.write_text(render_solve_sh(cfg.deliverable), encoding="utf-8")
    solve.chmod(0o755)


def export(task, destination, view="view_a_base", overwrite=False):
    destination = Path(destination)
    if destination.is_symlink() or destination.resolve() in [task.resolve(), *task.resolve().parents]:
        raise ValueError("Unsafe destination")
    if destination.exists():
        if not overwrite:
            raise FileExistsError(destination)
        if not (destination/MARKER).is_file() or (destination/MARKER).read_text().strip() not in {"v2", "v3"}:
            raise ValueError("Refusing to replace an unrelated directory")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as tmp:
        staging = Path(tmp)/"package"
        staging.mkdir()
        build(task, staging, view)
        previous = Path(tmp)/"previous"
        if destination.exists():
            destination.rename(previous)
        try:
            staging.rename(destination)
        except OSError:
            if previous.exists():
                previous.rename(destination)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export Blobfish Legal Estate task(s) to Harbor 1.0 format.")
    select = parser.add_mutually_exclusive_group(required=True)
    select.add_argument("--task", help="Task ID, slug, or wing/category/slug")
    select.add_argument("--all", action="store_true", help="Export all checked-out tasks into --dest/<task_id>/")
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--view", default="view_a_base")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if args.all:
        args.dest.mkdir(parents=True, exist_ok=True)
        exported = 0
        for td in task_dirs():
            cfg = spec(td)
            export(td, args.dest / cfg.task_id, args.view, args.overwrite)
            exported += 1
        print(f"Exported {exported} tasks in Harbor 1.0 format to {args.dest}")
    else:
        export(task_dir(args.task), args.dest, args.view, args.overwrite)
        print(f"Exported {args.task} ({args.view}) in Harbor 1.0 format to {args.dest}")
