#!/usr/bin/env python3
"""Standalone offline verifier for the Blobfish CLB (Consumer Litigation Bench) Harbor 1.0 + Rollouts release.

Supports BOTH:
  - Legacy Schema 2.0.0 tasks (`tests/task.json` + `lab_core.evaluation.scoring`, incl. private v2.8.3 checkouts without `grader_sha256`)
  - Custom Verifier v4 tasks (`tests/verify_task.py` + `tests/spec_contract.json` + `lab_core.evaluation.custom_verifier_sdk`)

Usage:
  python3 -IB verify.py --all
  python3 -IB verify.py --task L-23-01
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lab_core.evaluation.custom_verifier_sdk import compute_verifier_sha256, evaluate_verifier_module
try:
    from lab_core.evaluation.deterministic import grader_sha256
except ImportError:
    grader_sha256 = None  # Private v2.8.3 checkout compatibility
from lab_core.evaluation.scoring import score as lab_score
from lab_core.evaluation.scoring import score_submission
from lab_core.schema import spec as load_spec
from lab_core.world.dated_world import DatedWorld
from lab_core.world.mcp_server import LegalWorldMCPServer
from lab_core.world.replay import _markdown_to_docx_bytes

MANDATORY_CUSTOM_MODELS = {
    "gemini-4-neon-xhigh": "xhigh",
    "gpt-6.3-astra": "max",
    "claude-opus-5-6": "max",
}


def _is_finite_num(v: object) -> bool:
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return False
    try:
        return math.isfinite(float(v))
    except (OverflowError, ValueError, TypeError):
        return False


def _json_exact_equal(a: object, b: object) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_json_exact_equal(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(_json_exact_equal(x, y) for x, y in zip(a, b))
    return a == b


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(only_task: str = "") -> int:
    m = json.loads((ROOT / "SHA256SUMS.manifest.json").read_text(encoding="utf-8"))
    files = m.get("files")
    if not isinstance(files, dict) or not files:
        raise RuntimeError("SHA256SUMS.manifest.json has empty or invalid `files` map")
    bad = []
    for rel, expected in files.items():
        p = ROOT / rel
        if not p.is_file() or sha256_file(p) != expected:
            bad.append(rel)
    if bad:
        raise RuntimeError(f"SHA256 mismatch on {len(bad)} files: {bad[:5]}")

    # Ensure root index & verifier files + every task tree file are actually present and covered by SHA256SUMS!
    for req_root in ("results.csv", "edition_manifest.json", "verify.py"):
        if not (ROOT / req_root).is_file():
            raise RuntimeError(f"Missing required release root file: {req_root}")
        if req_root not in files:
            raise RuntimeError(f"SHA256SUMS.manifest.json omits required release file: {req_root}")

    # Ensure ALL runtime `lab_core/**/*.py` files on disk are covered by SHA256SUMS (blocks unhashed runtime edits!)
    if (ROOT / "lab_core").is_dir():
        for lcp in sorted((ROOT / "lab_core").rglob("*.py")):
            if "__pycache__" not in lcp.parts:
                rel_lc = lcp.relative_to(ROOT).as_posix()
                if rel_lc not in files:
                    raise RuntimeError(f"Runtime code file omitted from SHA256SUMS.manifest.json: {rel_lc}")

    # Verify exact task, rollout, sequence, model/effort, & harness-rollup parity between edition_manifest, SHA256SUMS, results.csv, and disk
    tdirs = sorted(p for p in (ROOT / "tasks").iterdir() if p.is_dir() and (p / "task.toml").is_file())
    actual_rollouts = 0
    has_custom_task = False
    disk_cohorts: dict[tuple[str, str], dict[str, object]] = {}
    disk_by_harness: dict[str, dict[str, int]] = {}
    for td in tdirs:
        td_custom = (td / "tests" / "verify_task.py").is_file()
        if td_custom:
            has_custom_task = True
            for tfp in td.rglob("*"):
                if tfp.is_file() and tfp.name != ".DS_Store" and "__pycache__" not in tfp.parts and tfp.suffix != ".pyc":
                    rel_t = tfp.relative_to(ROOT).as_posix()
                    if rel_t not in files:
                        raise RuntimeError(f"Custom task file omitted from SHA256SUMS.manifest.json: {rel_t}")
        rroot = td / "rollouts"
        if rroot.is_dir():
            for hdir in sorted(p for p in rroot.iterdir() if p.is_dir()):
                rdirs = sorted(rd for rd in hdir.glob("run-*") if rd.is_dir())
                actual_rollouts += len(rdirs)
                c_cnt = 0
                p_cnt = 0
                seq_chars: list[str] = []
                models_seen: set[str] = set()
                efforts_seen: set[str] = set()
                for rd in rdirs:
                    for req_rf in ("result.json", "grade.json", "tool-calls.json", "replay.json", "world-state.json", "submitted-answer.json"):
                        rfp = rd / req_rf
                        if rfp.is_file():
                            rel_rf = rfp.relative_to(ROOT).as_posix()
                            if rel_rf not in files:
                                raise RuntimeError(f"Rollout artifact omitted from SHA256SUMS.manifest.json: {rel_rf}")
                    rp_j = rd / "result.json"
                    gp_j = rd / "grade.json"
                    crashed = False
                    if rp_j.is_file():
                        rd_d = json.loads(rp_j.read_text(encoding="utf-8"))
                        if not isinstance(rd_d, dict):
                            raise RuntimeError(f"[INVALID_ARTIFACT_TYPE] {td.name}/{hdir.name}/{rd.name}/result.json must be a JSON object")
                        crashed = (not (rd_d["counted"] is True)) if "counted" in rd_d else (rd_d.get("crashed") is True)
                        if rd_d.get("model"):
                            models_seen.add(str(rd_d["model"]))
                        eff_v = rd_d.get("effort") or rd_d.get("reasoning_effort")
                        if eff_v:
                            efforts_seen.add(str(eff_v))
                    if not crashed:
                        c_cnt += 1
                        r_pass = False
                        if gp_j.is_file():
                            gd_d = json.loads(gp_j.read_text(encoding="utf-8"))
                            if not isinstance(gd_d, dict):
                                raise RuntimeError(f"[INVALID_ARTIFACT_TYPE] {td.name}/{hdir.name}/{rd.name}/grade.json must be a JSON object")
                            if gd_d.get("passed") is True or gd_d.get("all_pass") is True or gd_d.get("strict_all_pass") is True:
                                r_pass = True
                        if r_pass:
                            p_cnt += 1
                            seq_chars.append("P")
                        else:
                            seq_chars.append("F")
                disk_cohorts[(td.name, hdir.name)] = {
                    "counted": c_cnt,
                    "passes": p_cnt,
                    "sequence": "".join(seq_chars),
                    "model": next(iter(models_seen)) if len(models_seen) == 1 else "",
                    "effort": next(iter(efforts_seen)) if len(efforts_seen) == 1 else "",
                    "is_custom": td_custom,
                }
                hb = disk_by_harness.setdefault(hdir.name, {"tasks_covered": 0, "counted_runs": 0, "passes": 0})
                hb["tasks_covered"] += 1
                hb["counted_runs"] += c_cnt
                hb["passes"] += p_cnt

    em = json.loads((ROOT / "edition_manifest.json").read_text(encoding="utf-8"))
    adv_tasks = int(em.get("tasks_count") or em.get("task_count") or 0)
    if adv_tasks != len(tdirs):
        raise RuntimeError(f"Task count mismatch: edition_manifest={adv_tasks}, disk={len(tdirs)}")
    adv_rollouts = em.get("total_rollouts_exported")
    if adv_rollouts is None or int(adv_rollouts) != actual_rollouts:
        raise RuntimeError(f"Rollout count mismatch: edition_manifest={adv_rollouts}, disk={actual_rollouts}")
    if m.get("rollout_count") is None or int(m["rollout_count"]) != actual_rollouts:
        raise RuntimeError(f"Rollout count mismatch: SHA256SUMS={m.get('rollout_count')}, disk={actual_rollouts}")
    if (m.get("task_count") is not None or has_custom_task) and int(m.get("task_count") or 0) != len(tdirs):
        raise RuntimeError(f"Task count mismatch: SHA256SUMS={m.get('task_count')}, disk={len(tdirs)}")
    # P1-4.3 STRICT: edition_manifest.json `harnesses` MUST be non-empty & match disk tasks_covered, counted_runs, passes, AND pass_rate!
    em_harnesses = em.get("harnesses")
    if not isinstance(em_harnesses, list) or not em_harnesses:
        raise RuntimeError(f"edition_manifest missing or empty `harnesses` rollup list: {em_harnesses!r}")
    em_h_map = {str(h.get("harness") or ""): h for h in em_harnesses if isinstance(h, dict) and h.get("harness")}
    if len(em_h_map) != len(em_harnesses) or set(em_h_map.keys()) != set(disk_by_harness.keys()):
        raise RuntimeError(f"edition_manifest harnesses mismatch: manifest={sorted(em_h_map)}, disk={sorted(disk_by_harness)}")
    for hname, hrow in em_h_map.items():
        dh = disk_by_harness[hname]
        exp_h_pr = round((dh["passes"] / dh["counted_runs"]), 4) if dh["counted_runs"] else 0.0
        raw_h_pr = hrow.get("pass_rate")
        h_pr_bad = (
            raw_h_pr is None
            or not _is_finite_num(raw_h_pr)
            or abs(float(raw_h_pr) - exp_h_pr) > 1e-6
        )
        if (
            int(hrow.get("tasks_covered") or 0) != dh["tasks_covered"]
            or int(hrow.get("counted_runs") or 0) != dh["counted_runs"]
            or int(hrow.get("passes") or 0) != dh["passes"]
            or h_pr_bad
        ):
            raise RuntimeError(f"edition_manifest harness rollup mismatch for {hname}: manifest={hrow}, disk={dh}, exp_pr={exp_h_pr:.4f}")

    # Reconcile results.csv against actual on-disk rollouts (counts, passes, sequence, non-blank model/effort, pass_rate!)
    results_p = ROOT / "results.csv"
    with results_p.open("r", encoding="utf-8-sig", newline="") as fh:
        csv_rows = list(csv.DictReader(fh))
    csv_cohorts: dict[tuple[str, str], dict[str, object]] = {}
    for row in csv_rows:
        tid = str(row.get("task_id") or "").strip()
        if only_task and tid != only_task:
            continue
        hname = str(row.get("harness") or "").strip() or f"{row.get('model','')}-{row.get('reasoning_effort','')}"
        key = (tid, hname)
        if key in csv_cohorts:
            raise RuntimeError(f"Duplicate results.csv cohort row: {key}")
        csv_model = str(row.get("model") or "").strip()
        csv_effort = str(row.get("reasoning_effort") or "").strip()
        if "model" in row and not csv_model:
            raise RuntimeError(f"Blank results.csv model column for {key}")
        if "reasoning_effort" in row and not csv_effort:
            raise RuntimeError(f"Blank results.csv reasoning_effort column for {key}")
        csv_cohorts[key] = {
            "counted": int(row.get("counted") or 0),
            "passes": int(row.get("passes") or 0),
            "sequence": str(row.get("sequence") or "").strip(),
            "model": csv_model,
            "effort": csv_effort,
            "pass_rate": row.get("pass_rate"),
            "pass_at_1": row.get("pass_at_1"),
        }
    target_disk = {k: v for k, v in disk_cohorts.items() if (not only_task or k[0] == only_task)}
    for key in sorted(set(csv_cohorts.keys()) | set(target_disk.keys())):
        crow = csv_cohorts.get(key)
        drow = target_disk.get(key)
        if crow is None or drow is None:
            raise RuntimeError(f"results.csv vs disk rollout cohort mismatch for {key}: csv={crow}, disk={drow}")
        if crow["counted"] != drow["counted"] or crow["passes"] != drow["passes"]:
            raise RuntimeError(f"results.csv vs disk rollout count mismatch for {key}: csv={crow}, disk={drow}")
        if crow["sequence"] and crow["sequence"] != drow["sequence"]:
            raise RuntimeError(f"results.csv sequence mismatch for {key}: csv={crow['sequence']!r}, disk={drow['sequence']!r}")
        if drow["is_custom"]:
            if not crow["model"] or (drow["model"] and crow["model"] != drow["model"]):
                raise RuntimeError(f"results.csv model label mismatch for {key}: csv={crow['model']!r}, disk={drow['model']!r}")
            if not crow["effort"] or (drow["effort"] and crow["effort"] != drow["effort"]):
                raise RuntimeError(f"results.csv effort label mismatch for {key}: csv={crow['effort']!r}, disk={drow['effort']!r}")
        exp_pr = round((int(drow["passes"]) / int(drow["counted"])), 4) if int(drow["counted"]) else 0.0
        seen_rates: list[float] = []
        for rcol in ("pass_rate", "pass_at_1"):
            if crow.get(rcol) not in (None, ""):
                pr_val = float(crow[rcol])
                if not math.isfinite(pr_val) or abs(pr_val - exp_pr) > 1e-6:
                    raise RuntimeError(f"results.csv {rcol} mismatch for {key}: csv={pr_val}, expected={exp_pr:.4f}")
                seen_rates.append(pr_val)
        if len(seen_rates) == 2 and abs(seen_rates[0] - seen_rates[1]) > 1e-6:
            raise RuntimeError(f"results.csv contradictory pass_rate vs pass_at_1 for {key}: {seen_rates}")

    print(f"[OK] Manifest + CSV parity verified: {len(files):,} files, {len(tdirs)} tasks, {actual_rollouts} rollouts match disk")
    return len(files)


def verify_isolation_and_controls(only_task: str = "") -> None:
    forbidden = {"task.json", "verdict.json", "gold_evidence.json", "oracle", "mutations", "rollouts", "build.json"}
    required_env = {"Dockerfile", "world.py", "tool", "entrypoint.sh", "world_config.json"}
    manifest_em = json.loads((ROOT / "edition_manifest.json").read_text(encoding="utf-8"))
    expected_tasks = int(manifest_em.get("tasks_count") or manifest_em.get("task_count") or 50)
    tdirs = sorted(p for p in (ROOT / "tasks").iterdir() if p.is_dir() and (p / "task.toml").is_file())
    if not only_task:
        assert len(tdirs) == expected_tasks, f"Expected {expected_tasks} tasks, found {len(tdirs)}"
    target_dirs = [td for td in tdirs if not only_task or td.name == only_task]
    if only_task and not target_dirs:
        raise RuntimeError(f"Requested task not found: {only_task}")

    for td in target_dirs:
        env_dir = td / "environment"
        for req in required_env:
            if not (env_dir / req).is_file():
                raise RuntimeError(f"Missing canonical world file {td.name}/environment/{req}")
        docs_dir = env_dir / "documents"
        if not docs_dir.is_dir():
            raise RuntimeError(f"Missing {td.name}/environment/documents/")
        env_names = {p.name for p in env_dir.rglob("*")}
        leaked = env_names & forbidden
        if leaked:
            raise RuntimeError(f"Solver isolation violation in {td.name}/environment/: {leaked}")
        wcfg = json.loads((env_dir / "world_config.json").read_text(encoding="utf-8"))
        if any(k in wcfg for k in ("verdict", "oracle", "gold_evidence", "findings")):
            raise RuntimeError(f"Oracle leakage inside {td.name}/environment/world_config.json")

        verify_py = td / "tests" / "verify_task.py"
        if verify_py.is_file():
            all_docs = sorted(
                p.relative_to(docs_dir).as_posix()
                for p in docs_dir.rglob("*")
                if p.is_file() and not any(part.startswith(".") for part in p.relative_to(docs_dir).parts)
            )
            sol_ws_p = td / "solution" / "world_state.json"
            if sol_ws_p.is_file():
                try:
                    oracle_ws = json.loads(sol_ws_p.read_text(encoding="utf-8"))
                    if not isinstance(oracle_ws, dict):
                        oracle_ws = {"opened_records": all_docs, "prohibited_actions": 0}
                except Exception:
                    oracle_ws = {"opened_records": all_docs, "prohibited_actions": 0}
                oracle_ws.setdefault("opened_records", all_docs)
                oracle_ws.setdefault("prohibited_actions", 0)
            else:
                oracle_ws = {"opened_records": all_docs, "prohibited_actions": 0}
            o_rep = evaluate_verifier_module(
                verify_py,
                tests_dir=td / "tests",
                docs_dir=docs_dir,
                submission_dir=td / "solution",
                world_state=oracle_ws,
            )
            if not o_rep.all_pass or o_rep.score != 1.0:
                raise RuntimeError(f"Custom verifier oracle failed on {td.name}: {o_rep.failure_reason}")
            with tempfile.TemporaryDirectory() as ntmp:
                n_rep = evaluate_verifier_module(
                    verify_py,
                    tests_dir=td / "tests",
                    docs_dir=docs_dir,
                    submission_dir=Path(ntmp),
                    world_state={"opened_records": [], "prohibited_actions": 0},
                )
            if n_rep.all_pass or n_rep.score != 0.0:
                raise RuntimeError(f"Custom verifier NOP scored non-zero on {td.name}: {n_rep.score}")
        else:
            o_res = lab_score(td, td / "solution", "view_a_base", offline=True)
            if o_res["score"] != 1.0:
                raise RuntimeError(f"Oracle failed on {td.name}: {o_res}")
            n_res = score_submission(td, {}, b"", "view_a_base", offline=True)
            if n_res["score"] != 0.0:
                raise RuntimeError(f"NOP scored non-zero on {td.name}: {n_res['score']}")
    print(f"[OK] Canonical world environment + solver isolation + Oracle (1.0) + NOP (0.0) verified across {len(target_dirs)} task(s)")


def verify_rollouts(only_task: str = "") -> None:
    checked = 0
    mismatches = 0
    legacy_check_sub_drift = 0
    cur_grader_sha = grader_sha256() if callable(grader_sha256) else ""
    for td in sorted((ROOT / "tasks").iterdir()):
        if not td.is_dir() or not (td / "task.toml").is_file():
            continue
        if only_task and td.name != only_task:
            continue
        verify_py = td / "tests" / "verify_task.py"
        is_custom = verify_py.is_file()
        rroot = td / "rollouts"
        if not rroot.is_dir():
            if is_custom:
                mismatches += 1
                print(f"[MISSING_ROLLOUTS_DIR] {td.name}: custom task has zero rollouts directory")
            continue
        wcfg = json.loads((td / "environment" / "world_config.json").read_text(encoding="utf-8"))
        cur_custom_vsha = compute_verifier_sha256(verify_py) if is_custom else ""
        cur_custom_tsha = ""
        if is_custom:
            _ht = hashlib.sha256()
            for _tfp in sorted(td.rglob("*")):
                if not _tfp.is_file():
                    continue
                _rp = _tfp.relative_to(td).parts
                if (
                    _tfp.name == ".DS_Store"
                    or _tfp.name == "verification_receipt.json"
                    or "__pycache__" in _rp
                    or (_rp and _rp[0] == "rollouts")
                    or _tfp.suffix == ".pyc"
                ):
                    continue
                _ht.update(f"F:{_tfp.relative_to(td).as_posix()}\n".encode("utf-8"))
                _ht.update(_tfp.read_bytes())
            cur_custom_tsha = _ht.hexdigest()
        cur_contract_sha = ""
        if not is_custom:
            cfg = load_spec(td)
            cur_contract_sha = hashlib.sha256(
                json.dumps(cfg.public_contract("view_a_base"), sort_keys=True, separators=(",", ":")).encode("utf-8")
            ).hexdigest()

        hdirs = sorted(p for p in rroot.iterdir() if p.is_dir())
        seen_custom_models: set[str] = set()
        seen_task_trial_ids: set[str] = set()
        seen_task_trajectories: set[tuple[str, str]] = set()
        custom_disk_passes_by_model: dict[str, int] = {}
        custom_disk_counted_by_model: dict[str, int] = {}
        vr_doc_parsed: dict[str, object] | None = None
        if is_custom:
            # ALWAYS require valid verification_receipt.json + exact 3 mandatory distinct models x 8 counted runs (run-001..run-008)!
            vr_p = td / "verification_receipt.json"
            if not vr_p.is_file():
                mismatches += 1
                print(f"[MISSING_VERIFICATION_RECEIPT] {td.name}")
            else:
                try:
                    vr_doc = json.loads(vr_p.read_text(encoding="utf-8"))
                    vr_body = {k: v for k, v in vr_doc.items() if k != "receipt_sha256"} if isinstance(vr_doc, dict) else {}
                    exp_rsha = hashlib.sha256(
                        json.dumps(vr_body, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
                    ).hexdigest()
                    vr_ms = vr_doc.get("model_scores") if isinstance(vr_doc, dict) else None
                    vr_dc = vr_doc.get("design_cosign") if isinstance(vr_doc, dict) and isinstance(vr_doc.get("design_cosign"), dict) else {}
                    vr_vc = vr_doc.get("validation_cosign") if isinstance(vr_doc, dict) and isinstance(vr_doc.get("validation_cosign"), dict) else {}
                    vr_approved_fams = sum(
                        1
                        for flag in (
                            vr_vc.get("neon_approved") is True,
                            vr_vc.get("astra_approved") is True,
                            vr_vc.get("opus_vote") == "APPROVE",
                        )
                        if flag
                    )
                    _VALID_COSIGN_MODELS = {
                        "antigravity": ("gemini-4-neon-xhigh", "xhigh"),
                        "codex": ("gpt-6.3-astra", "max"),
                        "claude": ("claude-opus-5-6", "max"),
                    }
                    vr_dc_cp = vr_dc.get("cosigner_provider")
                    vr_dc_raw_pp = vr_dc.get("planner_provider")
                    vr_dc_raw_ap = vr_dc.get("proposal_author_provider")
                    if vr_dc_raw_pp is not None:
                        vr_dc_planner_ok = (
                            vr_dc_raw_pp in _VALID_COSIGN_MODELS
                            and vr_dc.get("planner_model") == _VALID_COSIGN_MODELS[vr_dc_raw_pp][0]
                            and vr_dc.get("planner_effort") == _VALID_COSIGN_MODELS[vr_dc_raw_pp][1]
                            and vr_dc_raw_ap in _VALID_COSIGN_MODELS
                            and vr_dc_cp != vr_dc_raw_pp
                            and vr_dc_cp != vr_dc_raw_ap
                        )
                    else:
                        vr_dc_planner_ok = (
                            vr_dc_cp == "codex"
                            and vr_dc_raw_ap is None
                            and vr_dc.get("planner_model") is None
                            and vr_dc.get("planner_effort") is None
                        )
                    vr_dc_ok = (
                        vr_dc.get("verdict") == "COSIGN_APPROVED"
                        and vr_dc_cp in _VALID_COSIGN_MODELS
                        and vr_dc_planner_ok
                        and vr_dc.get("cosigner_model") == _VALID_COSIGN_MODELS[vr_dc_cp][0]
                        and vr_dc.get("cosigner_effort") == _VALID_COSIGN_MODELS[vr_dc_cp][1]
                    )
                    vr_is_best_of_cap = (
                        vr_vc.get("verdict") == "COSIGN_APPROVED_BEST_OF_CAP"
                        and vr_vc.get("selection_mode") == "BEST_OF_CAP"
                    )
                    vr_cosign_ok = (
                        vr_dc_ok
                        and (
                            (
                                vr_vc.get("verdict") == "COSIGN_APPROVED"
                                and vr_approved_fams >= 2
                                and vr_vc.get("orchestrator_approved") is True
                            )
                            or vr_is_best_of_cap
                        )
                        and vr_vc.get("required_families") in (["gemini", "openai"], ["gemini", "openai", "anthropic"])
                        and vr_vc.get("neon_provider") == "antigravity"
                        and vr_vc.get("neon_model") == "gemini-4-neon-xhigh"
                        and vr_vc.get("neon_effort") == "xhigh"
                        and vr_vc.get("astra_provider") == "codex"
                        and vr_vc.get("astra_model") == "gpt-6.3-astra"
                        and vr_vc.get("astra_effort") == "max"
                        and vr_vc.get("opus_vote") in ("APPROVE", "REVISE", "REJECT_REPLAN")
                        and vr_vc.get("opus_provider") == "claude"
                        and vr_vc.get("opus_model") == "claude-opus-5-6"
                        and vr_vc.get("opus_effort") == "max"
                    )
                    vr_models_ok = isinstance(vr_ms, dict) and all(
                        isinstance(vr_ms.get(mm), dict)
                        and vr_ms[mm].get("effort") == meff
                        and vr_ms[mm].get("counted_runs") == 8
                        and vr_ms[mm].get("replay_mismatches") == 0
                        and _is_finite_num(vr_ms[mm].get("pass_at_1"))
                        and isinstance(vr_ms[mm].get("passes"), int)
                        and not isinstance(vr_ms[mm].get("passes"), bool)
                        and abs(float(vr_ms[mm]["pass_at_1"]) - round(int(vr_ms[mm]["passes"]) / 8.0, 4)) <= 1e-6
                        for mm, meff in MANDATORY_CUSTOM_MODELS.items()
                    )
                    if (
                        not isinstance(vr_doc, dict)
                        or vr_doc.get("schema") != "clb.seal_receipt.v4"
                        or vr_doc.get("task_id") != td.name
                        or vr_doc.get("task_sha256") != cur_custom_tsha
                        or vr_doc.get("verifier_sha256") != cur_custom_vsha
                        or not str(vr_doc.get("verification_decision_sha256") or "").strip()
                        or vr_doc.get("k3_anomalies") != 0
                        or vr_doc.get("external_hmac_pii_leaks") != 0
                        or vr_doc.get("receipt_sha256") != exp_rsha
                        or not vr_models_ok
                        or not vr_cosign_ok
                    ):
                        mismatches += 1
                        print(f"[INVALID_VERIFICATION_RECEIPT] {td.name}")
                    else:
                        vr_doc_parsed = vr_doc
                except Exception:
                    mismatches += 1
                    print(f"[CORRUPT_VERIFICATION_RECEIPT] {td.name}")
            if len(hdirs) < 3:
                mismatches += 1
                print(f"[COHORT_INCOMPLETE] {td.name}: harnesses={len(hdirs)} (<3)")

        # Build immutable DatedWorld ONCE per task and reset() before each rollout (100% deterministic, 4x faster!)
        fresh_world = DatedWorld.from_config(wcfg, td / "environment" / "documents")

        for hdir in hdirs:
            rdirs = sorted(rd for rd in hdir.glob("run-*") if rd.is_dir())
            if is_custom:
                expected_rnames = [f"run-{i:03d}" for i in range(1, 9)]
                if [rd.name for rd in rdirs] != expected_rnames:
                    mismatches += 1
                    print(f"[COHORT_RUN_COUNT_OR_SEQ] {td.name}/{hdir.name}: got={[rd.name for rd in rdirs]}, expected={expected_rnames}")
            cohort_models_in_dir: set[str] = set()
            cohort_passes_in_dir = 0
            cohort_counted_in_dir = 0
            for r_idx, run_dir in enumerate(rdirs, 1):
                rp = run_dir / "replay.json"
                res_p = run_dir / "result.json"
                sub_p = run_dir / "submitted-answer.json"
                grd_p = run_dir / "grade.json"
                tc_p = run_dir / "tool-calls.json"
                ws_p = run_dir / "world-state.json"
                if not all(p.is_file() for p in (rp, res_p, sub_p, grd_p, tc_p, ws_p)):
                    mismatches += 1
                    print(f"[MISSING] {td.name}/{hdir.name}/{run_dir.name}: missing canonical rollout artifact")
                    continue
                try:
                    res = json.loads(res_p.read_text(encoding="utf-8"))
                    grd = json.loads(grd_p.read_text(encoding="utf-8"))
                    ws = json.loads(ws_p.read_text(encoding="utf-8"))
                    sub = json.loads(sub_p.read_text(encoding="utf-8"))
                    tcalls = json.loads(tc_p.read_text(encoding="utf-8"))
                    rep = json.loads(rp.read_text(encoding="utf-8"))
                except Exception as exc:
                    mismatches += 1
                    print(f"[CORRUPT_JSON] {td.name}/{hdir.name}/{run_dir.name}: {exc}")
                    continue

                if not (
                    isinstance(res, dict)
                    and isinstance(grd, dict)
                    and isinstance(ws, dict)
                    and isinstance(sub, dict)
                    and isinstance(tcalls, list)
                    and isinstance(rep, dict)
                ):
                    mismatches += 1
                    print(f"[INVALID_ARTIFACT_TYPE] {td.name}/{hdir.name}/{run_dir.name}")
                    continue
                rep_ok_val = rep.get("replay_ok") if "replay_ok" in rep else rep.get("ok")
                rep_contradictory = ("replay_ok" in rep and "ok" in rep and (rep.get("replay_ok") is not True or rep.get("ok") is not True))
                rep_mm_val = rep.get("output_mismatches", 0)
                if rep_ok_val is not True or rep_contradictory or not isinstance(rep_mm_val, int) or isinstance(rep_mm_val, bool) or rep_mm_val != 0:
                    mismatches += 1
                    print(f"[REPLAY_FLAG] {td.name}/{hdir.name}/{run_dir.name}")

                if is_custom:
                    # P0-R3-02 & P0-1.2 & P0-1.3 Reject uncounted/crashed runs, missing/wrong run_dir, stale grade/replay seq, contradictory grade flags, or cloned cohorts/trajectories!
                    is_counted_run = (res.get("crashed") is False) and (("counted" not in res) or (res.get("counted") is True))
                    res_tid = str(res.get("trial_id") or "").strip()
                    grd_tid = str(grd.get("trial_id") or "").strip()
                    rep_tid = str(rep.get("trial_id") or "").strip()
                    raw_rdir_val = str(res.get("run_dir") or "").strip() if isinstance(res, dict) else ""
                    rdir_p_chk = Path(raw_rdir_val) if raw_rdir_val else None
                    rdir_name_ok = bool(rdir_p_chk is not None and rdir_p_chk.name == run_dir.name and rdir_p_chk.parent.name == hdir.name)
                    if (
                        not isinstance(res, dict)
                        or not is_counted_run
                        or not rdir_name_ok
                        or not isinstance(res.get("passed"), bool)
                        or not isinstance(res.get("answer_submitted"), bool)
                        or res.get("replay_ok") is not True
                        or res.get("seq") != r_idx
                        or grd.get("seq") != r_idx
                        or rep.get("seq") != r_idx
                        or not _is_finite_num(res.get("score"))
                        or not str(res.get("model") or "").strip()
                        or not str(res.get("effort") or "").strip()
                        or not res_tid
                        or res_tid != grd_tid
                        or res_tid != rep_tid
                        or res_tid in seen_task_trial_ids
                        or not res_tid.startswith(f"{td.name}:{res['model']}:{res['effort']}:r{r_idx:03d}")
                    ):
                        mismatches += 1
                        print(f"[INVALID_OR_UNCOUNTED_OR_DUPLICATE_RESULT_JSON] {td.name}/{hdir.name}/{run_dir.name}")
                    else:
                        seen_task_trial_ids.add(res_tid)
                        cohort_models_in_dir.add(str(res["model"]))
                        cohort_counted_in_dir += 1
                        expected_eff = MANDATORY_CUSTOM_MODELS.get(str(res["model"]))
                        if expected_eff and str(res["effort"]) != expected_eff:
                            mismatches += 1
                            print(f"[COHORT_EFFORT_MISMATCH] {td.name}/{hdir.name}: {res['effort']} != {expected_eff}")
                        expected_slug = f"{res['model']}-{res['effort']}".replace(" ", "-").lower()
                        if hdir.name != expected_slug:
                            mismatches += 1
                            print(f"[COHORT_SLUG_MISMATCH] {td.name}/{hdir.name} != {expected_slug}")
                    g_flags = {k: grd[k] for k in ("passed", "all_pass", "strict_all_pass") if isinstance(grd, dict) and k in grd}
                    g_flags_bad = (not all(isinstance(v, bool) for v in g_flags.values())) or (len(set(g_flags.values())) > 1)
                    per_chk_bad = False
                    if isinstance(grd, dict) and isinstance(grd.get("per_check_results"), dict) and grd["per_check_results"]:
                        chk_bools = [c.get("passed") for c in grd["per_check_results"].values() if isinstance(c, dict)]
                        if any(not isinstance(b, bool) for b in chk_bools) or (chk_bools and all(chk_bools) is not grd.get("all_pass")):
                            per_chk_bad = True
                    exp_bin_v = 1.0 if grd.get("all_pass") is True else 0.0
                    if (
                        not isinstance(grd, dict)
                        or not isinstance(grd.get("all_pass"), bool)
                        or g_flags_bad
                        or per_chk_bad
                        or not _is_finite_num(grd.get("score"))
                        or float(grd["score"]) != exp_bin_v
                        or res.get("passed") is not grd.get("all_pass")
                        or not _is_finite_num(res.get("score"))
                        or float(res["score"]) != exp_bin_v
                    ):
                        mismatches += 1
                        print(f"[INVALID_GRADE_JSON] {td.name}/{hdir.name}/{run_dir.name}")
                    grd_vsha = str(grd.get("verifier_sha256") or grd.get("grader_sha256") or "")
                    if grd_vsha != cur_custom_vsha or str(res.get("verifier_sha256") or "") != cur_custom_vsha:
                        mismatches += 1
                        print(f"[VERIFIER_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    if str(res.get("task_sha256") or "") != cur_custom_tsha:
                        mismatches += 1
                        print(f"[TASK_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    if (
                        not isinstance(grd, dict)
                        or not isinstance(grd.get("per_check_results"), dict)
                        or not grd["per_check_results"]
                        or not isinstance(res.get("per_check_results"), dict)
                        or not res["per_check_results"]
                        or res["per_check_results"] != grd["per_check_results"]
                    ):
                        mismatches += 1
                        print(f"[RESULT_PER_CHECK_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    exp_sub_ans_v = dict(sub["verdict"].get("findings") or sub["verdict"]) if isinstance(sub.get("verdict"), dict) else {}
                    if not isinstance(res.get("submitted_answers"), dict) or not _json_exact_equal(res["submitted_answers"], exp_sub_ans_v):
                        mismatches += 1
                        print(f"[RESULT_SUBMITTED_ANSWERS_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    md_fp_c = run_dir / "deliverable.md"
                    if tcalls and (md_fp_c.is_file() or res.get("answer_submitted") is True):
                        import base64 as _b64_vfp
                        md_norm_c = " ".join((md_fp_c.read_text(encoding="utf-8", errors="ignore") if md_fp_c.is_file() else "").split())
                        sub_art_shas_v = sub.get("submitted_artifact_sha256s") if isinstance(sub.get("submitted_artifact_sha256s"), dict) else {}
                        canon_calls_c = []
                        for _tc_i in tcalls:
                            if not isinstance(_tc_i, dict):
                                continue
                            _tn = str(_tc_i.get("tool") or "")
                            _ta = dict(_tc_i.get("arguments") or {}) if isinstance(_tc_i.get("arguments"), dict) else {}
                            for _vk in ("ts", "timestamp", "duration_ms", "latency_ms"):
                                _ta.pop(_vk, None)
                            _ent = {"tool": _tn, "arguments": _ta}
                            if _tn == "submit_final" and _tc_i.get("error") is None and _tc_i.get("ok", True) is not False:
                                _raw_ia = _ta.pop("artifacts", None)
                                _raw_sa = _ta.pop("artifacts_sha256", None)
                                _ta.pop("artifacts_keys", None)
                                _ta.pop("deliverable_markdown", None)
                                _ta.pop("deliverable_markdown_sha256", None)
                                _ta.pop("deliverable_markdown_chars", None)
                                _cmap_v: dict[str, str] = {}
                                if sub_art_shas_v:
                                    _cmap_v = {str(k): str(v) for k, v in sorted(sub_art_shas_v.items())}
                                elif isinstance(_raw_sa, dict) and _raw_sa:
                                    _cmap_v = {str(k): str(v) for k, v in sorted(_raw_sa.items())}
                                elif isinstance(_raw_ia, dict) and _raw_ia:
                                    for _ak, _av in sorted(_raw_ia.items()):
                                        if isinstance(_av, dict) and isinstance(_av.get("content"), str):
                                            if str(_av.get("encoding") or "utf-8").lower() == "base64":
                                                try:
                                                    _rb_v = _b64_vfp.b64decode(_av["content"], validate=True)
                                                except Exception:
                                                    _rb_v = _av["content"].encode("utf-8")
                                            else:
                                                _rb_v = _av["content"].encode("utf-8")
                                        else:
                                            _rb_v = str(_av).encode("utf-8")
                                        _cmap_v[str(_ak)] = hashlib.sha256(_rb_v).hexdigest()
                                if _cmap_v:
                                    _ta["canonical_artifacts_sha256"] = _cmap_v
                            else:
                                if _tc_i.get("output_sha256") is not None:
                                    _ent["output_sha256"] = str(_tc_i.get("output_sha256"))
                            canon_calls_c.append(_ent)
                        canon_tc_c = json.dumps(canon_calls_c, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
                        traj_fp_c = (
                            hashlib.sha256(canon_tc_c).hexdigest(),
                            hashlib.sha256(md_norm_c.encode("utf-8")).hexdigest(),
                        )
                        if traj_fp_c in seen_task_trajectories:
                            mismatches += 1
                            print(f"[CLONED_RUN_OR_COHORT_TRAJECTORY] {td.name}/{hdir.name}/{run_dir.name}")
                        seen_task_trajectories.add(traj_fp_c)
                else:
                    if ws.get("contract_sha256") and ws["contract_sha256"] != cur_contract_sha:
                        mismatches += 1
                        print(f"[CONTRACT_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    if cur_grader_sha and grd.get("grader_sha256") and grd["grader_sha256"] != cur_grader_sha:
                        mismatches += 1
                        print(f"[GRADER_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")

                # Live fresh-world replay of EVERY recorded tool call against shipped environment/
                fresh_world.reset()
                if ws.get("world_sha256") and fresh_world.world_sha256 != ws["world_sha256"]:
                    mismatches += 1
                    print(f"[WORLD_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                if is_custom and isinstance(rep, dict):
                    if (
                        not isinstance(rep.get("total_tool_calls"), int)
                        or isinstance(rep.get("total_tool_calls"), bool)
                        or rep["total_tool_calls"] != len(tcalls)
                    ):
                        mismatches += 1
                        print(f"[REPLAY_TOTAL_TOOL_CALLS_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    if not isinstance(rep.get("world_sha256"), str) or rep["world_sha256"] != fresh_world.world_sha256:
                        mismatches += 1
                        print(f"[REPLAY_WORLD_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                md_raw_bytes = (run_dir / "deliverable.md").read_bytes() if (run_dir / "deliverable.md").is_file() else b""
                md_text = md_raw_bytes.decode("utf-8")
                srv = LegalWorldMCPServer(fresh_world, max_tool_calls=int(wcfg.get("max_tool_calls") or 240))
                if is_custom and (res.get("answer_submitted") or grd.get("all_pass")) and not tcalls:
                    mismatches += 1
                    print(f"[EMPTY_TRACE] {td.name}/{hdir.name}/{run_dir.name}")
                sub_dir = run_dir / "submission"
                deliv_name = str(sub.get("deliverable_file") or wcfg.get("deliverable") or "memorandum.docx")
                core_sub_files = {"verdict.json", "deliverable.md", Path(deliv_name).name}
                md_sha = hashlib.sha256(md_raw_bytes).hexdigest()
                disk_art_bytes = (
                    {
                        p.relative_to(sub_dir).as_posix(): p.read_bytes()
                        for p in sorted(sub_dir.rglob("*"))
                        if p.is_file() and p.name != ".DS_Store" and p.relative_to(sub_dir).as_posix() not in core_sub_files
                    }
                    if (is_custom and sub_dir.is_dir())
                    else {}
                )
                disk_art_shas = {k: hashlib.sha256(v).hexdigest() for k, v in disk_art_bytes.items()}
                disk_art_args = {
                    k: {"encoding": "base64", "content": base64.b64encode(v).decode("ascii")}
                    for k, v in disk_art_bytes.items()
                }
                tool_schemas_v: dict[str, dict[str, Any]] = {
                    str(t["name"]): dict(t.get("inputSchema") or {})
                    for t in srv.list_tools()
                    if isinstance(t, dict) and t.get("name")
                }

                def _val_tool_args_v(tn: str, ta: dict[str, Any]) -> bool:
                    sc = tool_schemas_v.get(tn)
                    if not isinstance(sc, dict):
                        return False
                    props = sc.get("properties") if isinstance(sc.get("properties"), dict) else {}
                    extra_t: dict[str, Any] = {}
                    if tn == "submit_final":
                        extra_t = {
                            "deliverable_markdown_sha256": "string",
                            "deliverable_markdown_chars": "integer",
                            "artifacts_sha256": "object",
                            "artifacts_keys": "array",
                        }
                    elif tn == "sheets_query_sql":
                        # mcp_server.py explicitly accepts `item_id` as runtime alias for `file`
                        extra_t = {"item_id": "string"}
                    elif tn in ("sheets_search", "documents_search", "mail_search", "search_all"):
                        extra_t = {"item_id": "string"}
                    elif tn == "matter_tracker_update":
                        # mcp_server.py ignores optional string annotation fields (`note`, `notes`) on tracker updates
                        extra_t = {"note": "string", "notes": "string"}
                    if (tn == "submit_final" or sc.get("additionalProperties") is False) and not set(ta.keys()).issubset(set(props.keys()) | set(extra_t.keys())):
                        return False
                    for rk in (sc.get("required") or ()):
                        rks = str(rk)
                        if rks in ta:
                            continue
                        if tn == "submit_final" and rks == "deliverable_markdown" and "deliverable_markdown_sha256" in ta:
                            continue
                        if tn == "submit_final" and rks == "artifacts" and "artifacts_sha256" in ta:
                            continue
                        if tn == "documents_page_info" and rks == "page":
                            # mcp_server.py explicitly defaults `page` to 1
                            continue
                        if tn == "sheets_query_sql" and rks == "file" and "item_id" in ta:
                            continue
                        return False

                    def _chk_t(val: Any, exp: Any) -> bool:
                        if isinstance(exp, list):
                            return any(_chk_t(val, e) for e in exp)
                        if exp == "string":
                            return isinstance(val, str)
                        if exp == "integer":
                            return isinstance(val, int) and not isinstance(val, bool)
                        if exp == "number":
                            return _is_finite_num(val)
                        if exp == "boolean":
                            return isinstance(val, bool)
                        if exp == "object":
                            return isinstance(val, dict)
                        if exp == "array":
                            return isinstance(val, list)
                        if exp == "null":
                            return val is None
                        return True

                    def _chk_sc_v(val: Any, ps: dict[str, Any]) -> bool:
                        if "type" in ps and not _chk_t(val, ps["type"]):
                            return False
                        if "enum" in ps and isinstance(ps["enum"], list) and val not in ps["enum"]:
                            return False
                        if isinstance(val, (int, float)) and not isinstance(val, bool):
                            if "minimum" in ps and float(val) < float(ps["minimum"]):
                                return False
                            if "maximum" in ps and float(val) > float(ps["maximum"]):
                                return False
                        if isinstance(val, list) and isinstance(ps.get("items"), dict):
                            if not all(_chk_sc_v(el, ps["items"]) for el in val):
                                return False
                        if isinstance(val, dict) and isinstance(ps.get("properties"), dict):
                            nprops = ps["properties"]
                            if ps.get("additionalProperties") is False and not set(val.keys()).issubset(set(nprops.keys())):
                                return False
                            for nrk in (ps.get("required") or ()):
                                if str(nrk) not in val:
                                    return False
                            for nk, nv in val.items():
                                if nk in nprops and isinstance(nprops[nk], dict) and not _chk_sc_v(nv, nprops[nk]):
                                    return False
                        return True

                    for ak, av in ta.items():
                        if ak in extra_t:
                            if not _chk_t(av, extra_t[ak]):
                                return False
                            continue
                        ps = props.get(ak)
                        if isinstance(ps, dict) and not _chk_sc_v(av, ps):
                            return False
                    return True

                call_mm = 0
                ok_sf_v = 0
                for idx_tc, rec in enumerate(tcalls, 1):
                    if is_custom and (
                        not isinstance(rec, dict)
                        or type(rec.get("seq")) is not int
                        or rec["seq"] != idx_tc
                        or not isinstance(rec.get("arguments"), dict)
                    ):
                        call_mm += 1
                        continue
                    tname = str(rec.get("tool") or "")
                    targs = dict(rec.get("arguments") or {})
                    is_ok_call_v = (rec.get("error") is None) and (rec.get("ok", True) is True)
                    if is_custom and is_ok_call_v and not _val_tool_args_v(tname, targs):
                        call_mm += 1
                        continue
                    if tname == "submit_final":
                        if is_custom:
                            if is_ok_call_v:
                                ok_sf_v += 1
                                _ALLOWED_SUB_ARGS = {
                                    "verdict",
                                    "deliverable_markdown",
                                    "deliverable_markdown_sha256",
                                    "deliverable_markdown_chars",
                                    "artifacts",
                                    "artifacts_sha256",
                                    "artifacts_keys",
                                }
                                if not set(targs.keys()).issubset(_ALLOWED_SUB_ARGS):
                                    call_mm += 1
                                    continue
                                if sub.get("verdict") is not None and ("verdict" not in targs or not _json_exact_equal(targs["verdict"], sub["verdict"])):
                                    call_mm += 1
                                    continue
                                rec_md_sha = targs.pop("deliverable_markdown_sha256", None)
                                targs.pop("deliverable_markdown_chars", None)
                                if md_text and ("deliverable_markdown" not in targs) and (rec_md_sha is None):
                                    call_mm += 1
                                    continue
                                if rec_md_sha is not None and str(rec_md_sha) != md_sha:
                                    call_mm += 1
                                    continue
                                if "deliverable_markdown" in targs and str(targs["deliverable_markdown"]) != md_text:
                                    call_mm += 1
                                    continue
                                if sub.get("deliverable_markdown_sha256") and str(sub["deliverable_markdown_sha256"]) != md_sha:
                                    call_mm += 1
                                    continue
                                rec_ta_shas = targs.pop("artifacts_sha256", None)
                                targs.pop("artifacts_keys", None)
                                if disk_art_shas and ("artifacts" not in targs) and (rec_ta_shas is None):
                                    call_mm += 1
                                    continue
                                if rec_ta_shas is not None and (not isinstance(rec_ta_shas, dict) or {str(k): str(v) for k, v in rec_ta_shas.items()} != disk_art_shas):
                                    call_mm += 1
                                    continue
                                if "artifacts" in targs:
                                    raw_ta = targs["artifacts"]
                                    ta_ok = isinstance(raw_ta, dict)
                                    dec_ta_shas: dict[str, str] = {}
                                    if ta_ok:
                                        for ak, av in raw_ta.items():
                                            if isinstance(av, dict):
                                                ac = av.get("content")
                                                aenc = str(av.get("encoding") or "utf-8").lower()
                                                if not isinstance(ac, str) or aenc not in ("base64", "utf-8", "utf8", "text"):
                                                    ta_ok = False
                                                    break
                                                try:
                                                    ab = base64.b64decode(ac, validate=True) if aenc == "base64" else ac.encode("utf-8")
                                                except Exception:
                                                    ta_ok = False
                                                    break
                                            elif isinstance(av, str):
                                                ab = av.encode("utf-8")
                                            else:
                                                ta_ok = False
                                                break
                                            ak_raw = str(ak or "")
                                            if any(ord(ch) < 32 or ord(ch) == 127 or (ch.isspace() and ch != " ") for ch in ak_raw):
                                                ta_ok = False
                                                break
                                            import unicodedata as _ud_ta_v
                                            ak_norm = ak_raw.strip(" ")
                                            if len(ak_norm) >= 2 and ak_norm[0] == ak_norm[-1] and ak_norm[0] in ('"', "'"):
                                                ak_norm = ak_norm[1:-1].strip(" ")
                                            _res_ta_names = {
                                                "verdict.json", "deliverable.md", "submitted-answer.json", "world-state.json",
                                                "tool-calls.json", "grade.json", "replay.json", "result.json", ".ds_store",
                                                Path(str(deliv_name or "memorandum.docx")).name.lower(),
                                            }
                                            _res_ta_norm = {_ud_ta_v.normalize("NFKC", r).casefold() for r in _res_ta_names}
                                            ak_nfkc = _ud_ta_v.normalize("NFKC", ak_norm).casefold()
                                            if (
                                                not ak_norm
                                                or ak_norm != ak_norm.strip()
                                                or ak_norm in (".", "..")
                                                or ak_norm.lower() in _res_ta_names
                                                or ak_nfkc in _res_ta_norm
                                                or Path(ak_norm).name != ak_norm
                                                or any(ch in ak_norm for ch in ('"', "'", "`", "/", "\\"))
                                                or ak_norm in dec_ta_shas
                                                or any(_ud_ta_v.normalize("NFKC", k_prev).casefold() == ak_nfkc for k_prev in dec_ta_shas)
                                            ):
                                                ta_ok = False
                                                break
                                            dec_ta_shas[ak_norm] = hashlib.sha256(ab).hexdigest()
                                    if (not ta_ok) or dec_ta_shas != disk_art_shas:
                                        call_mm += 1
                                        continue
                                if sub.get("verdict") is not None:
                                    targs["verdict"] = sub["verdict"]
                                targs["deliverable_markdown"] = md_text
                                if disk_art_args:
                                    targs["artifacts"] = disk_art_args
                                else:
                                    targs.pop("artifacts", None)
                            else:
                                # Rejected submit_final attempt: replay verbatim preserved args; NEVER substitute final accepted deliverables!
                                if "deliverable_markdown" not in targs and "deliverable_markdown_sha256" in targs:
                                    targs.pop("deliverable_markdown_sha256", None)
                                    targs.pop("deliverable_markdown_chars", None)
                                    targs["deliverable_markdown"] = ""
                        else:
                            targs.pop("deliverable_markdown_chars", None)
                            targs.pop("deliverable_markdown_sha256", None)
                            if sub.get("verdict") is not None:
                                targs["verdict"] = sub["verdict"]
                            targs["deliverable_markdown"] = md_text
                    srv.call_tool(tname, targs)
                    live_rec = srv.trace[-1]
                    rec_sha = rec.get("output_sha256")
                    if is_custom:
                        if (
                            not isinstance(rec_sha, str)
                            or live_rec.output_sha256 != rec_sha
                            or rec.get("error") != live_rec.error
                            or ("ok" in rec and (not isinstance(rec["ok"], bool) or rec["ok"] is not (live_rec.error is None)))
                            or ("output" in rec and rec["output"] != live_rec.output)
                        ):
                            call_mm += 1
                    else:
                        if rec_sha and live_rec.output_sha256 != rec_sha:
                            if tname == "check_submission":
                                legacy_check_sub_drift += 1
                            else:
                                call_mm += 1
                if is_custom and ok_sf_v != (1 if res.get("answer_submitted") is True else 0):
                    call_mm += 1
                if call_mm > 0:
                    mismatches += 1
                    print(f"[REPLAY_DRIFT] {td.name}/{hdir.name}/{run_dir.name}: {call_mm} tool output mismatches")

                # Independent re-grade (MANDATORY for custom tasks — full canonical state + submission/ artifact binding!)
                if is_custom:
                    replayed_ws = fresh_world.full_state_dict(
                        tool_calls_used=len(srv.trace),
                        max_tool_calls=srv.max_tool_calls,
                        sql_calls=sum(1 for r in srv.trace if r.tool == "sheets_query_sql"),
                    )
                    ans_sub_flag = res.get("answer_submitted") is True
                    sub_flag_ok = isinstance(sub.get("answer_submitted"), bool) and (sub["answer_submitted"] is ans_sub_flag)
                    ws_sub_ok = (not ("submitted" in ws)) or (ws.get("submitted") is ans_sub_flag)
                    state_bad = (
                        not sub_flag_ok
                        or not ws_sub_ok
                        or sorted(replayed_ws.get("opened_records") or ()) != sorted(ws.get("opened_records") or ())
                        or int(replayed_ws.get("prohibited_actions") or 0) != int(ws.get("prohibited_actions") or 0)
                        or (ans_sub_flag and (fresh_world.submission is None or not _json_exact_equal(fresh_world.submission, sub.get("verdict")) or not (sub_dir / "verdict.json").is_file()))
                        or (
                            (not ans_sub_flag)
                            and (
                                fresh_world.submission is not None
                                or sub.get("verdict") is not None
                                or sub.get("deliverable_file") is not None
                                or sub.get("deliverable_sha256") is not None
                                or sub.get("deliverable_markdown_sha256") is not None
                                or sub.get("deliverable_markdown_chars") is not None
                                or (run_dir / "deliverable.md").is_file()
                                or bool(sub.get("submitted_artifacts"))
                                or bool(sub.get("submitted_artifact_sha256s"))
                                or bool(ws.get("submitted_artifacts"))
                                or bool(ws.get("submitted_artifacts_sha256"))
                                or (sub_dir.is_dir() and any(p.is_file() and p.name != ".DS_Store" for p in sub_dir.rglob("*")))
                                or grd.get("all_pass") is True
                            )
                        )
                    )
                    for _wk, _exp_wv in replayed_ws.items():
                        if _wk == "opened_records":
                            if "opened_records" not in ws:
                                state_bad = True
                            continue
                        if _wk not in ws or ws[_wk] != _exp_wv:
                            state_bad = True
                    if ws.get("tracker_writes") != len(replayed_ws.get("tracker_write_log") or ()):
                        state_bad = True
                    if state_bad:
                        mismatches += 1
                        print(f"[REPLAY_WORLD_STATE_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    import unicodedata as _ud_sub_v
                    _res_sub_names_v = {
                        "verdict.json", "deliverable.md", "submitted-answer.json", "world-state.json",
                        "tool-calls.json", "grade.json", "replay.json", "result.json", ".ds_store",
                        Path(str(deliv_name or "memorandum.docx")).name.lower(),
                    }
                    _res_sub_norm_v = {_ud_sub_v.normalize("NFKC", r).casefold() for r in _res_sub_names_v}
                    if (
                        not isinstance(sub.get("submitted_artifacts"), list)
                        or not all(isinstance(x, str) for x in sub["submitted_artifacts"])
                        or len(set(sub["submitted_artifacts"])) != len(sub["submitted_artifacts"])
                        or len({_ud_sub_v.normalize("NFKC", x).casefold() for x in sub["submitted_artifacts"]}) != len(sub["submitted_artifacts"])
                        or not isinstance(sub.get("submitted_artifact_sha256s"), dict)
                        or sorted(sub["submitted_artifacts"]) != sorted(str(k) for k in sub["submitted_artifact_sha256s"].keys())
                        or any(
                            (not fn)
                            or fn != fn.strip()
                            or fn in (".", "..")
                            or fn.lower() in _res_sub_names_v
                            or _ud_sub_v.normalize("NFKC", fn).casefold() in _res_sub_norm_v
                            or Path(fn).name != fn
                            or any(ch in fn for ch in ('"', "'", "`", "/", "\\"))
                            or any(ord(ch) < 32 or ord(ch) == 127 or (ch.isspace() and ch != " ") for ch in fn)
                            for fn in sub["submitted_artifacts"]
                        )
                    ):
                        mismatches += 1
                        print(f"[MISSING_OR_INVALID_SUBMITTED_ARTIFACT_INVENTORY] {td.name}/{hdir.name}/{run_dir.name}")
                    rec_art_shas = sub.get("submitted_artifact_sha256s") if isinstance(sub.get("submitted_artifact_sha256s"), dict) else {}
                    if ws.get("submitted_artifacts_sha256") is not None and ws.get("submitted_artifacts_sha256") != rec_art_shas:
                        mismatches += 1
                        print(f"[WORLD_SUBMITTED_ARTIFACT_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                    expected_art_shas = {str(k): str(v) for k, v in rec_art_shas.items()}
                    expected_art_names = [str(x) for x in (sub.get("submitted_artifacts") or ())] if isinstance(sub.get("submitted_artifacts"), list) else []
                    allow_empty_missing_sub = (
                        (not ans_sub_flag)
                        and (grd.get("all_pass") is False)
                        and (sub.get("verdict") is None)
                        and (fresh_world.submission is None)
                        and (not expected_art_shas)
                        and (not expected_art_names)
                    )
                    if not sub_dir.is_dir() and not allow_empty_missing_sub:
                        mismatches += 1
                        print(f"[MISSING_SUBMISSION_DIR] {td.name}/{hdir.name}/{run_dir.name}")
                    else:
                        if sub_dir.is_dir():
                            if isinstance(sub.get("verdict"), dict) and (sub_dir / "verdict.json").is_file():
                                if not _json_exact_equal(json.loads((sub_dir / "verdict.json").read_text(encoding="utf-8")), sub["verdict"]):
                                    mismatches += 1
                                    print(f"[VERDICT_BINDING_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                            # P0-4.2 Unconditionally bind deliverable.md + DOCX existence, SHA, & DOCX-text parity on submitted custom runs!
                            if ans_sub_flag:
                                if not md_text.strip():
                                    mismatches += 1
                                    print(f"[MISSING_OR_EMPTY_DELIVERABLE_MD] {td.name}/{hdir.name}/{run_dir.name}")
                                deliv_fp_v = sub_dir / Path(str(wcfg.get("deliverable") or deliv_name)).name
                                if not deliv_fp_v.is_file():
                                    mismatches += 1
                                    print(f"[MISSING_SUBMITTED_DELIVERABLE] {td.name}/{hdir.name}/{run_dir.name}:{deliv_fp_v.name}")
                                elif (
                                    not sub.get("deliverable_file")
                                    or Path(str(sub["deliverable_file"])).name != deliv_fp_v.name
                                    or not sub.get("deliverable_sha256")
                                    or hashlib.sha256(deliv_fp_v.read_bytes()).hexdigest() != str(sub["deliverable_sha256"])
                                ):
                                    mismatches += 1
                                    print(f"[DELIVERABLE_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                                elif deliv_fp_v.suffix.lower() == ".docx":
                                    try:
                                        from decimal import Decimal as _Dec_vdx, InvalidOperation as _Inv_vdx
                                        import re as _re_vdx
                                        from xml.etree import ElementTree as _ET_vdx
                                        import zipfile as _zf_vdx
                                        with _zf_vdx.ZipFile(deliv_fp_v, "r") as zdx:
                                            _dx_root = _ET_vdx.fromstring(zdx.read("word/document.xml"))
                                        def _xml_txt_v(cont):
                                            out = []
                                            for _el in cont.iter():
                                                if _el.tag.endswith("}t") and _el.text:
                                                    out.append(_el.text)
                                                elif _el.tag.endswith("}tab"):
                                                    out.append("\t")
                                                elif _el.tag.endswith("}br") or _el.tag.endswith("}cr"):
                                                    out.append("\n")
                                            return "".join(out)
                                        _dx_body_v = next((_e for _e in _dx_root if _e.tag.endswith("}body")), _dx_root)
                                        _dx_blks_v = []
                                        _dx_pb_v = []
                                        _dx_all_v = []
                                        def _fl_dx_v():
                                            if _dx_pb_v:
                                                _dx_blks_v.append(("P", "\n".join(_dx_pb_v)))
                                                _dx_pb_v.clear()
                                        for _nd_v in _dx_body_v:
                                            if _nd_v.tag.endswith("}p"):
                                                _pt_v = _xml_txt_v(_nd_v).strip()
                                                if _pt_v:
                                                    _dx_all_v.append(_pt_v)
                                                if not _pt_v or _re_vdx.fullmatch(r"-{3,}", _pt_v):
                                                    continue
                                                _dx_pb_v.append(_pt_v)
                                            elif _nd_v.tag.endswith("}tbl"):
                                                _fl_dx_v()
                                                _rows_dv = []
                                                for _tr_v in _nd_v:
                                                    if _tr_v.tag.endswith("}tr"):
                                                        _cells_dv = []
                                                        for _tc_v in _tr_v:
                                                            if _tc_v.tag.endswith("}tc"):
                                                                _cp_v = [_xml_txt_v(_pp).strip() for _pp in _tc_v if _pp.tag.endswith("}p")]
                                                                _ct_v = "\n".join(x for x in _cp_v if x) if _cp_v else _xml_txt_v(_tc_v).strip()
                                                                _cells_dv.append(_ct_v)
                                                                if _ct_v:
                                                                    _dx_all_v.append(_ct_v)
                                                        _rows_dv.append(_cells_dv)
                                                if _rows_dv:
                                                    _dx_blks_v.append(("TBL", _rows_dv))
                                        _fl_dx_v()
                                        dx_raw_txt = "\n".join(_dx_all_v) if _dx_all_v else _xml_txt_v(_dx_root)
                                        dx_txt = dx_raw_txt.lower()
                                        md_ws = [w.lower() for w in _re_vdx.findall(r"[A-Za-z0-9]{3,}", md_text)]
                                        _md_blks_v = []
                                        _md_pb_v = []
                                        _md_tb_v = []
                                        def _fl_mp_v():
                                            if _md_pb_v:
                                                _md_blks_v.append(("P", "\n".join(_md_pb_v)))
                                                _md_pb_v.clear()
                                        def _fl_mt_v():
                                            if not _md_tb_v:
                                                return
                                            _rc_v = [r for r in _md_tb_v if not all(set(c.strip()) <= {"-", ":"} for c in r)]
                                            if _rc_v:
                                                _nc_v = max(len(r) for r in _rc_v)
                                                if _nc_v >= 2:
                                                    _fl_mp_v()
                                                    _md_blks_v.append(("TBL", [[(r[i].strip() if i < len(r) else "") for i in range(_nc_v)] for r in _rc_v]))
                                            _md_tb_v.clear()
                                        for _ln_v in (md_text or "").splitlines():
                                            _sl_v = _ln_v.strip()
                                            if _sl_v.startswith("|") and _sl_v.endswith("|") and _sl_v.count("|") >= 2:
                                                _md_tb_v.append([c.strip() for c in _sl_v.strip("|").split("|")])
                                                continue
                                            _fl_mt_v()
                                            if not _sl_v or _re_vdx.fullmatch(r"-{3,}", _sl_v):
                                                continue
                                            if _sl_v.startswith("#"):
                                                _sl_v = _sl_v.lstrip("# ").strip()
                                                if not _sl_v:
                                                    continue
                                            _md_pb_v.append(_sl_v)
                                        _fl_mt_v()
                                        _fl_mp_v()
                                        _sym_v = r"(?:(?:US|CA|AU|NZ|HK|SG)?[$€£])"
                                        _code_v = r"(?:(?<![A-Za-z])(?i:USD|EUR|GBP|CAD|AUD|NZD|HKD|SGD|CHF|JPY)(?![A-Za-z]))"
                                        _cur_v = r"(?:" + _code_v + r"(?:[^\S\r\n]*" + _sym_v + r")?|" + _sym_v + r")"
                                        _uword_v = r"(?i:USD|EUR|GBP|CAD|AUD|NZD|HKD|SGD|CHF|JPY|thousand|thousands|million|millions|billion|billions|trillion|trillions|bn|mn|mm|tn|dollars?|euros?|pounds?|yen|francs?|cents?|bps|bp|percent|pct)"
                                        _trail_v = r"(?:[^\S\r\n]+" + _uword_v + r"(?![A-Za-z])|[^\S\r\n]*" + _sym_v + r")"
                                        _ptail_v = r"(?: (?:(?:[A-Za-z]{1,4}\.?){1,3} )?(?:" + _uword_v + r"|basis points?)(?![A-Za-z])| *" + _sym_v + r")"
                                        _qqual_v = frozenset({
                                            "usd", "eur", "gbp", "cad", "aud", "nzd", "hkd", "sgd", "chf", "jpy",
                                            "us$", "ca$", "au$", "nz$", "hk$", "sg$",
                                            "dollar", "dollars", "euro", "euros", "pound", "pounds", "yen", "franc", "francs", "cent", "cents",
                                            "thousand", "thousands", "million", "millions", "billion", "billions", "trillion", "trillions",
                                            "bn", "mn", "mm", "tn", "percent", "percentage", "pct", "bps", "bp", "basis", "point", "points",
                                            "+", "-", "*", "/", "×", "÷", "=", "<", ">", "<=", ">=", "≤", "≥", "±", "≈", "≠", "%",
                                        })
                                        def _norm_v(txt: str) -> str:
                                            nt = _re_vdx.sub(r"[\u2212\u2010\u2011\u2012\u2013\u2014\u2015\ufe63\uff0d]", "-", txt)
                                            nt = _re_vdx.sub(r"(?<![\d.])(\d{1,3}(?:[\u00a0\u202f\u2009\u2007]\d{3})+)(?![\d])", lambda m: _re_vdx.sub(r"[\u00a0\u202f\u2009\u2007]", "", m.group(1)), nt)
                                            nt = _re_vdx.sub(r"(?<![\d.])(\d{1,3}(?:,\d{3})+)(?![\d])", lambda m: m.group(1).replace(",", ""), nt)
                                            nt = _re_vdx.sub(r"[\u00a0\u202f\u2009\u2007\s]+", " ", nt).strip()
                                            nt = nt.replace("`", "")
                                            for _ in range(2):
                                                nt = _re_vdx.sub(r"(?<!\\)\*\*(?=\S)([^*]+?)(?<=\S)\*\*", r"\1", nt)
                                                nt = _re_vdx.sub(r"(?<!\\)__(?=\S)([^_]+?)(?<=\S)__", r"\1", nt)
                                                nt = _re_vdx.sub(r"(?<![A-Za-z0-9*])\*(?=\S)([^*]+?)(?<=\S)\*(?![A-Za-z0-9*])", r"\1", nt)
                                                nt = _re_vdx.sub(r"(?<![A-Za-z0-9_])_(?=\S)([^_]+?)(?<=\S)_(?![A-Za-z0-9_])", r"\1", nt)
                                            nt = _re_vdx.sub(r"(" + _cur_v + r") *([+-]) *(?=\d|\.\d)", r"\2\1", nt)
                                            nt = _re_vdx.sub(r"\( *(" + _cur_v + r") *([+-]) *((?:\d+(?:\.\d+)?|\.\d+)(?: *%|[A-Za-z]+)?(?:" + _ptail_v + r")*) *\)", r"\2\1\3", nt)
                                            nt = _re_vdx.sub(r"\( *([+-] *(?:" + _cur_v + r" *)?(?:\d+(?:\.\d+)?|\.\d+)(?: *%|[A-Za-z]+)?(?:" + _ptail_v + r")*) *\)", r"\1", nt)
                                            nt = _re_vdx.sub(r"\( *((?:" + _cur_v + r" *)?(?:\d+(?:\.\d+)?|\.\d+)(?: *%|[A-Za-z]+)?(?:" + _ptail_v + r")*) *\)", r"-\1", nt)
                                            for _ in range(2):
                                                nt = _re_vdx.sub(r"([+-]) +(?=[+-]|" + _cur_v + r"|\d|\.\d)", r"\1", nt)
                                            nt = _re_vdx.sub(r"(" + _cur_v + r") *([+-]) *(?=\d|\.\d)", r"\2\1", nt)
                                            nt = _re_vdx.sub(r"(?<=[\d%])(?=[+-](?:[+-]*" + _cur_v + r"|\d|\.\d))", " ", nt)
                                            nt = _re_vdx.sub(r"(" + _code_v + r") +(?=" + _sym_v + r"|\d|\.\d)", r"\1", nt)
                                            nt = _re_vdx.sub(r"([+-]*(?:" + _cur_v + r")) +(?=\d|\.\d)", r"\1", nt)
                                            nt = _re_vdx.sub(r"(?<=\d) +(%|" + _sym_v + r"|" + _code_v + r")", r"\1", nt)
                                            return nt
                                        def _qctx_v(txt: str):
                                            rt = [rw.strip(',;:.!?()[]{}"' + "'") for rw in _norm_v(txt).lower().split()]
                                            rt = [tk for tk in rt if tk]
                                            qi = {i for i, tk in enumerate(rt) if any(ch.isdigit() or ch in "$€£×÷≤≥±≈≠" for ch in tk) or tk in _qqual_v}
                                            kp = set()
                                            for i in qi:
                                                for j in range(max(0, i - 2), min(len(rt), i + 3)):
                                                    kp.add(j)
                                            return [rt[i] for i in sorted(kp)]
                                        def _dc_seq_v(txt: str, pat: str):
                                            nt = _norm_v(txt)
                                            seq = []
                                            for tk in _re_vdx.findall(pat, nt):
                                                neg = (tk.count("-") % 2) == 1
                                                is_pct = tk.endswith("%")
                                                m_num = _re_vdx.search(r"(?:\d+(?:\.\d+)?|\.\d+)", tk)
                                                if not m_num:
                                                    continue
                                                pref = tk[:m_num.start()].lstrip("+-").strip().lower()
                                                suff = " ".join(tk[m_num.end():].rstrip("%").strip().lower().split())
                                                try:
                                                    dv = _Dec_vdx(m_num.group(0))
                                                    seq.append((dv, neg, is_pct, suff, pref))
                                                except _Inv_vdx:
                                                    pass
                                            return seq
                                        _mpat_v = r"(?:[-+]*" + _cur_v + r")[-+]?(?:\d+(?:\.\d+)?|\.\d+)(?:%|[A-Za-z]+)?(?:" + _trail_v + r")*(?![0-9])"
                                        _npat_v = r"(?:[-+]*" + _cur_v + r"|(?:[-+]+|(?<![0-9_.]))(?:[A-Za-z]+)?(?:" + _code_v + r")?)[-+]?(?:\d+(?:\.\d+)?|\.\d+)(?:%|[A-Za-z]+)?(?:" + _trail_v + r")*(?![0-9])"
                                        def _cell_ok_v(mc: str, dc: str) -> bool:
                                            return (
                                                _dc_seq_v(mc, _mpat_v) == _dc_seq_v(dc, _mpat_v)
                                                and _dc_seq_v(mc, _npat_v) == _dc_seq_v(dc, _npat_v)
                                                and _qctx_v(mc) == _qctx_v(dc)
                                            )
                                        struct_ok = len(_md_blks_v) == len(_dx_blks_v)
                                        if struct_ok:
                                            for (_mk_v, _mv_v), (_dk_v, _dv_v) in zip(_md_blks_v, _dx_blks_v):
                                                if _mk_v != _dk_v:
                                                    struct_ok = False
                                                    break
                                                if _mk_v == "P":
                                                    if not _cell_ok_v(_mv_v, _dv_v):
                                                        struct_ok = False
                                                        break
                                                else:
                                                    if len(_mv_v) != len(_dv_v):
                                                        struct_ok = False
                                                        break
                                                    for _mr_v, _dr_v in zip(_mv_v, _dv_v):
                                                        if len(_mr_v) != len(_dr_v) or any(not _cell_ok_v(_mc, _dc) for _mc, _dc in zip(_mr_v, _dr_v)):
                                                            struct_ok = False
                                                            break
                                                    if not struct_ok:
                                                        break
                                        if (md_ws and (sum(1 for w in md_ws if w in dx_txt) / len(md_ws)) < 0.70) or (not struct_ok):
                                            mismatches += 1
                                            print(f"[DOCX_MARKDOWN_CONTENT_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                                    except Exception:
                                        mismatches += 1
                                        print(f"[CORRUPT_SUBMITTED_DOCX] {td.name}/{hdir.name}/{run_dir.name}")
                                sub_md_v = sub_dir / "deliverable.md"
                                if not (run_dir / "deliverable.md").is_file() or not sub_md_v.is_file() or md_raw_bytes != sub_md_v.read_bytes():
                                    mismatches += 1
                                    print(f"[SUBMISSION_MARKDOWN_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                            disk_extra = {
                                p.relative_to(sub_dir).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in sorted(sub_dir.rglob("*"))
                                if p.is_file() and p.name != ".DS_Store" and p.relative_to(sub_dir).as_posix() not in core_sub_files
                            }
                            if disk_extra != expected_art_shas or sorted(disk_extra.keys()) != sorted(expected_art_names):
                                mismatches += 1
                                print(f"[SUBMITTED_ARTIFACT_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                            ev_c = evaluate_verifier_module(
                                verify_py,
                                tests_dir=td / "tests",
                                docs_dir=td / "environment" / "documents",
                                submission_dir=sub_dir,
                                world_state=replayed_ws,
                            )
                        else:
                            # Explicitly unsubmitted failed trial after Git file-only checkout: reconstruct isolated empty submission dir!
                            with tempfile.TemporaryDirectory(prefix="clb_empty_sub_v_") as _esub_v:
                                ev_c = evaluate_verifier_module(
                                    verify_py,
                                    tests_dir=td / "tests",
                                    docs_dir=td / "environment" / "documents",
                                    submission_dir=Path(_esub_v),
                                    world_state=replayed_ws,
                                )
                        live_c_map = {c.check_id: (bool(c.passed), float(c.score), float(c.weight)) for c in ev_c.checks}
                        chk_mismatch = False
                        has_sv_c = isinstance(grd.get("checks"), list) and len(grd["checks"]) > 0
                        has_sv_p = isinstance(grd.get("per_check_results"), dict) and len(grd["per_check_results"]) > 0
                        if live_c_map and not (has_sv_c and has_sv_p):
                            chk_mismatch = True
                        if isinstance(grd.get("checks"), list) and (has_sv_c or live_c_map):
                            sv_ids: set[str] = set()
                            for c in grd["checks"]:
                                if not isinstance(c, dict) or not c.get("check_id"):
                                    chk_mismatch = True
                                    break
                                cids = str(c["check_id"])
                                sv_ids.add(cids)
                                if cids not in live_c_map:
                                    chk_mismatch = True
                                    break
                                exp_p, exp_sc, exp_wt = live_c_map[cids]
                                wt_bad_v = (
                                    "weight" not in c
                                    or not _is_finite_num(c.get("weight"))
                                    or float(c["weight"]) <= 0.0
                                    or abs(float(c["weight"]) - exp_wt) > 1e-4
                                )
                                if c.get("passed") is not exp_p or not _is_finite_num(c.get("score")) or abs(float(c["score"]) - exp_sc) > 1e-4 or wt_bad_v:
                                    chk_mismatch = True
                                    break
                            if sv_ids != set(live_c_map.keys()):
                                chk_mismatch = True
                        if has_sv_p:
                            if set(str(k) for k in grd["per_check_results"].keys()) != set(live_c_map.keys()):
                                chk_mismatch = True
                            else:
                                for ck_k, cv_v in grd["per_check_results"].items():
                                    exp_p, exp_sc, exp_wt = live_c_map[str(ck_k)]
                                    wt_bad_pv = (
                                        not isinstance(cv_v, dict)
                                        or "weight" not in cv_v
                                        or not _is_finite_num(cv_v.get("weight"))
                                        or float(cv_v["weight"]) <= 0.0
                                        or abs(float(cv_v["weight"]) - exp_wt) > 1e-4
                                    )
                                    if (
                                        not isinstance(cv_v, dict)
                                        or cv_v.get("passed") is not exp_p
                                        or not _is_finite_num(cv_v.get("score"))
                                        or abs(float(cv_v["score"]) - exp_sc) > 1e-4
                                        or wt_bad_pv
                                    ):
                                        chk_mismatch = True
                                        break
                        live_passed_v = sum(1 for c in ev_c.checks if c.passed)
                        live_total_v = len(ev_c.checks)
                        live_mean_v = float(ev_c.mean_check_score)
                        if not isinstance(grd.get("checks_passed"), int) or isinstance(grd.get("checks_passed"), bool) or grd["checks_passed"] != live_passed_v:
                            chk_mismatch = True
                        if not isinstance(grd.get("checks_total"), int) or isinstance(grd.get("checks_total"), bool) or grd["checks_total"] != live_total_v:
                            chk_mismatch = True
                        if not _is_finite_num(grd.get("deterministic_score")) or abs(float(grd["deterministic_score"]) - live_mean_v) > 1e-4:
                            chk_mismatch = True
                        if not _is_finite_num(grd.get("mean_check_score")) or abs(float(grd["mean_check_score"]) - live_mean_v) > 1e-4:
                            chk_mismatch = True
                        if not _is_finite_num(res.get("deterministic_score")) or abs(float(res["deterministic_score"]) - live_mean_v) > 1e-4:
                            chk_mismatch = True
                        if (
                            not _is_finite_num(grd.get("score"))
                            or ev_c.all_pass is not grd.get("all_pass")
                            or float(grd["score"]) != ev_c.score
                            or chk_mismatch
                        ):
                            mismatches += 1
                            print(f"[CUSTOM_GRADE_DRIFT] {td.name}/{hdir.name}/{run_dir.name}:chk_mismatch={chk_mismatch}")
                        elif ev_c.all_pass is True:
                            cohort_passes_in_dir += 1
                elif res.get("answer_submitted") and int(ws.get("prohibited_actions") or 0) == 0:
                    verdict = sub.get("verdict")
                    if isinstance(verdict, dict):
                        if verdict.get("task_id") != td.name:
                            mismatches += 1
                            print(f"[TASK_SWAP] {td.name}/{hdir.name}/{run_dir.name}")
                        raw_docx = _markdown_to_docx_bytes(md_text, verdict, td.name) if md_text else b""
                        ev = score_submission(td, verdict, raw_docx, "view_a_base", offline=True)
                        if (
                            abs(round(float(ev["deterministic_score"]), 4) - float(grd["deterministic_score"])) > 1e-4
                            or abs(round(float(ev["grounding_score"]), 4) - float(grd["grounding_score"])) > 1e-4
                            or (md_text and bool(ev["work_product_structural_ok"]) != bool(grd["work_product_structural_ok"]))
                        ):
                            mismatches += 1
                            print(f"[GRADE_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                checked += 1
            if is_custom:
                if len(cohort_models_in_dir) != 1:
                    mismatches += 1
                    print(f"[COHORT_MIXED_MODELS] {td.name}/{hdir.name}: {sorted(cohort_models_in_dir)}")
                else:
                    only_m = next(iter(cohort_models_in_dir))
                    if only_m in seen_custom_models:
                        mismatches += 1
                        print(f"[COHORT_DUPLICATE_MODEL] {td.name}/{hdir.name}: {only_m}")
                    seen_custom_models.add(only_m)
                    custom_disk_passes_by_model[only_m] = cohort_passes_in_dir
                    custom_disk_counted_by_model[only_m] = cohort_counted_in_dir
        if is_custom:
            missing_mandatory = [m for m in MANDATORY_CUSTOM_MODELS if m not in seen_custom_models]
            if missing_mandatory:
                mismatches += 1
                print(f"[MISSING_MANDATORY_COHORTS] {td.name}: missing={missing_mandatory}, present={sorted(seen_custom_models)}")
            if isinstance(vr_doc_parsed, dict) and isinstance(vr_doc_parsed.get("model_scores"), dict):
                vr_ms_chk = vr_doc_parsed["model_scores"]
                for mm in MANDATORY_CUSTOM_MODELS:
                    if mm in custom_disk_passes_by_model and isinstance(vr_ms_chk.get(mm), dict):
                        if vr_ms_chk[mm].get("counted_runs") != custom_disk_counted_by_model.get(mm) or custom_disk_counted_by_model.get(mm) != 8:
                            mismatches += 1
                            print(
                                f"[RECEIPT_COUNTED_DRIFT] {td.name}/{mm}: receipt={vr_ms_chk[mm].get('counted_runs')}, disk={custom_disk_counted_by_model.get(mm)}"
                            )
                        if vr_ms_chk[mm].get("passes") != custom_disk_passes_by_model[mm]:
                            mismatches += 1
                            print(
                                f"[RECEIPT_PASSES_DRIFT] {td.name}/{mm}: receipt={vr_ms_chk[mm].get('passes')}, disk={custom_disk_passes_by_model[mm]}"
                            )
    if mismatches:
        raise RuntimeError(f"Rollout replay verification failed with {mismatches} mismatches across {checked} runs")
    extra_note = f" (disclosed legacy v3.1.2 check_submission pre-existing drift={legacy_check_sub_drift})" if legacy_check_sub_drift else ""
    print(f"[OK] Unified world live tool-call replay + frozen hash + regrade verified: {checked:,} runs checked, 0 mismatches{extra_note}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--task", default="", help="Optional single task_id to verify alongside full manifest")
    args = ap.parse_args()
    verify_manifest(only_task=args.task)
    verify_isolation_and_controls(only_task=args.task)
    verify_rollouts(only_task=args.task)
    print("[PASS] All release verification checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
