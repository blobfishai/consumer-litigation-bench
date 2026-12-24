from collections import Counter
import re

import pytest
from pydantic import ValidationError

from lab_core.paths import LAB_ROOT, is_harbor_task, read_json, task_dirs, vault_manifest_path
from lab_core.schema import spec, Verdict
from lab_core.tools.filesystem import evidence
from lab_core.evaluation.deterministic import oracle_dir
from lab_core.tools.docx_xml import work_product


def test_task_inventory():
    dirs = task_dirs()
    assert len(dirs) in (50, 1000), f"Expected 50 public or 1000 full-vault tasks, got {len(dirs)}"
    categories = {spec(path).category for path in dirs}
    wings = {spec(path).wing for path in dirs}
    assert len(categories) == 50
    assert len(wings) == 8
    flagship_counts = {
        "L-02-01": 14, "L-07-01": 11, "L-13-01": 3, "L-23-01": 2,
        "L-28-01": 1, "L-35-01": 21, "L-42-01": 20, "L-50-01": 6,
    }
    for path in dirs:
        cfg = spec(path)
        if is_harbor_task(path):
            assert path.name == cfg.task_id
            assert (path / "task.toml").is_file()
            assert (path / "instruction.md").is_file()
            assert (path / "environment" / "Dockerfile").is_file()
            assert (path / "environment" / "world.py").is_file()
            assert (path / "environment" / "tool").is_file()
            assert (path / "environment" / "entrypoint.sh").is_file()
            assert (path / "environment" / "world_config.json").is_file()
            assert (path / "environment" / "documents").is_dir()
            assert (path / "tests" / "test.sh").is_file()
            assert (path / "tests" / "documents_sha256.json").is_file()
            assert (path / "solution" / "solve.sh").is_file()
            # Harbor isolation invariant: zero oracle/grader/spec/rollout files inside environment/
            env_names = {p.name for p in (path / "environment").rglob("*")}
            assert not (env_names & {"task.json", "verdict.json", "gold_evidence.json", "oracle", "mutations", "rollouts", "build.json"})
        else:
            assert (cfg.wing, cfg.category, cfg.task_slug) == path.parts[-3:]
        assert "open-house" not in cfg.task_slug.lower()
        ev = evidence(path)
        if cfg.task_id in flagship_counts:
            assert len(ev) == flagship_counts[cfg.task_id]
        else:
            assert len(ev) >= 1
        assert len(cfg.criteria) >= 6
        assert cfg.schema_version == "2.0.0"


def test_packet_inventory(packet):
    task, view = packet
    cfg = spec(task)
    contract = cfg.view_contracts[view]
    folder = oracle_dir(task, view)
    v = Verdict.model_validate_json((folder/"verdict.json").read_bytes())
    assert v.task_id == cfg.task_id
    with pytest.raises(ValidationError):
        Verdict.model_validate(dict(v.model_dump(), view_id=view))
    assert v.findings.keys() == {c.key for c in contract.deterministic_checks}
    gold = read_json(folder/"gold_evidence.json")
    assert gold.keys() == set(contract.citation_rule.required_claim_keys)
    files = evidence(task, view)
    for values in gold.values():
        assert values and all(g["file"] in files and g["must_contain_any"] and g["locators"] for g in values)
    paragraphs, tables = work_product((folder/cfg.deliverable).read_bytes())
    assert tables and len(" ".join(paragraphs + [r for t in tables for r in t]).split()) >= 1000


def test_vault_commitments():
    private = read_json(vault_manifest_path())
    catalog = read_json(LAB_ROOT/"estate_catalog_public.json")
    commitments = read_json(LAB_ROOT/"source_commitments.json")
    assert len(private) == len({t["sha256"] for t in private}) == 950
    assert set(Counter(t["category"] for t in private).values()) == {19}
    assert len({t["category"] for t in private}) == 50
    assert all(t["split"] == "PRIVATE" and re.fullmatch("[0-9a-f]{64}", t["sha256"])
               and t["sha256"] == commitments[t["task_id"]]["sha256"]
               and t["file_count"] == t["file_hash_count"] for t in private)
    assert len(catalog) == len({t["task_id"] for t in catalog}) == 1000
    assert sum(t["split"] == "PUBLIC" for t in catalog) == 50
    assert sum(t["runnable"] for t in catalog) == 1000
    assert Counter(t["partition_mode"] for t in catalog) == {
        "disjoint-unique-files": 840, "disjoint-container-shard": 160}
    assert {t["task_id"] for t in private} == {t["task_id"] for t in catalog if t["split"] == "PRIVATE"}
    assert all(t["sample_path_1"].startswith("vault://") for t in catalog)
    assert not any("primary_files" in t or "shard_spec" in t for t in catalog)
    token = spec(task_dirs()[0]).canary
    assert all(t["canary"] == token for t in catalog)
    for group, count in [([".mp4"], 37), ([".wav", ".mp3", ".m4a"], 79), ([".csv"], 157),
                         ([".pdf"], 511), ([".ppt", ".pptx"], 124), ([".png", ".jpg", ".jpeg"], 173)]:
        assert sum(bool(set(t["formats"]) & set(group)) for t in catalog) == count
