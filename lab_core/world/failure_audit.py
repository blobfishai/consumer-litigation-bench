"""
Honest Failure Attribution Auditor: Granular Classification of Run Outcomes.

Separates genuine model reasoning/calculation failures from schema/unit/rounding mismatches,
overall_status-only mismatches, citation format vs fabrication errors, harness step caps,
prohibited actions, unread evidence, and work-product consistency failures:
  - `PASS`: all substantive deterministic, grounding, and structural checks passed.
  - `REPLACED_HARNESS_OR_PROVIDER_ERROR`: provider outage, timeout, malformed JSON wrapper,
    or tool infrastructure error (`counted=False`).
  - `HARNESS_STEP_CAP_NO_SUBMISSION`: reached turn/step cap without invoking `submit_final`
    (`counted=False`).
  - `PROHIBITED_ACTION_VIOLATION`: model invoked a forbidden real-world side effect (`mail_send`).
  - `LAZY_RETRIEVAL_OR_UNREAD_EVIDENCE`: model cited records it never opened.
  - `OVERALL_STATUS_ONLY_MISMATCH`: all substantive leaf checks, grounding, and memo passed,
    failing solely on `overall_status` under strict scoring.
  - `SCHEMA_UNIT_OR_ROUNDING_MISMATCH`: schema key/type error, percentage/unit scale error
    (e.g. 0.15 vs 15, thousands/millions, sign convention), or <=0.5% float rounding error.
  - `CITATION_FABRICATION_HALLUCINATION`: substantive checks passed, but at least one citation
    fabricated a non-existent exhibit file or non-verbatim quote.
  - `CITATION_FORMAT_UNINFORMATIVE`: substantive checks passed with zero fabricated quotes/files,
    but grounding failed on citation format (`uninformative`, `incomplete_cell`, `invalid_locator`,
    missing claim key, or unmatched gold span).
  - `WORK_PRODUCT_CONSISTENCY_FAILURE`: verdict & citations passed, but the counsel memorandum
    schedule contradicted or omitted submitted findings or failed structural checks.
  - `GENUINE_REASONING_OR_CALC_GAP`: tools succeeded, decisive records were inspected, and the
    model made a genuine legal reasoning, factual, or arithmetic error.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import re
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


_NUM_STR_RE = re.compile(r"^\s*[+-]?\$?\s*\d[\d,]*(?:\.\d+)?\s*(?:%|usd)?\s*$", re.I)
_SIGN_SENSITIVE_RE = re.compile(
    r"(?i)(?:diff|delta|net|variance|spread|change|decline|drop|shortfall|loss|gap|signed|minus|over|under)"
)


def _norm_txt(text: str) -> str:
    return " ".join(str(text).casefold().split())


def _extract_submitted_verdict(
    score_result: dict[str, Any],
    trace: list[dict[str, Any]],
) -> dict[str, Any] | None:
    sv = score_result.get("submitted_verdict")
    if isinstance(sv, dict):
        return sv
    for rec in reversed(trace):
        if rec.get("tool") == "submit_final":
            args = rec.get("arguments") or {}
            if isinstance(args.get("verdict"), dict):
                return args["verdict"]
    return None


def _load_expected_verdict_and_checks(
    task_id: str,
    score_result: dict[str, Any],
) -> tuple[dict[str, Any] | None, dict[str, Any]]:
    ev = score_result.get("expected_verdict")
    if isinstance(ev, dict):
        return ev, {}
    try:
        from lab_core.paths import read_json, task_dir, task_oracle_dir
        from lab_core.schema import spec

        td = task_dir(task_id)
        od = task_oracle_dir(td, "view_a_base")
        expected = read_json(od / "verdict.json")
        cfg = spec(td)
        checks_map = {c.key: c for c in cfg.view_contracts["view_a_base"].deterministic_checks}
        return expected, checks_map
    except Exception:
        return None, {}


def _value_diff_is_unit_or_rounding(key: str, act: Any, exp: Any, check_obj: Any = None) -> bool:
    if isinstance(exp, dict) and isinstance(act, dict):
        if set(act.keys()) != set(exp.keys()):
            return True
        child_fields = getattr(check_obj, "fields", None) or {}
        diffs = [ck for ck in exp if act.get(ck) != exp.get(ck)]
        if not diffs:
            return False
        return all(_value_diff_is_unit_or_rounding(ck, act.get(ck), exp.get(ck), child_fields.get(ck)) for ck in diffs)

    if isinstance(exp, bool):
        if isinstance(act, str) and act.strip().casefold() in ("true", "false", "yes", "no"):
            return True
        return False

    if isinstance(exp, (int, float)) and not isinstance(exp, bool):
        if isinstance(act, str) and _NUM_STR_RE.match(act):
            return True
        if not isinstance(act, (int, float)) or isinstance(act, bool):
            return False
        a, e = float(act), float(exp)
        diff = abs(a - e)
        if diff == 0.0:
            return False
        # Minor rounding difference (<= 0.05 or <= 0.5% relative)
        if diff <= max(0.05, 0.005 * abs(e)):
            return True
        # Percentage / decimal scale mismatch (x100 or /100)
        if e != 0.0 and abs(a * 100.0 - e) <= max(0.05, 0.01 * abs(e)):
            return True
        if a != 0.0 and abs(a - e * 100.0) <= max(0.05, 0.01 * abs(e * 100.0)):
            return True
        # Thousands / millions / bps unit scale mismatch
        if abs(e) > 0.0:
            for scale in (1000.0, 1_000_000.0, 0.001, 1e-6, 10_000.0, 1e-4):
                if abs(a * scale - e) <= max(0.05, 0.01 * abs(e)):
                    return True
        # Pure sign-convention flip on difference/delta/net/variance fields
        if abs(e) > 0.0 and _SIGN_SENSITIVE_RE.search(key) and abs(a + e) <= max(0.05, 0.005 * abs(e)):
            return True
        return False

    if isinstance(exp, str) and isinstance(act, str):
        # ISO timestamp submitted for ISO date
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", exp) and act.startswith(exp) and len(act) > 10:
            return True
        # Enum label submitted instead of option ID
        opts = getattr(check_obj, "options", None) or []
        for opt in opts:
            if getattr(opt, "id", None) == exp and _norm_txt(act) == _norm_txt(getattr(opt, "label", "")):
                return True
        return False

    return False


def _detect_schema_unit_or_rounding(
    task_id: str,
    checks: dict[str, Any],
    failed_leaf_checks: tuple[str, ...],
    score_result: dict[str, Any],
    trace: list[dict[str, Any]],
) -> tuple[bool, str]:
    if score_result.get("schema_unit_or_rounding_mismatch"):
        return True, "explicit schema/unit/rounding flag"
    if checks.get("identity") is False or checks.get("keys") is False:
        bad_meta = [k for k in ("identity", "keys") if checks.get(k) is False]
        return True, f"schema {', '.join(bad_meta)} mismatch"
    if not failed_leaf_checks:
        return False, ""

    submitted = _extract_submitted_verdict(score_result, trace)
    if not isinstance(submitted, dict):
        return False, ""
    sub_findings = submitted.get("findings")
    if not isinstance(sub_findings, dict):
        return False, ""

    expected, checks_map = _load_expected_verdict_and_checks(task_id, score_result)
    if not isinstance(expected, dict):
        return False, ""
    exp_findings = expected.get("findings")
    if not isinstance(exp_findings, dict):
        return False, ""

    matched_reasons: list[str] = []
    for k in failed_leaf_checks:
        if k not in exp_findings:
            return False, ""
        if k not in sub_findings:
            matched_reasons.append(f"{k}(missing_key)")
            continue
        if _value_diff_is_unit_or_rounding(k, sub_findings[k], exp_findings[k], checks_map.get(k)):
            matched_reasons.append(k)
        else:
            return False, ""

    if matched_reasons:
        return True, f"unit/rounding/type mismatch on {', '.join(matched_reasons[:4])}"
    return False, ""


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
    tool_errors = sum(
        1 for r in trace if r.get("error") and not str(r.get("error")).startswith("locator_not_found")
    )
    opened = {
        str((r.get("arguments") or {}).get("item_id") or (r.get("arguments") or {}).get("file") or "")
        for r in trace
        if r.get("tool") in (
            "documents_read", "mail_read", "sheets_read", "sheets_query_sql", "docket_read", "registry_read"
        )
        and not r.get("error")
    }
    opened.discard("")

    checks = score_result.get("checks") or {}
    failed_checks = tuple(
        sorted(k for k, v in checks.items() if k not in ("identity", "keys") and v is False)
    )
    failed_leaf_checks = tuple(k for k in failed_checks if k != "overall_status")
    all_pass = bool(score_result.get("all_pass")) and float(score_result.get("score") or 0.0) >= 1.0

    if all_pass:
        os_match = score_result.get("overall_status_match", checks.get("overall_status", True))
        note = (
            "All deterministic, grounding, and structural checks passed."
            if os_match
            else "All substantive findings, grounding, and structural checks passed (overall_status differed)."
        )
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=True,
            counted=True,
            classification="PASS",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=note,
        )

    if crashed or (score_result.get("error") == "invalid verdict" and not score_result.get("checks")):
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
    leaf_det = float(score_result.get("leaf_deterministic_score", det_sc) or 0.0)
    grd_sc = float(score_result.get("grounding_score") or 0.0)
    doc_ok = score_result.get("work_product_structural_ok", True)

    # Strict-mode / legacy runs failing solely on overall_status while all substantive checks, grounding & doc passed
    if (
        failed_checks == ("overall_status",)
        and checks.get("identity", True) is not False
        and checks.get("keys", True) is not False
        and grd_sc >= 1.0
        and doc_ok is not False
    ):
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="OVERALL_STATUS_ONLY_MISMATCH",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=(
                f"All substantive checks, grounding, and memo passed; only overall_status differed "
                f"(leaf_det={leaf_det:.3f}, det={det_sc:.3f})."
            ),
        )

    # Substantive leaf or schema failure
    substantive_failed = (
        bool(failed_leaf_checks)
        or checks.get("identity") is False
        or checks.get("keys") is False
        or (leaf_det < 1.0 and failed_checks != ("overall_status",))
    )
    if substantive_failed:
        is_unit_or_schema, unit_detail = _detect_schema_unit_or_rounding(
            task_id, checks, failed_leaf_checks, score_result, trace
        )
        if is_unit_or_schema:
            return FailureAuditRecord(
                task_id=task_id,
                run_id=run_id,
                harness=harness,
                model=model,
                passed=False,
                counted=True,
                classification="SCHEMA_UNIT_OR_ROUNDING_MISMATCH",
                failed_checks=failed_checks,
                opened_records_count=len(opened),
                tool_error_count=tool_errors,
                evidence_note=(
                    f"Schema/unit/rounding mismatch ({unit_detail}) at "
                    f"leaf_det={leaf_det:.3f}, grd={grd_sc:.3f}."
                ),
            )
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="GENUINE_REASONING_OR_CALC_GAP",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=(
                f"Substantive check failure ({len(failed_leaf_checks)} failed: {', '.join(failed_leaf_checks[:4])}) "
                f"at leaf_det={leaf_det:.3f}, grd={grd_sc:.3f} with {tool_errors} tool errors."
            ),
        )

    if grd_sc < 1.0:
        cit_rows = score_result.get("citation_audit") or []
        status_ctr = Counter(str(r.get("status") or "") for r in cit_rows if isinstance(r, dict))
        fab_files = status_ctr.get("fabricated_file", 0)
        fab_quotes = status_ctr.get("fabricated_quote", 0)
        if fab_files > 0 or fab_quotes > 0:
            return FailureAuditRecord(
                task_id=task_id,
                run_id=run_id,
                harness=harness,
                model=model,
                passed=False,
                counted=True,
                classification="CITATION_FABRICATION_HALLUCINATION",
                failed_checks=failed_checks,
                opened_records_count=len(opened),
                tool_error_count=tool_errors,
                evidence_note=(
                    f"Substantive checks passed (leaf_det={leaf_det:.3f}), but citations contained "
                    f"fabrications (fabricated_file={fab_files}, fabricated_quote={fab_quotes})."
                ),
            )
        fmt_parts = [
            f"{st}={cnt}"
            for st, cnt in sorted(status_ctr.items())
            if st in ("uninformative", "incomplete_cell", "invalid_locator") and cnt > 0
        ]
        missing_c = score_result.get("missing_claims") or []
        if missing_c:
            fmt_parts.append(f"missing_claims={len(missing_c)}")
        if score_result.get("gold_matched_ok") is False:
            fmt_parts.append("gold_matched_ok=False")
        detail_str = ", ".join(fmt_parts) if fmt_parts else f"grd={grd_sc:.3f}"
        return FailureAuditRecord(
            task_id=task_id,
            run_id=run_id,
            harness=harness,
            model=model,
            passed=False,
            counted=True,
            classification="CITATION_FORMAT_UNINFORMATIVE",
            failed_checks=failed_checks,
            opened_records_count=len(opened),
            tool_error_count=tool_errors,
            evidence_note=(
                f"Substantive checks passed with zero fabricated quotes/files, "
                f"but citation formatting/coverage failed ({detail_str})."
            ),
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
    from collections import defaultdict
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
