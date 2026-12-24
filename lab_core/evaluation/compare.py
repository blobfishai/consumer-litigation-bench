"""Macro-average task/view groups while charging every attempted run."""
from collections import defaultdict
from statistics import mean
from pathlib import Path
import sys

from lab_core.paths import read_json, results_dir, write_json
from .report import render


def compare(folders, dest):
    dest.mkdir(parents=True, exist_ok=True)
    attempts = []
    groups = defaultdict(list)
    for folder in folders:
        run = read_json(folder/"run.json")
        path = folder/"scores.json"
        scores = read_json(path) if path.is_file() else {}
        mode = scores.get("evaluation_mode", run.get("evaluation_mode", "unscored"))
        key = run["model"], run["task_id"], run["view_id"], mode
        failed = "score" not in scores
        if (folder/"metrics.json").exists():
            failed |= not read_json(folder/"metrics.json").get("finished", False)
        value = 0. if failed else scores["score"]
        attempts.append(dict(model=key[0], task_id=key[1], view_id=key[2], score=value,
                             status="crashed" if failed else "finished",
                             mode=mode))
        groups[key].append(value)
    rows = [dict(model=m, task_id=t, view_id=v, evaluation_mode=mode, runs=len(s), mean=mean(s),
                 all_pass=mean(x == 1 for x in s)) for (m, t, v, mode), s in sorted(groups.items())]
    macro = []
    for model, mode in sorted({(r["model"], r["evaluation_mode"]) for r in rows}):
        subset = [r for r in rows if r["model"] == model and r["evaluation_mode"] == mode]
        macro.append(dict(model=model, evaluation_mode=mode, runs=sum(r["runs"] for r in subset),
                          macro_mean=mean(r["mean"] for r in subset),
                          fixture=model == "offline-oracle"))
    report = dict(attempts=attempts, groups=rows, models=macro)
    write_json(dest/"leaderboard.json", report)
    render(dest/"leaderboard.html", "Attempted runs", report)
    return report


if __name__ == "__main__":
    compare([Path(p) for p in sys.argv[1:]] or [p.parent for p in results_dir().glob("*/run.json")],
            results_dir())
