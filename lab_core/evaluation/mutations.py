"""Run three legal mutations and two independent negative controls per task."""
import argparse

from lab_core.paths import read_json, task_dir, task_dirs, task_mutations_dir
from .controls import memo, reference
from .scoring import score_submission


def run(task):
    source, document = reference(task, "view_a_base")

    def check(data, raw=document):
        return score_submission(task, data, raw, offline=True)

    scores = {}
    for path in sorted(task_mutations_dir(task).glob("*.json")):
        record = read_json(path)
        if path.stem == "ctrl_bad_memo":
            result = check(source, memo(record["text"]))
            if result["work_product_structural_ok"]:
                raise ValueError("Invalid negative memo fixture")
        else:
            result = check(record)
            if "error" in result:
                raise ValueError("Malformed control " + path.name)
            if path.stem.startswith("mut_") and result["grounding_score"] != 1:
                raise ValueError("Substantive control lacks valid evidence")
        scores[path.stem] = result["score"]
    return check(source)["score"], check({})["score"], scores


def main():
    cli = argparse.ArgumentParser()
    group = cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true")
    group.add_argument("--task")
    args = cli.parse_args()
    tasks = task_dirs() if args.all else [task_dir(args.task)]
    required = {"mut_01", "mut_02", "mut_03", "ctrl_bad_memo", "ctrl_junk_citations"}
    for task in tasks:
        oracle, empty, scores = run(task)
        if oracle != 1 or empty or set(scores) != required or any(scores.values()):
            raise SystemExit(f"Control failure {task.name} {oracle} {empty} {scores}")
    if args.all and len(tasks) not in (50, 1000):
        raise SystemExit(f"Incomplete suite: found {len(tasks)} tasks (expected 50 public or 1000 full vault)")
    print(f"{len(tasks)} tasks passed, {5*len(tasks)} negative controls rejected")


if __name__ == "__main__":
    main()
