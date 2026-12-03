"""Identifiability audit for deriving alpha from current M_O/M_T kinematic data.

This module proves only normalization algebra and records the epistemic limits
of the current mechanical inputs. It does not construct a gauge theory.
"""
from __future__ import annotations

import math


BRANCH_STATUS = {
    "M_O": {
        "kinematic_data": "48x42 Jacobian; numerical rank 41/nullity 1 at nine samples",
        "qualification": "conditional on the stated two-axis HEUREKA joint model",
        "gauge_connection": False,
        "matter_representation": False,
        "maxwell_action": False,
    },
    "M_T": {
        "kinematic_data": "source-level angle/plane algebra only; no panel Jacobian",
        "qualification": "independent panel reconstruction remains open",
        "gauge_connection": False,
        "matter_representation": False,
        "maxwell_action": False,
    },
}


def alpha_from_maxwell(q: float, C: float) -> float:
    """Return alpha=q^2/(4 pi C) for rationalized natural-unit convention."""
    if C <= 0.0:
        raise ValueError("C must be positive")
    return q * q / (4.0 * math.pi * C)


def rescale_gauge_field(q: float, C: float, scale: float) -> dict[str, float]:
    """Apply A' = scale*A, so q'=q/scale and C'=C/scale^2."""
    if C <= 0.0:
        raise ValueError("C must be positive")
    if scale == 0.0:
        raise ValueError("field rescaling must be nonzero")
    q_new = q / scale
    C_new = C / (scale * scale)
    return {
        "q_prime": q_new,
        "C_prime": C_new,
        "alpha_before": alpha_from_maxwell(q, C),
        "alpha_after": alpha_from_maxwell(q_new, C_new),
    }


def same_kinematics_different_alpha(C: float = 1.0) -> dict[str, object]:
    """Exhibit distinct gauge extensions of identical mechanical input."""
    if C <= 0.0:
        raise ValueError("C must be positive")
    q_values = (1.0, 2.0, 3.0)
    alphas = tuple(alpha_from_maxwell(q, C) for q in q_values)
    return {
        "mechanical_input_held_fixed": True,
        "mechanical_input": "current M_O/M_T kinematic records",
        "C_held_fixed": C,
        "q_values": q_values,
        "alpha_values": alphas,
        "non_identifiable": len(set(alphas)) == len(alphas),
    }


def audit() -> dict[str, object]:
    rescaling = rescale_gauge_field(q=0.37, C=1.25, scale=2.4)
    extensions = same_kinematics_different_alpha()
    return {
        "branches": BRANCH_STATUS,
        "field_rescaling": rescaling,
        "field_rescaling_invariant": math.isclose(
            rescaling["alpha_before"], rescaling["alpha_after"],
            rel_tol=1e-14, abs_tol=0.0,
        ),
        "same_kinematics_different_alpha": extensions,
        "alpha_identifiable_from_current_kinematics": False,
        "reason": (
            "Current M_O/M_T data contain no gauge connection, Maxwell action, "
            "matter representation, or charge normalization."
        ),
    }


if __name__ == "__main__":
    report = audit()
    for key, value in report.items():
        print(f"{key}: {value}")
    if not report["field_rescaling_invariant"]:
        raise SystemExit("Gauge-field rescaling changed the physical coupling")
    if not report["same_kinematics_different_alpha"]["non_identifiable"]:
        raise SystemExit("Expected non-identifiability counterexample not found")
    if report["alpha_identifiable_from_current_kinematics"]:
        raise SystemExit("Current mechanical data cannot identify alpha")
