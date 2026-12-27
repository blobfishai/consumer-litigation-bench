"""Regression tests for `lab_core.privacy_audit_gate`.

Every unit test uses strictly synthetic fixtures (zero real secrets or names).
The tree integration tests verify that the gate FAILS on the pre-fix public tree
and PASSES cleanly on the fixed candidate set when paths are provided.
"""
from __future__ import annotations

import os
from pathlib import Path

import openpyxl
import pytest

from lab_core import pii_gate, privacy_audit_gate as pag


def _make_xlsx(path: Path, sheets: dict[str, list[list[str]]], *, creator: str = "") -> Path:
    wb = openpyxl.Workbook()
    first = True
    for title, rows in sheets.items():
        ws = wb.active if first else wb.create_sheet(title)
        ws.title = title
        first = False
        for row in rows:
            ws.append(row)
    if creator:
        wb.properties.creator = creator
        wb.properties.lastModifiedBy = creator
    wb.save(path)
    wb.close()
    return path


def test_catches_xlsx_adjacent_credential_and_passes_redacted(tmp_path: Path):
    bad = _make_xlsx(
        tmp_path / "bad.xlsx",
        {"Guide": [["Zoom Instructions:", "https://portal.meridiancap-example.test/ref-1"], ["Zoom PW:", "!abc=9!$"]]},
    )
    rules = {f.rule for f in pag.scan_file(bad)}
    assert "xlsx_adjacent_credential" in rules

    good = _make_xlsx(
        tmp_path / "good.xlsx",
        {"Guide": [["Zoom Instructions:", "https://portal.meridiancap-example.test/ref-1"], ["Zoom PW:", "[REDACTED-PASSCODE]"]]},
    )
    assert pag.scan_file(good) == []


def test_catches_unredacted_staff_header_names_next_to_surrogates(tmp_path: Path):
    bad = _make_xlsx(
        tmp_path / "staff.xlsx",
        {
            "Tracking": [
                ["", "Entity-0001", "Party-0002", "Alden Mercer", "Nadia Okafor", "TOTAL BALLS"],
                ["Day 1", "1", "2", "3", "4", "10"],
            ],
            "Roster": [
                ["SR. FUNDING ADVISORS", "Deals"],
                ["Party-1A2B", "3"],
                ["Entity-303D", "2"],
                ["Corinne Valdes", "4"],
            ],
        },
    )
    rules = {f.rule for f in pag.scan_file(bad)}
    assert "unredacted_staff_header_name" in rules
    assert "unredacted_staff_column_name" in rules

    good = _make_xlsx(
        tmp_path / "staff_ok.xlsx",
        {
            "Tracking": [
                ["", "Entity-0001", "Party-0002", "Party-STAFF-01", "Party-STAFF-02", "TOTAL BALLS"],
                ["Day 1", "1", "2", "3", "4", "10"],
            ],
            "Roster": [
                ["SR. FUNDING ADVISORS", "Deals"],
                ["Party-1A2B", "3"],
                ["Entity-303D", "2"],
                ["Party-STAFF-03", "4"],
            ],
        },
    )
    assert pag.scan_file(good) == []


def test_catches_partial_party_real_names_in_xlsx_and_csv(tmp_path: Path):
    bad_x = _make_xlsx(tmp_path / "hr.xlsx", {"Roster": [["Employee"], ["Party-1A2B, Clara"]]})
    assert "party_partial_real_name" in {f.rule for f in pag.scan_file(bad_x)}

    bad_c = tmp_path / "payroll.csv"
    bad_c.write_text('Name,Dept\n"Party-1A2B, Dorian",Sales\n', encoding="utf-8")
    assert "party_partial_real_name" in {f.rule for f in pag.scan_file(bad_c)}

    good_c = tmp_path / "payroll_ok.csv"
    good_c.write_text("Name,Dept\nParty-1A2B,Sales\n", encoding="utf-8")
    assert pag.scan_file(good_c) == []


def test_catches_non_neutral_office_metadata(tmp_path: Path):
    bad = _make_xlsx(tmp_path / "meta.xlsx", {"S1": [["A"], ["1"]]}, creator="Records Archive")
    assert "non_neutral_office_metadata" in {f.rule for f in pag.scan_file(bad)}


