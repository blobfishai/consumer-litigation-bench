"""
11-Mode Model Failure Taxonomy & 32-Run Calibration Band Classifier.

Implements Step 3 & Step 5 calibration rules matching the Dec 7 real-record benchmark
methodology:
  - 4 Failure-Mode Classes / 11 Concrete Failure Modes
  - 32-Counted-Run Calibration Band Classifier (`1/32 <= passes <= 16/32` -> KEPT,
    `> 16/32` -> RETIRED_TOO_EASY, `0/32` -> EASED_TOO_HARD; replaced provider/harness
    errors tracked separately and excluded from the counted denominator)
  - Automated knob-tuning recommender for iterative task hardening (`v1 -> v2 -> v3`)
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any


@dataclass(frozen=True)
class FailureModeSpec:
    mode_id: str
    failure_class: str
    title: str
    mechanism: str
    primary_knob: str
    min_knob_trigger: str


FAILURE_CLASSES: tuple[tuple[str, str], ...] = (
    ("context_and_attention_degradation", "1. Context & Attention Degradation"),
    ("multi_hop_and_synthesis_failures", "2. Multi-Hop & Synthesis Failures"),
    ("structural_and_modality_blind_spots", "3. Structural & Modality Blind Spots"),
    ("behavioral_and_output_failures", "4. Behavioral & Output Failures"),
)

FAILURE_MODES: tuple[FailureModeSpec, ...] = (
    # 1. Context & Attention Degradation
    FailureModeSpec(
        mode_id="lost_in_middle",
        failure_class="context_and_attention_degradation",
        title="Lost in the Middle",
        mechanism="Decisive exhibits placed strictly in the middle 40%-60% of the sorted corpus between real sibling distractors.",
        primary_knob="noise_level",
        min_knob_trigger="noise_level >= 2",
    ),
    FailureModeSpec(
        mode_id="attention_dilution",
        failure_class="context_and_attention_degradation",
        title="Attention Dilution (Context Rot)",
        mechanism="Large volume of real redacted sibling files and multi-thread inbox noise lowers signal-to-noise ratio across the workspace.",
        primary_knob="noise_level",
        min_knob_trigger="noise_level >= 1 or clue_level <= 1",
    ),
    FailureModeSpec(
        mode_id="distractor_interference",
        failure_class="context_and_attention_degradation",
        title="Distractor Interference (Hard Negatives)",
        mechanism="Superseded policy drafts and near-miss historical versions contain plausible but obsolete rules/figures.",
        primary_knob="noise_level",
        min_knob_trigger="noise_level >= 1",
    ),
    # 2. Multi-Hop & Synthesis Failures
    FailureModeSpec(
        mode_id="multi_hop_chain",
        failure_class="multi_hop_and_synthesis_failures",
        title="Multi-Hop Reasoning Breakdown",
        mechanism="Answering requires chaining Fact A (legal classification/party role) -> Fact B (controlling counsel addendum / docket stay) -> Fact C (statutory total/window).",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 1",
    ),
    FailureModeSpec(
        mode_id="aggregation_counting",
        failure_class="multi_hop_and_synthesis_failures",
        title="Aggregation & Counting Blindness",
        mechanism="Exhaustive summation across scattered rows in multi-hundred-row legal ESI ledgers with statutory/waiver exclusions.",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 1",
    ),
    FailureModeSpec(
        mode_id="temporal_state_tracking",
        failure_class="multi_hop_and_synthesis_failures",
        title="Temporal & State Tracking Errors",
        mechanism="DatedWorld as_of_date cutoff plus dated addenda overriding earlier statements tests chronological state resolution.",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 1",
    ),
    # 3. Structural & Modality Blind Spots
    FailureModeSpec(
        mode_id="dense_structured_data",
        failure_class="structural_and_modality_blind_spots",
        title="Dense Unstructured vs. Structured Data",
        mechanism="Large raw CSV/XLSX tables with unaligned column keys require exact programmatic filtering instead of prose skimming.",
        primary_knob="noise_level",
        min_knob_trigger="edge_case_level >= 1 or noise_level >= 2",
    ),
    FailureModeSpec(
        mode_id="cross_file_dependency",
        failure_class="structural_and_modality_blind_spots",
        title="Cross-File / Dependency Blindness",
        mechanism="Prerequisite dependency schedule and separate policy addendum override local figures from the primary document.",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 2",
    ),
    FailureModeSpec(
        mode_id="subtle_negation_exception",
        failure_class="structural_and_modality_blind_spots",
        title="Subtle Negation & Exceptions",
        mechanism="One-line Tier-1 statutory or procedural carve-out buried in an ancillary registry memo negates the general legal rule.",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 2",
    ),
    # 4. Behavioral & Output Failures
    FailureModeSpec(
        mode_id="lazy_retrieval_early_stopping",
        failure_class="behavioral_and_output_failures",
        title="Lazy Retrieval / Early Stopping",
        mechanism="Clue-stripped incoming email requests plus read-before-cite enforcement reject solvers that stop at the first matching snippet.",
        primary_knob="clue_level",
        min_knob_trigger="clue_level <= 1 or strictness_level >= 2",
    ),
    FailureModeSpec(
        mode_id="confident_hallucination_missing_needle",
        failure_class="behavioral_and_output_failures",
        title="Confident Hallucination on Missing Needles",
        mechanism="Dedicated missing-stipulation check whose true verdict is INSUFFICIENT_EVIDENCE plus strict literal quote audit penalizes fabrication.",
        primary_knob="edge_case_level",
        min_knob_trigger="edge_case_level >= 3 or strictness_level >= 2",
    ),
)

FAILURE_MODE_BY_ID: dict[str, FailureModeSpec] = {m.mode_id: m for m in FAILURE_MODES}


def failure_mode_catalog() -> list[dict[str, str]]:
    return [
        {
            "mode_id": m.mode_id,
            "failure_class": m.failure_class,
            "title": m.title,
            "mechanism": m.mechanism,
            "primary_knob": m.primary_knob,
            "min_knob_trigger": m.min_knob_trigger,
        }
        for m in FAILURE_MODES
    ]


def map_knobs_to_failure_modes(
    *,
    edge_case_level: int,
    clue_level: int,
    noise_level: int,
    strictness_level: int,
) -> list[str]:
    active: list[str] = []
    if noise_level >= 2:
        active.append("lost_in_middle")
    if noise_level >= 1 or clue_level <= 1:
        active.append("attention_dilution")
    if noise_level >= 1:
        active.append("distractor_interference")
    if edge_case_level >= 1:
        active.extend(["multi_hop_chain", "aggregation_counting", "temporal_state_tracking"])
    if edge_case_level >= 1 or noise_level >= 2:
        active.append("dense_structured_data")
    if edge_case_level >= 2:
        active.extend(["cross_file_dependency", "subtle_negation_exception"])
    if clue_level <= 1 or strictness_level >= 2:
        active.append("lazy_retrieval_early_stopping")
    if edge_case_level >= 3 or strictness_level >= 2:
        active.append("confident_hallucination_missing_needle")
    # Preserve canonical taxonomy order without duplicates
    seen = set(active)
    return [m.mode_id for m in FAILURE_MODES if m.mode_id in seen]


DEFAULT_CALIBRATION_TRIALS = 8


@dataclass(frozen=True)
class BandDecision:
    decision: str  # "KEPT_CALIBRATED" | "RETIRED_TOO_EASY" | "EASED_TOO_HARD" | "INSUFFICIENT_RUNS"
    counted_runs: int
    passes: int
    replaced_attempts: int
    pass_rate: float
    pass_at_k: float
    pass_pow_k: float
    wilson_low: float
    wilson_high: float
    in_target_band: bool
    in_sweet_spot: bool
    reason: str


def _wilson_ci(passes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n <= 0:
        return (0.0, 1.0)
    p = passes / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)) / denom
    return (max(0.0, round(center - half, 4)), min(1.0, round(center + half, 4)))


def classify_calibration_band(
    *,
    passes: int,
    counted_runs: int,
    replaced_attempts: int = 0,
    target_runs: int = DEFAULT_CALIBRATION_TRIALS,
    max_pass_rate: float = 0.50,
    sweet_spot_range: tuple[float, float] = (0.125, 0.50),
) -> BandDecision:
    """
    Mercor AccountingBench (k=8: Mean Score, Pass@8, Pass^8) & Dec 7 Calibration Rule:
      - Only valid counted runs enter the denominator (`replaced_attempts` tracked separately).
      - `Pass@k`: 1.0 if at least 1 of k attempts passes 100% of criteria, else 0.0.
      - `Pass^k`: 1.0 if all k of k attempts pass 100% of criteria, else 0.0.
      - A task with `passes > floor(target_runs * max_pass_rate)` (e.g. > 4/8) is `RETIRED_TOO_EASY`
        -> automatically harden knobs (`v1 -> v2 -> v3`).
      - A task with `0` passes across `target_runs` counted runs (`Pass@k == 0`) is `EASED_TOO_HARD`.
      - A task with `1 <= passes <= floor(target_runs * max_pass_rate)` (e.g. `1/8 .. 4/8`,
        giving `Pass@8 = 100%` and `Pass^8 = 0%`) is `KEPT_CALIBRATED`.
    """
    if counted_runs <= 0:
        return BandDecision(
            decision="INSUFFICIENT_RUNS",
            counted_runs=0,
            passes=0,
            replaced_attempts=replaced_attempts,
            pass_rate=0.0,
            pass_at_k=0.0,
            pass_pow_k=0.0,
            wilson_low=0.0,
            wilson_high=1.0,
            in_target_band=False,
            in_sweet_spot=False,
            reason="No valid counted runs recorded yet.",
        )

    rate = passes / counted_runs
    pass_at_k = 1.0 if passes >= 1 else 0.0
    pass_pow_k = 1.0 if (counted_runs >= target_runs and passes == counted_runs) else 0.0
    w_lo, w_hi = _wilson_ci(passes, counted_runs)
    max_allowed = int(math.floor(target_runs * max_pass_rate))

    if passes > max_allowed or (counted_runs >= target_runs and rate > max_pass_rate):
        return BandDecision(
            decision="RETIRED_TOO_EASY",
            counted_runs=counted_runs,
            passes=passes,
            replaced_attempts=replaced_attempts,
            pass_rate=round(rate, 4),
            pass_at_k=pass_at_k,
            pass_pow_k=pass_pow_k,
            wilson_low=w_lo,
            wilson_high=w_hi,
            in_target_band=False,
            in_sweet_spot=False,
            reason=f"Pass rate {passes}/{counted_runs} ({rate*100:.1f}%) exceeds >50% cap ({max_allowed}/{target_runs}); auto-harden knobs.",
        )

    if counted_runs < target_runs:
        if target_runs >= 16 and counted_runs >= 8 and rate > 0.625:
            return BandDecision(
                decision="RETIRED_TOO_EASY",
                counted_runs=counted_runs,
                passes=passes,
                replaced_attempts=replaced_attempts,
                pass_rate=round(rate, 4),
                pass_at_k=pass_at_k,
                pass_pow_k=pass_pow_k,
                wilson_low=w_lo,
                wilson_high=w_hi,
                in_target_band=False,
                in_sweet_spot=False,
                reason=f"Early retirement: {passes}/{counted_runs} ({rate*100:.1f}%) strongly exceeds 50% cap.",
            )
        return BandDecision(
            decision="INSUFFICIENT_RUNS",
            counted_runs=counted_runs,
            passes=passes,
            replaced_attempts=replaced_attempts,
            pass_rate=round(rate, 4),
            pass_at_k=pass_at_k,
            pass_pow_k=pass_pow_k,
            wilson_low=w_lo,
            wilson_high=w_hi,
            in_target_band=(1 <= passes <= max_allowed and rate <= max_pass_rate),
            in_sweet_spot=(sweet_spot_range[0] <= rate <= sweet_spot_range[1]),
            reason=f"{counted_runs}/{target_runs} counted runs completed ({passes} passes; {replaced_attempts} replaced).",
        )

    if passes == 0:
        return BandDecision(
            decision="EASED_TOO_HARD",
            counted_runs=counted_runs,
            passes=0,
            replaced_attempts=replaced_attempts,
            pass_rate=0.0,
            pass_at_k=0.0,
            pass_pow_k=0.0,
            wilson_low=w_lo,
            wilson_high=w_hi,
            in_target_band=False,
            in_sweet_spot=False,
            reason=f"0/{counted_runs} passes (Pass@{target_runs}=0.0%); inspect for ambiguity or ease one knob.",
        )

    in_sweet = sweet_spot_range[0] <= rate <= sweet_spot_range[1]
    return BandDecision(
        decision="KEPT_CALIBRATED",
        counted_runs=counted_runs,
        passes=passes,
        replaced_attempts=replaced_attempts,
        pass_rate=round(rate, 4),
        pass_at_k=pass_at_k,
        pass_pow_k=pass_pow_k,
        wilson_low=w_lo,
        wilson_high=w_hi,
        in_target_band=True,
        in_sweet_spot=in_sweet,
        reason=(
            f"Calibrated in target band: {passes}/{counted_runs} ({rate*100:.1f}%, "
            f"Pass@{target_runs}={pass_at_k*100:.0f}%, Pass^{target_runs}={pass_pow_k*100:.0f}%, "
            f"{replaced_attempts} replaced)."
        ),
    )


def classify_32_run_band(
    *,
    passes: int,
    counted_runs: int,
    replaced_attempts: int = 0,
    target_runs: int = 32,
    max_pass_rate: float = 0.50,
    sweet_spot_range: tuple[float, float] = (0.15, 0.45),
) -> BandDecision:
    return classify_calibration_band(
        passes=passes,
        counted_runs=counted_runs,
        replaced_attempts=replaced_attempts,
        target_runs=target_runs,
        max_pass_rate=max_pass_rate,
        sweet_spot_range=sweet_spot_range,
    )


def recommend_knob_adjustment(
    *,
    decision: str,
    edge_case_level: int,
    clue_level: int,
    noise_level: int,
    strictness_level: int,
) -> dict[str, Any]:
    """
    Deterministically compute the next knob tuple when a task is RETIRED_TOO_EASY or EASED_TOO_HARD.
    Order of hardening tuning follows the Dec 7 protocol:
      1. Strip prompt clues into incoming emails (`clue_level` 3 -> 1)
      2. Inject historical edge cases (`edge_case_level` 0 -> 1 -> 2 -> 3)
      3. Add real-archive distractors + middle burial (`noise_level` 0 -> 1 -> 2 -> 3)
      4. Tighten prohibited-action & read-before-cite gates (`strictness_level` 0 -> 2 -> 3)
    """
    e, c, n, s = edge_case_level, clue_level, noise_level, strictness_level
    action = "keep"
    if decision == "RETIRED_TOO_EASY":
        action = "harden"
        if c > 1:
            c = 1
            e = max(e, 1)
            n = max(n, 1)
            s = max(s, 1)
        elif e < 2 or n < 2 or s < 2:
            e = min(3, max(e, 2))
            n = min(3, max(n, 2))
            s = min(3, max(s, 2))
            c = min(c, 1)
        else:
            e = min(3, e + 1)
            c = max(0, c - 1)
            n = min(3, n + 1)
            s = min(3, s + 1)
    elif decision == "EASED_TOO_HARD":
        action = "ease"
        if c < 2:
            c = min(3, c + 1)
        elif n > 1:
            n = max(0, n - 1)
        elif e > 1:
            e = max(0, e - 1)
        elif s > 1:
            s = max(0, s - 1)

    return {
        "action": action,
        "edge_case_level": e,
        "clue_level": c,
        "noise_level": n,
        "strictness_level": s,
        "targeted_failure_modes": map_knobs_to_failure_modes(
            edge_case_level=e,
            clue_level=c,
            noise_level=n,
            strictness_level=s,
        ),
    }
