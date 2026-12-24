"""Calibration failure-mode taxonomy, 32-run band classifier, and 4-knob task hardener."""

from .hardening_knobs import (
    PRESET_V1_BASE,
    PRESET_V2_CALIBRATED,
    PRESET_V3_ADVERSARIAL,
    CalibrationKnobs,
    HardenedTaskReceipt,
    apply_hardening_knobs,
    verify_hardened_grader_invariants,
)
from .taxonomy import (
    DEFAULT_CALIBRATION_TRIALS,
    FAILURE_CLASSES,
    FAILURE_MODES,
    BandDecision,
    FailureModeSpec,
    classify_32_run_band,
    classify_calibration_band,
    failure_mode_catalog,
    map_knobs_to_failure_modes,
    recommend_knob_adjustment,
)

__all__ = [
    "BandDecision",
    "CalibrationKnobs",
    "DEFAULT_CALIBRATION_TRIALS",
    "FAILURE_CLASSES",
    "FAILURE_MODES",
    "FailureModeSpec",
    "HardenedTaskReceipt",
    "PRESET_V1_BASE",
    "PRESET_V2_CALIBRATED",
    "PRESET_V3_ADVERSARIAL",
    "apply_hardening_knobs",
    "classify_32_run_band",
    "classify_calibration_band",
    "failure_mode_catalog",
    "map_knobs_to_failure_modes",
    "recommend_knob_adjustment",
    "verify_hardened_grader_invariants",
]