def test_catches_text_patterns_discovered_in_audit():
    samples = {
        "zoom_meeting_id": "Join Zoom Meeting\nMeeting ID: 812 3456 7890",
        "spoken_word_digits": "Call him at eight one eight five five five zero one nine nine.",
        "maiden_name_broad": "dependents none, mother maiden name, syntheticword",
        "credit_score_personal": "my credit score dropped from 780 to 695 last month",
        "lpoa_residing_address_broad": "I, ______, residing 1_2__3_4_ O__a_k_ S__t_r_e_e_t_ appoint",
        "esign_transaction_id": "Status: Signed Transaction ID: XSPVCG1234K5I69",
        "salesforce_id_broad": "Conversation,a451V0000009AB1QAM",
        "spelled_state_zip_real": "Mail Stop: Columbus, Ohio 43219",
        "state_case_number_broad": "Case No.: 22CV099999",
        "live_cmecf_stamp": "Document 98 08/04/25 Page 1 of 6 Page ID #:278",
        "confidential_settlement_or_docket": "CONFIDENTIAL SETTLEMENT AGREEMENT AND RELEASE OF ALL CLAIMS",
        "brand_pun_tember": "Testtember Spiff Challenge",
        "unredacted_signature_name": "Thanks,\nMaren HaleAccount Manager\nPartner Corp",
    }
    for expected_rule, text in samples.items():
        found = {f.rule for f in pag.scan_text(text, "synthetic.txt", "line:1")}
        assert expected_rule in found, f"Missed {expected_rule}"

    # Verify neutral/redacted controls do NOT trigger
    clean = (
        "September Challenge. California 00000. Transaction ID: [REDACTED]. "
        "mother maiden name [REDACTED_SECURITY_QA]. Minimum credit score of " + "680. "
        "Party-ACCTMGR Account Manager."
    )
    assert pag.scan_text(clean, "clean.txt", "line:1") == []


def test_catches_false_clearance_claim_and_hardcoded_brand_regex(tmp_path: Path):
    lic = tmp_path / "DATA_LICENSE.md"
    lic.write_text("Cleared for release (DEC-GATE-0-C1: COUNSEL_CLEARED_RELEASE)\n", encoding="utf-8")
    assert "false_counsel_clearance_claim" in {f.rule for f in pag.scan_file(lic)}

    code = tmp_path / "scanner.py"
    rule_key = "acme_" + "brand"
    code.write_text(f'RULES = {{"{rule_key}": re.compile(r"x")}}\n', encoding="utf-8")
    assert "hardcoded_brand_regex_in_code" in {f.rule for f in pag.scan_file(code)}

    # Verify our own lab_core/pii_gate.py no longer embeds hardcoded partner regex
    pg_path = Path(pii_gate.__file__).resolve()
    assert pag.scan_file(pg_path) == []


def test_old_tree_fails_and_candidate_passes():
    """Verify gate catches real findings on the pre-fix public tree and passes on out/candidate."""
    old_env = os.getenv("PRIVACY_AUDIT_OLD_TREE")
    cand_env = os.getenv("PRIVACY_AUDIT_CANDIDATE_TREE")
    if not (old_env and cand_env):
        pytest.skip("Set PRIVACY_AUDIT_OLD_TREE and PRIVACY_AUDIT_CANDIDATE_TREE to run tree checks")

    old_root = Path(old_env)
    cand_root = Path(cand_env)
    assert old_root.is_dir() and cand_root.is_dir()

    old_findings = pag.scan_tree(old_root, skip_rollouts=True)
    old_rules = {f.rule for f in old_findings}
    for required in {
        "xlsx_adjacent_credential",
        "unredacted_staff_header_name",
        "unredacted_staff_column_name",
        "unredacted_staff_pptx_table_name",
        "unredacted_signature_name",
        "brand_pun_tember",
        "zoom_meeting_id",
        "spoken_word_digits",
        "maiden_name_broad",
        "lpoa_residing_address_broad",
        "esign_transaction_id",
        "salesforce_id_broad",
        "spelled_state_zip_real",
        "state_case_number_broad",
        "live_cmecf_stamp",
        "confidential_settlement_or_docket",
        "party_partial_real_name",
        "non_neutral_office_metadata",
        "false_counsel_clearance_claim",
        "hardcoded_brand_regex_in_code",
        "specimen_docket_png",
    }:
        assert required in old_rules, f"Expected gate to catch {required} on old tree"

    cand_findings = pag.scan_tree(cand_root, skip_rollouts=False)
    assert cand_findings == [], f"Candidate tree still has privacy findings: {cand_findings[:10]}"
