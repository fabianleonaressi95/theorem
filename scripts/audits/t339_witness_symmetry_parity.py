#!/usr/bin/env python3
"""T339: numerical reflection-symmetry and derivative-parity audit for T335.

T338 compared the M_O branch derivative with the T337 constraint-kernel
projection. T339 asks a complementary question: does the frozen T335 scalar
numerically obey reflection symmetry t -> 1-t along the explicit M_O curve?
It samples the scalar directly, checks derivative oddness, and measures
central-difference convergence. This is a numerical diagnostic, not an exact
symmetry proof or a global component-separation theorem.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration
from scripts.audits.t337_tangent_witness_invariance import (
    LABEL_A,
    LABEL_B,
    resolve,
    witness_distance,
)

SAMPLES = [0.125 + 0.0625 * k for k in range(13)]
STEPS = [1.0e-3, 5.0e-4, 2.5e-4]
SYMMETRY_TOL = 2.0e-8
DERIVATIVE_PARITY_TOL = 2.0e-3
DERIVATIVE_CONVERGENCE_TOL = 2.0e-3
MIDPOINT_DERIVATIVE_TOL = 2.0e-3


def scalar_at(t: float, rec_a, rec_b) -> float:
    poses, _ = configuration(float(t))
    return witness_distance(poses, rec_a, rec_b)


def first_derivatives(t: float, rec_a, rec_b):
    values = []
    for h in STEPS:
        values.append(
            (scalar_at(t + h, rec_a, rec_b)
             - scalar_at(t - h, rec_a, rec_b)) / (2.0 * h)
        )
    return values


def second_derivatives(t: float, rec_a, rec_b):
    center = scalar_at(t, rec_a, rec_b)
    return [
        (scalar_at(t + h, rec_a, rec_b) - 2.0 * center
         + scalar_at(t - h, rec_a, rec_b)) / (h * h)
        for h in STEPS
    ]


def audit():
    _, records = __import__(
        "scripts.audits.t323_nonlinear_se20_constraint_map",
        fromlist=["body_local_joint_data"],
    ).body_local_joint_data(0.5)
    rec_a = records[resolve(records, LABEL_A)]
    rec_b = records[resolve(records, LABEL_B)]

    values = {t: scalar_at(t, rec_a, rec_b) for t in SAMPLES}
    derivatives = {t: first_derivatives(t, rec_a, rec_b) for t in SAMPLES}
    second_mid = second_derivatives(0.5, rec_a, rec_b)

    pairs = []
    for t in SAMPLES:
        mirror = 1.0 - t
        if t > mirror:
            continue
        d0, d1 = values[t], values[mirror]
        deriv0, deriv1 = derivatives[t], derivatives[mirror]
        pairs.append({
            "t": t,
            "mirror_t": mirror,
            "distance_t": d0,
            "distance_mirror": d1,
            "absolute_reflection_error": abs(d0 - d1),
            "signed_derivatives_by_step_t": deriv0,
            "signed_derivatives_by_step_mirror": deriv1,
            "derivative_oddness_error_by_step": [
                abs(a + b) for a, b in zip(deriv0, deriv1)
            ],
        })

    max_symmetry = max(x["absolute_reflection_error"] for x in pairs)
    max_oddness = max(
        err for x in pairs for err in x["derivative_oddness_error_by_step"]
    )
    max_derivative = max(
        abs(v) for row in derivatives.values() for v in row
    )
    parity_scale = max(1.0, max_derivative)
    max_relative_oddness = max_oddness / parity_scale
    convergence = max(
        abs(row[i] - row[i + 1])
        for row in derivatives.values()
        for i in range(len(STEPS) - 1)
    )
    convergence_scale = max(1.0, max_derivative)
    max_relative_convergence = convergence / convergence_scale
    midpoint_first = max(abs(x) for x in derivatives[0.5])

    passed = (
        len(SAMPLES) == 13
        and len(pairs) == 7
        and all(math.isfinite(v) for v in values.values())
        and max_symmetry < SYMMETRY_TOL
        and max_relative_oddness < DERIVATIVE_PARITY_TOL
        and max_relative_convergence < DERIVATIVE_CONVERGENCE_TOL
        and midpoint_first < MIDPOINT_DERIVATIVE_TOL
        and all(math.isfinite(x) for x in second_mid)
    )

    return {
        "status": "PASS" if passed else "FAIL",
        "epistemic_status": (
            "NUMERIC_REFLECTION_SYMMETRY_AND_DERIVATIVE_PARITY_AUDIT; "
            "NOT_AN_EXACT_SYMMETRY_THEOREM; GLOBAL_SEPARATION_OPEN"
        ),
        "frozen_labels": [LABEL_A, LABEL_B],
        "sample_count": len(SAMPLES),
        "reflection_pairs_including_midpoint": len(pairs),
        "finite_difference_steps": STEPS,
        "thresholds": {
            "distance_reflection_absolute": SYMMETRY_TOL,
            "derivative_oddness_relative": DERIVATIVE_PARITY_TOL,
            "derivative_convergence_relative": DERIVATIVE_CONVERGENCE_TOL,
            "midpoint_first_derivative_absolute": MIDPOINT_DERIVATIVE_TOL,
        },
        "max_distance_reflection_error": max_symmetry,
        "max_derivative_oddness_error": max_oddness,
        "max_relative_derivative_oddness_error": max_relative_oddness,
        "max_relative_derivative_step_convergence_error": max_relative_convergence,
        "midpoint_signed_first_derivatives": derivatives[0.5],
        "midpoint_second_derivatives": second_mid,
        "sampled_distance_range": [
            min(values.values()), max(values.values())
        ],
        "pairs": pairs,
        "interpretation": (
            "The audit tests whether the T335-labelled distance is numerically "
            "even about t=1/2 on the sampled M_O interval. If the checks pass, "
            "the paired first derivatives are numerically opposite and the "
            "midpoint first derivative numerically cancels. The midpoint "
            "second derivative is reported as a curvature diagnostic. No "
            "exact identity, monotonicity on the full interval, M_T/M_O range "
            "separation, or global path obstruction is proved."
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T339 reflection-symmetry/parity audit failed")
