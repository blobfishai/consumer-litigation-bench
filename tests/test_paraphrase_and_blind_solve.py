import json

from lab_core.evaluation.controls import paraphrase, reference
from lab_core.evaluation.scoring import score_submission
from lab_core.harness.agent_loop import assignment
from lab_core.schema import spec


def test_paraphrase_and_exposed_vocabulary(packet):
    task, view = packet
    source, doc = reference(task, view)
    altered = paraphrase(task, view, source)
    result = score_submission(task, altered, doc, view, offline=True)
    assert result["all_pass"] and result["deterministic_score"] == result["grounding_score"] == 1
    assert result["overall_score"] is result["rubric"] is result["rubric_score"] is None
    cfg = spec(task)
    prompt = assignment(cfg, view)
    import re
    for private in ["view_id", "view_b", "view_a_base", "gold_evidence", "required_ids",
                    "oracle/", "mutations/"]:
        assert not re.search(rf"(?<![a-z0-9_]){re.escape(private)}(?![a-z0-9_])", prompt), f"Leaked {private!r}"
    contract = json.loads(prompt.splitlines()[-1])
    assert {c["key"] for c in contract["checks"]} == source["findings"].keys()

    def check_vocab(check, value):
        if check["kind"] == "object":
            assert check["fields"].keys() == value.keys()
            for k, v in value.items():
                check_vocab(check["fields"][k], v)
        if check["kind"] in {"id_set", "enum"} and "item_kind" not in check:
            choices = {x["id"] for x in contract["options"][check["key"]]}
            chosen = set(value) if isinstance(value, list) else {value}
            assert chosen < choices
    for check in contract["checks"]:
        check_vocab(check, source["findings"][check["key"]])


def test_categorical_controls_are_not_disclosed(packet):
    task, view = packet
    cfg = spec(task)
    contract = cfg.public_contract(view)
    assert all(o["label"] for group in contract["options"].values() for o in group)
    assert "criteria" not in contract and "counterfactual" not in contract
