import argparse
from datetime import datetime, timezone
from lab_core.paths import read_json, results_dir, task_dir, write_json
from lab_core.schema import spec
from lab_core.tools.filesystem import evidence
from .tools import ToolExecutor
from .adapters.providers import create
from .agent_loop import run_loop, assignment


def run(task, model, view="view_a_base", directory=None):
    cfg = spec(task)
    documents = evidence(task, view)
    root = directory or results_dir()
    folder = root/(datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")+"_"+cfg.task_id)
    folder.mkdir(parents=True)
    write_json(folder/"run.json",dict(task_id=cfg.task_id,model=model,view_id=view))
    adapter = create(model,task,view,cfg.deliverable)
    tools = ToolExecutor(documents,folder/"output",cfg.deliverable)
    run_loop(adapter, tools, assignment(cfg, view), folder)
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--task",required=True)
    parser.add_argument("--model",required=True)
    parser.add_argument("--view",default="view_a_base")
    args = parser.parse_args()
    output = run(task_dir(args.task),args.model,args.view)
    metrics = read_json(output/"metrics.json")
    if not metrics["finished"]:
        reason = "Provider retries exhausted" if "provider_error" in metrics else "Turn budget exhausted"
        raise SystemExit(f"{reason}. See results/{output.name}/metrics.json")
    print("Run complete:", "results/"+output.name)
