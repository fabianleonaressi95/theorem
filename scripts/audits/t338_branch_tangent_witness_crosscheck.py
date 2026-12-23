#!/usr/bin/env python3
"""T338: independent cross-check of T337's witness differential along M_O.

T337 projects the finite-difference gradient of its frozen hinge-distance
witness onto the numerical kernel of the full T323 constraint Jacobian.
T338 independently differentiates the same scalar along the explicit M_O
configuration curve and compares the normalized branch derivative with that
kernel projection. This tests whether the detected tangent variation is
already realized by the known M_O branch, rather than only by an abstract
kernel vector.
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

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    branch_tangent,
    configuration,
)
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t337_tangent_witness_invariance import (
    LABEL_A,
    LABEL_B,
    audit_sample,
    resolve,
    witness_distance,
)

SAMPLES = [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
DERIVATIVE_STEPS = [1.0e-3, 5.0e-4, 2.5e-4]
TANGENT_STEP = 2.0e-6


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def scalar_at(t, rec_a, rec_b):
    poses, _ = configuration(float(t))
    return witness_distance(poses, rec_a, rec_b)


def branch_speed_and_scalar_derivative(t, body_ids, rec_a, rec_b):
    tangent, origins, tangent_ids = branch_tangent(float(t), eps=TANGENT_STEP)
    if tangent_ids != body_ids:
        raise AssertionError("M_O branch tangent body ordering differs from T323")

    # Quotient the six global SE(3) modes from the explicit branch tangent.
    G = np.zeros((120, 6), dtype=float)
    for i, body_id in enumerate(body_ids):
        origin = np.asarray(origins[body_id], dtype=float)
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    coeff, *_ = np.linalg.lstsq(G, tangent, rcond=None)
    internal_tangent = tangent - G @ coeff
    speed = float(np.linalg.norm(internal_tangent))
    if speed < 1.0e-9:
        raise AssertionError("M_O branch tangent vanished after SE(3) quotient")

    derivatives = []
    for h in DERIVATIVE_STEPS:
        derivatives.append(
            (scalar_at(t+h, rec_a, rec_b) - scalar_at(t-h, rec_a, rec_b))
            / (2.0*h)
        )
    normalized = [abs(d)/speed for d in derivatives]
    convergence = max(
        abs(normalized[i]-normalized[i+1])
        for i in range(len(normalized)-1)
    )
    return {
        "quotiented_branch_tangent_norm": speed,
        "signed_scalar_derivatives": derivatives,
        "normalized_absolute_derivatives": normalized,
        "derivative_convergence_error": convergence,
        "finest_normalized_branch_derivative": normalized[-1],
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    ia, ib = resolve(records, LABEL_A), resolve(records, LABEL_B)
    rec_a, rec_b = records[ia], records[ib]

    reports = []
    for t in SAMPLES:
        branch = branch_speed_and_scalar_derivative(t, body_ids, rec_a, rec_b)
        kernel = audit_sample(t, body_ids, records, rec_a, rec_b)
        projected = kernel["gradient_projection_to_constraint_kernel_norm"]
        direct = branch["finest_normalized_branch_derivative"]
        reports.append({
            "t": t,
            "T337_projected_gradient_norm": projected,
            "T338_normalized_MO_branch_derivative": direct,
            "absolute_crosscheck_error": abs(projected-direct),
            **branch,
            "T337_jacobian_rank": kernel["jacobian_rank"],
            "T337_constraint_inf_norm": kernel["constraint_inf_norm"],
        })

    nonmid = [x for x in reports if abs(x["t"]-0.5) > 1e-12]
    midpoint = next(x for x in reports if abs(x["t"]-0.5) <= 1e-12)
    passed = (
        len(body_ids) == 20 and len(records) == 24
        and all(x["T337_jacobian_rank"] == 113 for x in reports)
        and all(x["T337_constraint_inf_norm"] < 2e-8 for x in reports)
        and all(x["derivative_convergence_error"] < 2e-3 for x in reports)
        and all(x["absolute_crosscheck_error"] < 2e-2 for x in reports)
        and all(x["T338_normalized_MO_branch_derivative"] > 5e-2 for x in nonmid)
        and midpoint["T338_normalized_MO_branch_derivative"] < 2e-3
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "epistemic_status": (
            "NUMERIC_INDEPENDENT_BRANCH_DERIVATIVE_CROSSCHECK; "
            "NOT_AN_EXACT_TANGENT_OR_GLOBAL_COMPONENT_THEOREM"
        ),
        "frozen_labels": [LABEL_A, LABEL_B],
        "sample_count": len(reports),
        "derivative_steps": DERIVATIVE_STEPS,
        "tangent_step": TANGENT_STEP,
        "samples": reports,
        "conclusion": (
            "The T335-labelled distance differential detected by T337 is "
            "independently reproduced by differentiating the same scalar along "
            "the explicit M_O branch, after quotienting global SE(3). At the "
            "six nonsymmetric samples it varies to first order; at t=1/2 the "
            "first derivative cancels numerically. This shows that the witness "
            "is not constant along the sampled M_O branch. It does not show "
            "that the M_T and M_O images intersect, that their scalar ranges "
            "overlap, or that a finite M_T-to-M_O path exists."
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T338 branch-tangent witness cross-check failed")
