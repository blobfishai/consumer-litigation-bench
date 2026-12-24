"""Small capability boundary shared by workspace tools and evidence lookup."""
from pathlib import Path, PurePosixPath


def inside(root, relative):
    name = PurePosixPath(relative)
    root = Path(root).resolve()
    if not name.parts or name.is_absolute() or ".." in name.parts or "\\" in str(relative):
        raise ValueError("Unsafe relative path")
    p = root
    for part in name.parts:
        p = p / part
        if p.is_symlink():
            raise ValueError("Workspace links are prohibited")
    if not p.resolve().is_relative_to(root):
        raise ValueError("Path escaped workspace")
    return p


def files(root):
    return {p.relative_to(root).as_posix(): inside(root, p.relative_to(root))
            for p in sorted(root.rglob("*")) if p.is_file()}


def evidence(task, view="view_a_base"):
    from lab_core.paths import task_documents_dir
    from lab_core.schema import spec
    data = spec(task)
    paths = files(task_documents_dir(task, "view_a_base"))
    if set(paths) != set(data.documents):
        raise ValueError("Base evidence differs from inventory")
    if view == "view_a_base":
        return paths
    cfg = data.counterfactual
    if not cfg or view != cfg.view_id:
        raise ValueError("Unknown view")
    extra = files(task_documents_dir(task, view))
    if set(extra) != set(cfg.add) or paths.keys() & extra.keys():
        raise ValueError("Bad overlay")
    for name in cfg.withhold:
        del paths[name]
    return paths | extra
