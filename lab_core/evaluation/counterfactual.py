"""Independently derive the altered fact and cross-score the two submissions."""
import argparse

from lab_core.paths import task_dirs
from lab_core.schema import spec
from lab_core.tools import spans
from lab_core.evaluation.dialer import dialer
from lab_core.tools.filesystem import evidence
from .controls import reference
from .scoring import score_submission


def get(values, dotted):
    for key in dotted.split("."):
        values = values[key]
    return values


def predicate(task, view):
    paths = evidence(task, view)
    code = spec(task).task_id
    if code == "L-02-01":
        sent = any("elena@marshadr-example.test" in spans(p)["header:To"]
                   for p in paths.values() if p.suffix == ".eml")
        return [sent, sent]
    if code == "L-07-01":
        present = all(name in paths and term in " ".join(spans(paths[name]).values())
                      for name, term in [("EX_06.pdf", "NOTARY INFORMATION"), ("EX_07.pdf", "3:03 PM PDT"),
                                         ("EX_08.pdf", "2022-05-06T00:24:58"),
                                         ("EX_10.pdf", "digital signature")])
        return ["CONTRADICTED", ["FEA_V6", "VCQ_V6", "LPOA"]] if present else ["INSUFFICIENT_EVIDENCE", []]
    if code == "L-28-01":
        counts = dialer(paths["ESI_01_dialer_2019_07.csv"], paths.get("ESI_02_crm_tz_enrichment.csv"))
        n = counts.get("pre_0800_called_party_local_attempts", 0)
        return ["PROVEN" if n else "INSUFFICIENT_EVIDENCE", n]
    raise ValueError("No predicate")


def verify(task):
    cfg = spec(task)
    results = []
    for view, other in [("view_a_base", "view_b"), ("view_b", "view_a_base")]:
        verdict, raw = reference(task, view)
        if not score_submission(task, verdict, raw, view, offline=True)["all_pass"]:
            return False
        if score_submission(task, verdict, raw, other, offline=True)["all_pass"]:
            return False
        values = [get(verdict["findings"], key) for key in cfg.counterfactual.flip_keys]
        if values != predicate(task, view):
            return False
        results.append(values)
    return all(a != b for a, b in zip(*results, strict=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true", required=True)
    parser.parse_args()
    tasks = [p for p in task_dirs() if spec(p).counterfactual]
    if len(tasks) != 3 or not all(map(verify, tasks)):
        raise SystemExit("Intervention failure")
    print("3/3 paired interventions passed both directions")
