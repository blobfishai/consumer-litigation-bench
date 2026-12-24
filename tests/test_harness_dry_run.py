from pathlib import Path
import re

import pytest

from lab_core.paths import task_dir, task_dirs, read_json, write_json
from lab_core.pii_gate import scan_file
from lab_core.schema import spec
from lab_core.harness.tools import ToolExecutor
from lab_core.harness.run import run
from lab_core.evaluation.run_eval import evaluate_run
from lab_core.evaluation.compare import compare
from lab_core.sandbox.harbor_export import export, instruction
from lab_core.tools.filesystem import evidence


def test_offline_replay(tmp_path, packet):
    task, view = packet
    folder = run(task, "offline-oracle", view, directory=tmp_path)
    assert read_json(folder/"metrics.json")["finished"]
    with pytest.raises(ValueError):
        evaluate_run(folder)
    assert evaluate_run(folder, offline=True)["score"] == 1
    html = (folder/"report.html").read_text()
    assert "<table>" in html and "<pre>" not in html and "Citation audit" in html
    assert compare([folder], tmp_path)["groups"][0]["all_pass"] == 1
    next((folder/"output").glob("*.docx")).unlink()
    assert evaluate_run(folder, offline=True)["score"] == 0


def test_isolated_tools(tmp_path):
    task = task_dir("L-02-01")
    tools = ToolExecutor(evidence(task, "view_b"), tmp_path/"output", "memo.docx")
    tools.finish()
    assert not tools.finished
    assert not tools.glob("*MCA_0010*")
    assert tools.grep("Look at I", pattern="*MCA_0009*")["returned"]
    for name in ("../oracle/verdict.json", "documents/../task.json", "/etc/hosts"):
        with pytest.raises(ValueError):
            tools.read(name)
    (tmp_path/"output/verdict.json").symlink_to(task/"oracle/verdict.json")
    with pytest.raises(ValueError):
        tools.write("output/verdict.json", "{}")
    with pytest.raises(ValueError):
        tools.write(tools.glob()[0], "bad")


def test_export(tmp_path):
    dest = tmp_path/"package"
    task = task_dir("L-07-01")
    export(task, dest, "view_b")
    with pytest.raises(FileExistsError):
        export(task, dest, "view_b")
    export(task, dest, "view_b", overwrite=True)
    env = dest/"environment"
    assert len(list((env/"documents").glob("*"))) == 5
    assert not any(p.name in {"oracle", "mutations", "task.json", "verdict.json", "scripts"}
                   or "denylist" in p.name for p in env.rglob("*"))
    assert not (env/"lab_core/evaluation").exists()
    inspector_code = "\n".join(p.read_text() for p in (env/"lab_core").rglob("*.py"))
    assert "pre_0800" not in inspector_code and "z_AutoDialer" not in inspector_code
    assert (dest/"tests/test.sh").exists()
    assert (dest/"solution/solve.sh").exists()
    assert (env/"tool").stat().st_mode & 0o111
    assert (env/"entrypoint.sh").stat().st_mode & 0o111
    assert (env/"world.py").is_file() and (env/"world_config.json").is_file()
    prompt = (dest/"instruction.md").read_text()
    assert "page:999" in prompt and "Enterprise Legal World" in prompt
    assert "view_b" not in prompt
    assert "/usr/local/bin/tool" in (env/"Dockerfile").read_text()
    for file in [dest/".legal-estate-export", env/"tool"]:
        assert not scan_file(file)
        file.write_text("-".join(["123", "45", "1234"]))
        assert "ssn" in scan_file(file)
    with pytest.raises(ValueError):
        export(task, Path(tmp_path), overwrite=True)


def test_harbor_locator_examples_are_not_gold():
    gold = {loc for task in task_dirs() for path in task.rglob("gold_evidence.json")
            for claims in read_json(path).values() for item in claims for loc in item["locators"]}
    generic_format_tokens = {"body", "revisions"}
    for task in task_dirs():
        cfg = spec(task)
        for view in cfg.view_contracts:
            table = instruction(cfg, view).split("| Format | Locator |")[1].split("\n\n")[0]
            # Include plain and code-formatted examples so a Markdown edit cannot hide a collision.
            examples = set(re.findall(
                r"(?:attachment:|sheet:)[^|\n]+?(?= or | \(| \||\n|$)"
                r"|\b(?:page|time|line|row|paragraph|table|header):[\w:]+|\bbody\b|\brevisions\b",
                table.replace("`", "")))
            assert "time:00:00" in examples
            concrete_examples = examples - generic_format_tokens
            assert concrete_examples.isdisjoint(gold), concrete_examples & gold


def test_crashes_and_macro(tmp_path):
    folders = []
    for i, view in enumerate(["a", "a", "b", "b"]):
        p = tmp_path/str(i)
        folders.append(p)
        write_json(p/"run.json", dict(model="fixture", task_id="test", view_id=view))
        if i != 1:
            write_json(p/"scores.json", {"score": 1.})
        if i == 0:
            write_json(p/"metrics.json", {"finished": False})
    result = compare(folders, tmp_path)
    assert [r["status"] for r in result["attempts"]].count("crashed") == 2
    assert [r["mean"] for r in result["groups"]] == [0, 1]
    assert result["models"][0]["macro_mean"] == .5


def test_compare_separates_modes_even_for_unfinished_attempts(tmp_path):
    folders = []
    for i, mode in enumerate(["offline_deterministic_only", "dual_judge", "dual_judge"]):
        folder = tmp_path/str(i)
        folders.append(folder)
        write_json(folder/"run.json", dict(model="fixture", task_id="test", view_id="a"))
        write_json(folder/"scores.json", dict(evaluation_mode=mode, score=1.))
        write_json(folder/"metrics.json", dict(finished=i != 2))
    result = compare(folders, tmp_path)
    for key, column in [("groups", "mean"), ("models", "macro_mean")]:
        assert {r["evaluation_mode"]: (r["runs"], r[column]) for r in result[key]} == {
            "offline_deterministic_only": (1, 1.), "dual_judge": (2, .5)}
    assert result["attempts"][-1]["status"] == "crashed"


def test_tools_paging_and_sql(tmp_path):
    docs = evidence(task_dir("L-28-01"), "view_b")
    name = "documents/"+next(iter(docs))
    tools = ToolExecutor(docs, tmp_path, "test.docx")
    page = tools.read(name, limit=2)
    assert page["total_spans"] == 27827 and page["truncated"] and page["next_offset"] == 2
    found = tools.grep("2019-07", pattern=name, limit=2)
    assert found["total_matches"] == 27826 and found["truncated"] and found["returned"] == 2
    assert tools.query_csv(name, "SELECT * FROM data", limit=3)["truncated"]
    sql = 'WITH early AS (SELECT * FROM data) SELECT count(*) FROM early JOIN "ESI_02_crm_tz_enrichment" USING ("CALL ID", salesforce_id)'
    assert tools.query_csv(name, sql)["rows"][0][0] == 1190
    for bad in ["COPY data TO 'x'", "SELECT 1; DROP TABLE data", "SELECT * FROM read_csv('x')",
                "PRAGMA version", "SELECT * FROM '/etc/passwd'", "WITH a AS (SELECT 1) DELETE FROM data"]:
        with pytest.raises(ValueError):
            tools.query_csv(name, bad)
