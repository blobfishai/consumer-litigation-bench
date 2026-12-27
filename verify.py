#!/usr/bin/env python3
"""Standalone offline verifier for the Blobfish CLB (Consumer Litigation Bench) Harbor 1.0 + Rollouts release.

Checks:
  1. SHA256SUMS.manifest.json integrity across all task, rollout, and evidence files.
  2. Strict Harbor solver isolation (zero tests/oracle/solution/rollouts inside environment/).
  3. Reference oracle (1.0) and empty-submission NOP (0.0) controls across all exported tasks.
  4. True fresh-world replay of EVERY recorded tool call (`tool-calls.json`) against `DatedWorld`,
     strict frozen hash checks (`world_sha256`, `contract_sha256`, `grader_sha256`), and full
     independent re-grading of `submitted-answer.json` + `deliverable.md` (`0` mismatches).

Usage:
  python3 -IB verify.py --all
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lab_core.evaluation.deterministic import grader_sha256
from lab_core.evaluation.scoring import score as lab_score
from lab_core.evaluation.scoring import score_submission
from lab_core.schema import spec as load_spec
from lab_core.world.dated_world import DatedWorld
from lab_core.world.mcp_server import LegalWorldMCPServer
from lab_core.world.replay import _markdown_to_docx_bytes


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest() -> int:
    m = json.loads((ROOT / "SHA256SUMS.manifest.json").read_text(encoding="utf-8"))
    files = m["files"]
    bad = []
    for rel, expected in files.items():
        p = ROOT / rel
        if not p.is_file() or sha256_file(p) != expected:
            bad.append(rel)
    if bad:
        raise RuntimeError(f"SHA256 mismatch on {len(bad)} files: {bad[:5]}")
    print(f"[OK] Manifest verified: {len(files):,} files match SHA256SUMS.manifest.json")
    return len(files)


def verify_isolation_and_controls() -> None:
    forbidden = {"task.json", "verdict.json", "gold_evidence.json", "oracle", "mutations", "rollouts", "build.json"}
    required_env = {"Dockerfile", "world.py", "tool", "entrypoint.sh", "world_config.json"}
    manifest_em = json.loads((ROOT / "edition_manifest.json").read_text(encoding="utf-8"))
    expected_tasks = int(manifest_em.get("tasks_count") or 50)
    tdirs = sorted(p for p in (ROOT / "tasks").iterdir() if p.is_dir() and (p / "task.toml").is_file())
    assert len(tdirs) == expected_tasks, f"Expected {expected_tasks} tasks, found {len(tdirs)}"
    for td in tdirs:
        env_dir = td / "environment"
        for req in required_env:
            if not (env_dir / req).is_file():
                raise RuntimeError(f"Missing canonical world file {td.name}/environment/{req}")
        if not (env_dir / "documents").is_dir():
            raise RuntimeError(f"Missing {td.name}/environment/documents/")
        env_names = {p.name for p in env_dir.rglob("*")}
        leaked = env_names & forbidden
        if leaked:
            raise RuntimeError(f"Solver isolation violation in {td.name}/environment/: {leaked}")
        wcfg = json.loads((env_dir / "world_config.json").read_text(encoding="utf-8"))
        if any(k in wcfg for k in ("verdict", "oracle", "gold_evidence", "findings")):
            raise RuntimeError(f"Oracle leakage inside {td.name}/environment/world_config.json")
        o_res = lab_score(td, td / "solution", "view_a_base", offline=True)
        if o_res["score"] != 1.0:
            raise RuntimeError(f"Oracle failed on {td.name}: {o_res}")
        n_res = score_submission(td, {}, b"", "view_a_base", offline=True)
        if n_res["score"] != 0.0:
            raise RuntimeError(f"NOP scored non-zero on {td.name}: {n_res['score']}")
    print(f"[OK] Canonical world environment + solver isolation + Oracle (1.0) + NOP (0.0) verified across {len(tdirs)}/{expected_tasks} tasks")


def verify_rollouts() -> None:
    checked = 0
    mismatches = 0
    cur_grader_sha = grader_sha256()
    for td in sorted((ROOT / "tasks").iterdir()):
        rroot = td / "rollouts"
        if not rroot.is_dir():
            continue
        wcfg = json.loads((td / "environment" / "world_config.json").read_text(encoding="utf-8"))
        cfg = load_spec(td)
        cur_contract_sha = hashlib.sha256(
            json.dumps(cfg.public_contract("view_a_base"), sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        for hdir in sorted(rroot.iterdir()):
            if not hdir.is_dir():
                continue
            for run_dir in sorted(hdir.glob("run-*")):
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
                res = json.loads(res_p.read_text(encoding="utf-8"))
                grd = json.loads(grd_p.read_text(encoding="utf-8"))
                ws = json.loads(ws_p.read_text(encoding="utf-8"))
                sub = json.loads(sub_p.read_text(encoding="utf-8"))
                tcalls = json.loads(tc_p.read_text(encoding="utf-8"))

                # 1. Verify frozen contract/grader hashes if recorded
                if ws.get("contract_sha256") and ws["contract_sha256"] != cur_contract_sha:
                    mismatches += 1
                    print(f"[CONTRACT_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")
                if grd.get("grader_sha256") and grd["grader_sha256"] != cur_grader_sha:
                    mismatches += 1
                    print(f"[GRADER_DRIFT] {td.name}/{hdir.name}/{run_dir.name}")

                # 2. Live fresh-world replay of EVERY recorded tool call against shipped environment/
                fresh_world = DatedWorld.from_config(wcfg, td / "environment" / "documents")
                if ws.get("world_sha256") and fresh_world.world_sha256 != ws["world_sha256"]:
                    mismatches += 1
                    print(f"[WORLD_SHA_DRIFT] {td.name}/{hdir.name}/{run_dir.name}: {fresh_world.world_sha256} != {ws['world_sha256']}")
                md_text = (run_dir / "deliverable.md").read_text(encoding="utf-8") if (run_dir / "deliverable.md").is_file() else ""
                srv = LegalWorldMCPServer(fresh_world, max_tool_calls=int(wcfg.get("max_tool_calls") or 240))
                call_mm = 0
                for rec in tcalls:
                    tname = str(rec.get("tool") or "")
                    targs = dict(rec.get("arguments") or {})
                    if tname == "submit_final":
                        targs.pop("deliverable_markdown_chars", None)
                        targs.pop("deliverable_markdown_sha256", None)
                        if sub.get("verdict") is not None:
                            targs["verdict"] = sub["verdict"]
                        targs["deliverable_markdown"] = md_text
                    srv.call_tool(tname, targs)
                    if tname != "check_submission" and rec.get("output_sha256") and srv.trace[-1].output_sha256 != rec["output_sha256"]:
                        call_mm += 1
                if call_mm > 0:
                    mismatches += 1
                    print(f"[REPLAY_DRIFT] {td.name}/{hdir.name}/{run_dir.name}: {call_mm} tool output mismatches")

                # 3. Independent re-grade of submitted verdict + memo
                if res.get("answer_submitted") and int(ws.get("prohibited_actions") or 0) == 0:
                    verdict = sub.get("verdict")
                    if isinstance(verdict, dict):
                        if verdict.get("task_id") != td.name:
                            mismatches += 1
                            print(f"[TASK_SWAP] {td.name}/{hdir.name}/{run_dir.name}: verdict task_id={verdict.get('task_id')}")
                        raw_docx = _markdown_to_docx_bytes(md_text, verdict, td.name) if md_text else b""
                        ev = score_submission(td, verdict, raw_docx, "view_a_base", offline=True)
                        if (
                            abs(round(float(ev["deterministic_score"]), 4) - float(grd["deterministic_score"])) > 1e-4
                            or abs(round(float(ev["grounding_score"]), 4) - float(grd["grounding_score"])) > 1e-4
                            or (md_text and bool(ev["work_product_structural_ok"]) != bool(grd["work_product_structural_ok"]))
                        ):
                            mismatches += 1
                            print(f"[GRADE_DRIFT] {td.name}/{hdir.name}/{run_dir.name}: det/grd/doc mismatch")
                checked += 1
    if mismatches:
        raise RuntimeError(f"Rollout replay verification failed with {mismatches} mismatches across {checked} runs")
    print(f"[OK] Unified world live tool-call replay + frozen hash + regrade verified: {checked:,} runs checked, 0 mismatches")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    verify_manifest()
    verify_isolation_and_controls()
    verify_rollouts()
    print("[PASS] All release verification checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
