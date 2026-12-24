"""Score one completed run. Deterministic-only evaluation requires explicit opt-in."""
import argparse
import os
from pathlib import Path

from lab_core.paths import read_json, results_dir, task_dir, write_json
from .judge import configured, validate_judges
from .report import render
from .scoring import score


def evaluate_run(folder, judges=None, *, offline=False):
    if not offline:
        validate_judges(judges)
    run = read_json(folder/"run.json")
    result = run | score(task_dir(run["task_id"]), folder/"output", run["view_id"], judges, offline=offline)
    if not read_json(folder/"metrics.json")["finished"]:
        result.update(status="crashed", score=0., all_pass=False, overall_score=None if offline else 0.)
    write_json(folder/"scores.json", result)
    render(folder/"report.html", f'{run["task_id"]} · {run["model"]}', result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    select = parser.add_mutually_exclusive_group(required=True)
    select.add_argument("--run", type=Path)
    select.add_argument("--latest", action="store_true")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--judge-a", default=os.getenv("LAB_JUDGE_A"))
    parser.add_argument("--judge-b", default=os.getenv("LAB_JUDGE_B"))
    args = parser.parse_args()
    judges = None
    if not args.offline:
        if not args.judge_a or not args.judge_b or args.judge_a == args.judge_b:
            parser.error("Two distinct judges required. Supply --judge-a and --judge-b or use --offline.")
        judges = [configured(args.judge_a), configured(args.judge_b)]
    folder = args.run
    if args.latest:
        completed = [p.parent for p in results_dir().glob("*/metrics.json") if read_json(p).get("finished")]
        if not completed:
            parser.error("No completed run")
        folder = max(completed, key=lambda p: p.name)
    result = evaluate_run(folder, judges, offline=args.offline)
    print(result["task_id"], result["evaluation_mode"], "all_pass", result["all_pass"],
          "deterministic", result["deterministic_score"], "grounding", result["grounding_score"])
    if result["model"] == "offline-oracle" and not result["all_pass"]:
        raise SystemExit(1)
