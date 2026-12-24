"""Re-run the private checks and export only anonymous aggregate outcomes."""
import argparse
from pathlib import Path

from lab_core.paths import task_dirs, write_json
from lab_core.schema import spec
from . import counterfactual, mutations
from .controls import attack_results, paraphrase, reference
from .scoring import score_submission


def summary():
    rows = {name: [] for name in ("offline-oracle", "nop", "mutants", "anti_exploit",
                                   "paraphrase", "counterfactual")}
    for task in task_dirs():
        _, _, scores = mutations.run(task)
        rows["mutants"].extend(v == 0 for v in scores.values())
        cfg = spec(task)
        if cfg.counterfactual:
            rows["counterfactual"].append(counterfactual.verify(task))
        for view in cfg.view_contracts:
            verdict, raw = reference(task, view)

            def check(data):
                return score_submission(task, data, raw, view, offline=True)["all_pass"]

            rows["offline-oracle"].append(check(verdict))
            rows["nop"].append(not check({}))
            rows["anti_exploit"].append(not any(attack_results(task, view, verdict, raw)))
            rows["paraphrase"].append(check(paraphrase(task, view, verdict)))
    return {key: dict(passed=sum(values), failed=len(values)-sum(values),
                      total=len(values), pass_rate=sum(values)/len(values))
            for key, values in rows.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    result = summary()
    write_json(parser.parse_args().out, result)
    print(result)
    if any(r["failed"] for r in result.values()):
        raise SystemExit(1)
