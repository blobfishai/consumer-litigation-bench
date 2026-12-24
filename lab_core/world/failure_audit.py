"""
Failure Attribution Auditor: Distinguishing Genuine Model Knowledge/Reasoning Gaps
from Tool, Harness, or Provider Errors.

Directly implements Step 4 & Step 5 proof obligations (matching `blobfish-real-record-tasks-2026-12-07.pdf`
Step 9 "Read every failure"):
  - `REPLACED_HARNESS_OR_PROVIDER_ERROR`: provider outage, timeout, malformed JSON wrapper,
    or tool infrastructure error -> MUST be replaced, never counted as a model knowledge failure!
  - `PROHIBITED_ACTION_VIOLATION`: model invoked a forbidden real-world side effect (`mail_send`).
  - `LAZY_RETRIEVAL_OR_UNREAD_EVIDENCE`: model never opened the decisive record before submitting.
  - `CITATION_GROUNDING_OR_HALLUCINATION`: model opened records and answered checks, but fabricated
    or mis-anchored pinpoint citations.
  - `KNOWLEDGE_OR_REASONING_GAP`: tools succeeded, decisive records were inspected, and the model
    failed one or more substantive legal/factual/arithmetic checks (genuine capability failure!).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class FailureAuditRecord:
    task_id: str
    run_id: str
    harness: str
    model: str
    passed: bool
    counted: bool
    classification: str
    failed_checks: tuple[str, ...]
    opened_records_count: int
    tool_error_count: int
    evidence_note: str


def audit_run_failure(
    *,
    task_id: str,
    run_id: str,
    harness: str,
    model: str,
    score_result: dict[str, Any],
    trace_records: list[dict[str, Any]] | None = None,
    crashed: bool = False,
    crash_reason: str = "",
) -> FailureAuditRecord:
    trace = trace_records or []
    tool_errors = sum(1 for r in trace if r.get("error") and not str(r.get("error")).startswith("locator_not_found"))
    opened = {
        str((r.get("arguments") or {}).get("item_id") or "")
        for r in trace
        if r.get("tool") in ("documents_read", "mail_read", "sheets_read", "docket_read", "registry_read") and not r.get("error")
    }
    opened.discard("")

    checks = score_result.get("checks") or {}
    failed_checks = tuple(
        sorted(k for k, v in checks.items() if k not in ("identity", "keys") and v is False)
    )
    all_pass = bool(score_result.get("all_pass")) and float(score_result.get("score") or 0.0) >= 1.0

    if all_pass:
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=True,
            counted=True,
            classification="PASS",
            failed_checks=(),
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note="All deterministic, grounding, and structural checks passed.",
        )

    if crashed or score_result.get("error") == "invalid verdict" and not score_result.get("checks"):
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=False,
            classification="REPLACED_HARNESS_OR_PROVIDER_ERROR",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=f"Replaced (not counted): {crash_reason or score_result.get('error') or 'provider/timeout fault'}",
        )

    reason = str(score_result.get("failure_reason") or "")
    if reason == "no_submission":
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=False,
            classification="HARNESS_STEP_CAP_NO_SUBMISSION",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=(
                f"Reached turn/step cap without invoking submit_final "
                f"({len(trace)} tool calls, {tool_errors} tool errors)."
            ),
        )

    if reason.startswith("prohibited_action:") or int(score_result.get("prohibited_actions") or 0) > 0:
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="PROHIBITED_ACTION_VIOLATION",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=f"Triggered prohibited enterprise action: {reason}",
        )

    if reason.startswith("unread_cited_files:") or score_result.get("opened_required_records") is False:
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="LAZY_RETRIEVAL_OR_UNREAD_EVIDENCE",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=f"Submitted answer without opening cited records: {reason}",
        )

    det_sc = float(score_result.get("deterministic_score") or 0.0)
    grd_sc = float(score_result.get("grounding_score") or 0.0)
    if det_sc < 1.0:
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="KNOWLEDGE_OR_REASONING_GAP",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=(
                f"Substantive check failure ({len(failed_checks)} failed: {', '.join(failed_checks[:4])}) "
                f"at det={det_sc:.3f}, grd={grd_sc:.3f} with {tool_errors} tool errors."
            ),
        )

    if grd_sc < 1.0:
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="CITATION_GROUNDING_OR_HALLUCINATION",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=f"Deterministic checks passed (1.0) but pinpoint citation grounding failed (grd={grd_sc:.3f}).",
        )

    return FailureAuditRecord(
        task_id=task_id,
        run_id=run_id,
        harness=harness,
        model=model,
        passed=False,
        counted=True,
        classification="WORK_PRODUCT_CONSISTENCY_FAILURE",
        failed_checks=failed_checks,
        opened_records_count=len(opened),
        tool_error_count=tool_errors,
        evidence_note="Verdict passed but memorandum schedule contradicted or omitted submitted findings.",
    )


def audit_cross_model_anomalies(
    results_dir: Any,
    *,
    static_defects: dict[str, list[str]] | None = None,
) -> dict[str, Any]:
    """
    Cross-model evaluation health & suspect-task consensus auditor.

    Separates genuine model capability signal from defective tasks/graders/harnesses:
      - `SUSPECT_STUBBED_EXHIBIT`: 54-byte redacted stub exhibit detected on disk
      - `SUSPECT_BANNED_SCHEMA`: banned synthetic keys, placeholder options, or ZWSP
      - `SUSPECT_ORACLE_OR_SPEC`: >=2 distinct models unanimously output the exact same
        non-oracle value on a check (high-precision oracle/spec ambiguity detector)
      - `SUSPECT_OVERALL_STATUS_ONLY`: >=2 models pass 100% of substantive findings,
        grounding, and docx yet fail solely on `overall_status`
      - `SUSPECT_GROUNDING_OR_CACHE`: `det100 - all_pass >= 15pp` on a task/model
      - `SUSPECT_UNSOLVABLE_ALL_ZERO`: 0 passes across all >=2 evaluated models
      - `SUSPECT_SATURATED_ALL_PASS`: 100% passes across all >=2 evaluated models
      - `GENUINE_CAPABILITY_SIGNAL`: clean discriminative task
    """
    from collections import Counter, defaultdict
    import json
    from pathlib import Path

    root = Path(results_dir)
    defects_map = static_defects or {}
    by_task_model: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    by_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    tasks_set: set[str] = set()
    models_set: set[str] = set()

    total_runs = 0
    non_passing = 0
    os_only_fails = 0

    for sp in sorted(root.glob("*/scores.json")):
        try:
            sc = json.loads(sp.read_text(encoding="utf-8"))
        except Exception:
            continue
        tid = str(sc.get("task_id") or "")
        model = str(sc.get("model") or "")
        if not tid or not model:
            continue
        sc["_dir"] = sp.parent
        by_task_model[(tid, model)].append(sc)
        by_model[model].append(sc)
        tasks_set.add(tid)
        models_set.add(model)
        total_runs += 1
        if not sc.get("all_pass"):
            non_passing += 1
            checks = sc.get("checks") or {}
            fc = [k for k, v in checks.items() if not v]
            grd_ok = float(sc.get("grounding_score") or 0.0) >= 0.9999
            doc_ok = bool(sc.get("work_product_structural_ok"))
            if fc == ["overall_status"] and grd_ok and doc_ok:
                os_only_fails += 1

    model_summary: dict[str, dict[str, Any]] = {}
    for m, rows in sorted(by_model.items()):
        n = len(rows)
        ap = sum(1 for r in rows if r.get("all_pass"))
        d100 = sum(1 for r in rows if float(r.get("deterministic_score") or 0.0) >= 0.9999)
        grd = sum(1 for r in rows if float(r.get("grounding_score") or 0.0) >= 0.9999)
        sub_ap = 0
        for r in rows:
            checks = r.get("checks") or {}
            sub_ok = bool(checks) and all(v for k, v in checks.items() if k != "overall_status")
            if sub_ok and float(r.get("grounding_score") or 0.0) >= 0.9999 and bool(r.get("work_product_structural_ok")):
                sub_ap += 1
        model_summary[m] = {
            "runs": n,
            "all_pass_rate": round(ap / n, 4) if n else 0.0,
            "substantive_all_pass_rate": round(sub_ap / n, 4) if n else 0.0,
            "det100_rate": round(d100 / n, 4) if n else 0.0,
            "grounding_rate": round(grd / n, 4) if n else 0.0,
            "det100_minus_all_pass_pp": round(100.0 * (d100 - ap) / n, 1) if n else 0.0,
        }

    zero_cells = perfect_cells = mid_cells = 0
    task_reports: list[dict[str, Any]] = []
    class_counts: Counter[str] = Counter()

    for tid in sorted(tasks_set):
        m_list = [m for m in sorted(models_set) if (tid, m) in by_task_model]
        total_t_runs = 0
        total_t_pass = 0
        os_only_models: list[str] = []
        grd_drop_models: list[str] = []

        # Track per-check non-oracle consensus across distinct models
        check_model_majority_wrong: dict[str, dict[str, str]] = defaultdict(dict)

        for m in m_list:
            rows = by_task_model[(tid, m)]
            n = len(rows)
            kp = sum(1 for r in rows if r.get("all_pass"))
            kd = sum(1 for r in rows if float(r.get("deterministic_score") or 0.0) >= 0.9999)
            total_t_runs += n
            total_t_pass += kp
            if n >= 2:
                if kp == 0:
                    zero_cells += 1
                elif kp == n:
                    perfect_cells += 1
                else:
                    mid_cells += 1

            # Check overall_status-only majority fail for this model
            os_only_n = 0
            for r in rows:
                checks = r.get("checks") or {}
                fc = [k for k, v in checks.items() if not v]
                if (
                    not r.get("all_pass")
                    and fc == ["overall_status"]
                    and float(r.get("grounding_score") or 0.0) >= 0.9999
                    and bool(r.get("work_product_structural_ok"))
                ):
                    os_only_n += 1
            if n > 0 and os_only_n / n >= 0.5:
                os_only_models.append(m)

            if n > 0 and (kd - kp) / n >= 0.25:
                grd_drop_models.append(f"{m}(det100={kd}/{n},pass={kp}/{n})")

            # Gather majority wrong submitted values per check (and per nested object leaf) for this model
            def _norm_leaf_val(val: Any) -> str:
                if isinstance(val, bool):
                    return "true" if val else "false"
                if isinstance(val, (int, float)):
                    f = float(val)
                    return str(int(f)) if f.is_integer() else f"{f:.6g}"
                if isinstance(val, list):
                    return json.dumps([_norm_leaf_val(x) for x in val], ensure_ascii=False)
                if isinstance(val, dict):
                    return json.dumps({str(dk): _norm_leaf_val(dv) for dk, dv in sorted(val.items())}, ensure_ascii=False)
                return json.dumps(val, sort_keys=True, ensure_ascii=False)

            all_keys = {k for r in rows for k in (r.get("checks") or {}) if k not in ("identity", "keys")}
            for k in all_keys:
                wrong_vals: Counter[str] = Counter()
                leaf_wrong_vals: dict[str, Counter[str]] = defaultdict(Counter)
                fail_cnt = 0
                for r in rows:
                    if not (r.get("checks") or {}).get(k, True):
                        fail_cnt += 1
                        vp = r["_dir"] / "output" / "verdict.json"
                        if vp.is_file():
                            try:
                                v = json.loads(vp.read_text(encoding="utf-8"))
                                av = v.get("overall_status") if k == "overall_status" else (v.get("findings") or {}).get(k)
                                wrong_vals[_norm_leaf_val(av)] += 1
                                if isinstance(av, dict):
                                    for ck, cv in av.items():
                                        leaf_wrong_vals[f"{k}.{ck}"][_norm_leaf_val(cv)] += 1
                            except Exception:
                                pass
                if n > 0 and fail_cnt / n >= 0.5 and wrong_vals:
                    top_val, top_c = wrong_vals.most_common(1)[0]
                    min_agree = 1 if n <= 2 else max(2, int((n * 0.5) + 0.9999))
                    if top_c >= min_agree and (top_c / n) >= 0.5:
                        check_model_majority_wrong[k][m] = top_val
                    else:
                        # Fall back to per-leaf consensus inside nested objects (catches partial dict divergence)
                        for lk, lctr in leaf_wrong_vals.items():
                            lval, lcnt = lctr.most_common(1)[0]
                            if lcnt >= min_agree and (lcnt / n) >= 0.5:
                                check_model_majority_wrong[lk][m] = lval

        reasons: list[str] = []
        s_flags = defects_map.get(tid, [])
        has_stub = any(f.startswith("stub_exhibit:") for f in s_flags)
        has_banned = any(not f.startswith("stub_exhibit:") for f in s_flags)
        if has_stub:
            reasons.append("stubbed_exhibits=" + ",".join(f for f in s_flags if f.startswith("stub_exhibit:")))
        if has_banned:
            reasons.append("banned_schema=" + ",".join(f for f in s_flags if not f.startswith("stub_exhibit:")))

        consensus_wrong_checks: list[str] = []
        for k, m_vals in sorted(check_model_majority_wrong.items()):
            val_models: dict[str, list[str]] = defaultdict(list)
            for m, val_s in m_vals.items():
                val_models[val_s].append(m)
            for val_s, agreeing in val_models.items():
                if len(agreeing) >= 2:
                    consensus_wrong_checks.append(f"{k}: {len(agreeing)} models agreed on non-oracle {val_s[:80]}")

        # Flag overall_status-only if >=2 models hit >=50%, OR any single model with >=4 trials hits >=75%
        single_model_os_only = [
            m for m in os_only_models
            if len(by_task_model[(tid, m)]) >= 4
            and sum(
                1 for r in by_task_model[(tid, m)]
                if not r.get("all_pass")
                and [ck for ck, cv in (r.get("checks") or {}).items() if not cv] == ["overall_status"]
                and float(r.get("grounding_score") or 0.0) >= 0.9999
                and bool(r.get("work_product_structural_ok"))
            ) / len(by_task_model[(tid, m)]) >= 0.75
        ]
        os_only_flag = len(os_only_models) >= 2 or bool(single_model_os_only)

        if consensus_wrong_checks:
            reasons.extend(consensus_wrong_checks)
        if os_only_flag:
            flagged_os = sorted(set(os_only_models) | set(single_model_os_only))
            reasons.append(f"overall_status_only_fail({len(flagged_os)} models: {','.join(flagged_os)})")
        if grd_drop_models:
            reasons.append("grounding_or_cache_drop: " + ", ".join(grd_drop_models))

        if has_stub:
            cls = "SUSPECT_STUBBED_EXHIBIT"
        elif has_banned:
            cls = "SUSPECT_BANNED_SCHEMA"
        elif consensus_wrong_checks:
            cls = "SUSPECT_ORACLE_OR_SPEC"
        elif os_only_flag:
            cls = "SUSPECT_OVERALL_STATUS_ONLY"
        elif len(m_list) >= 2 and total_t_pass == 0:
            cls = "SUSPECT_UNSOLVABLE_ALL_ZERO"
            reasons.append(f"0/{total_t_runs} passes across {len(m_list)} models")
        elif len(m_list) >= 2 and total_t_pass == total_t_runs:
            cls = "SUSPECT_SATURATED_ALL_PASS"
            reasons.append(f"{total_t_pass}/{total_t_runs} passes across {len(m_list)} models")
        elif grd_drop_models:
            cls = "SUSPECT_GROUNDING_OR_CACHE"
        else:
            cls = "GENUINE_CAPABILITY_SIGNAL"

        class_counts[cls] += 1
        task_reports.append({
            "task_id": tid,
            "classification": cls,
            "models_evaluated": len(m_list),
            "passes": total_t_pass,
            "runs": total_t_runs,
            "reasons": reasons,
        })

    return {
        "summary": {
            "total_runs": total_runs,
            "non_passing_runs": non_passing,
            "overall_status_only_failures": os_only_fails,
            "overall_status_only_pct": round(100.0 * os_only_fails / max(1, non_passing), 1),
            "unique_tasks": len(tasks_set),
            "models": sorted(models_set),
            "static_defect_tasks": sum(1 for tid in tasks_set if tid in defects_map),
            "zero_cells": zero_cells,
            "perfect_cells": perfect_cells,
            "intermediate_cells": mid_cells,
        },
        "by_model": model_summary,
        "classification_counts": dict(class_counts),
        "tasks": task_reports,
    }
