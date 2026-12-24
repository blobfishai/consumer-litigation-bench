from collections import defaultdict
import csv
import re

import pytest

from lab_core.paths import task_dir
from lab_core.evaluation.counterfactual import verify
from lab_core.tools import spans
from lab_core.tools.filesystem import evidence
from lab_core.evaluation.dialer import dialer


@pytest.mark.parametrize("task_id", ["L-02-01", "L-07-01", "L-28-01"])
def test_counterfactual(task_id):
    assert verify(task_dir(task_id))


def test_five9_control_totals():
    main, zones = evidence(task_dir("L-28-01"), "view_b").values()
    counts = dialer(main, zones)
    assert counts == dict(total_rows=27826, system_dummy_rows=90, agent_handled_non_dummy_rows=21544,
                          agentless_non_dummy_rows=6192, autodial_system_rows=42,
                          autodial_non_dummy_rows=0, dnis=0, pre_0800_called_party_local_attempts=120,
                          hours=dict(agent_outbound_05=1, agent_outbound_06=302, agent_outbound_07=651,
                                     agent_manual_06=11, agent_manual_07=73,
                                     agentless_outbound_06=37, agentless_outbound_07=115))
    with main.open() as fp:
        rows = list(csv.DictReader(fp))
    assert all("Lending Tree" not in r["CAMPAIGN"] for r in rows)
    assert sum("PARTNER_" in r["CAMPAIGN"] for r in rows) == 17905
    assert all(r["DNIS"] == r["Lead ID"] == "" for r in rows)
    assert {r["TIMESTAMP"][:10] for r in rows} == {f"2019-07-{i:02}" for i in range(9, 13)}
    with zones.open() as fp:
        lookup = list(csv.DictReader(fp))
    assert len(lookup) == 1190 and sum(bool(r["salesforce_id"]) for r in lookup) == 1156
    distinct = defaultdict(set)
    for r in lookup:
        assert "CF_" not in str(r)
        if r["salesforce_id"]:
            distinct[r["salesforce_id"]].add(r["consumer_timezone"])
    assert len(distinct) == 642 and all(len(v) == 1 for v in distinct.values())


def test_execution_evidence_removed():
    paths = evidence(task_dir("L-07-01"), "view_b")
    assert set(paths) == {"EX_01.pdf", "EX_02.pdf", "EX_05.pdf", "EX_09_pre_execution.pdf", "EX_11.pdf"}
    assert len(spans(paths["EX_09_pre_execution.pdf"])) == 43
    for name, p in paths.items():
        text = " ".join(spans(p).values())
        # The declaration itself contains a denial and allegations about being pressed to sign.
        assert not re.search(r"(?i)\b(?:DocuSign|initials|notari\w*|digital signature|I did sign)\b", text)
        if name != "EX_01.pdf":
            assert not re.search(r"(?i)\bsign(?:ed|ing|ature)?\b", text)
