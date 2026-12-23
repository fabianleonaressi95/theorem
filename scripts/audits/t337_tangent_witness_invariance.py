#!/usr/bin/env python3
"""T337: numerical tangent-space test for the frozen T335 scalar on M_O.

At each sampled M_O configuration, this computes the full finite-pose
constraint Jacobian of T323 and the differential of the T335-labelled
panel-hinge-point distance.  It tests whether that differential annihilates
the numerically computed Jacobian kernel (including the six global SE(3)
gauge directions).  This is a local first-order test, not a proof of global
constancy or connected-component separation.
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
from scripts.audits.t323_nonlinear_se20_constraint_map import (
    body_local_joint_data,
    finite_difference_jacobian,
    nonlinear_constraints,
    perturb_pose_vector,
)

LABEL_A = (("panel", (-1, -1, -1)), ("dap", 3))
LABEL_B = (("panel", (1, -1, -1)), ("dap", 5))
SAMPLES = [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
POSE_EPS = 2.0e-6
SCALAR_EPS = 2.0e-6


def resolve(records, label):
    panel, dap = label
    hits = [
        i for i, rec in enumerate(records)
        if tuple(rec["panel_id"]) == tuple(panel)
        and tuple(rec["dap_id"]) == tuple(dap)
    ]
    if len(hits) != 1:
        raise AssertionError(f"expected unique record for {label}, got {hits}")
    return hits[0]


def marked_point(poses, record):
    origin, rotation = poses[record["panel_id"]]
    return np.asarray(origin) + np.asarray(rotation) @ record["panel_point"]


def witness_distance(poses, rec_a, rec_b):
    return float(np.linalg.norm(marked_point(poses, rec_a) -
                                marked_point(poses, rec_b)))


def scalar_gradient(poses, body_ids, rec_a, rec_b, eps=SCALAR_EPS):
    grad = np.zeros(120, dtype=float)
    for k in range(120):
        plus = perturb_pose_vector(poses, body_ids, k, eps)
        minus = perturb_pose_vector(poses, body_ids, k, -eps)
        grad[k] = (witness_distance(plus, rec_a, rec_b) -
                   witness_distance(minus, rec_a, rec_b)) / (2.0 * eps)
    return grad


def audit_sample(t, body_ids, records, rec_a, rec_b):
    poses, _ = configuration(float(t))
    residual = float(np.linalg.norm(
        nonlinear_constraints(poses, body_ids, records), ord=np.inf
    ))
    jac = finite_difference_jacobian(poses, body_ids, records, eps=POSE_EPS)
    _, singular, vh = np.linalg.svd(jac, full_matrices=True)
    tol = max(jac.shape) * np.finfo(float).eps * float(singular[0]) * 100.0
    rank = int(np.sum(singular > tol))
    null_basis = vh[rank:, :]
    grad = scalar_gradient(poses, body_ids, rec_a, rec_b)
    null_coeff = null_basis @ grad
    projected = null_basis.T @ null_coeff
    grad_norm = float(np.linalg.norm(grad))
    projected_norm = float(np.linalg.norm(projected))
    return {
        "t": float(t),
        "constraint_inf_norm": residual,
        "jacobian_rank": rank,
        "nullity": int(120-rank),
        "witness_distance": witness_distance(poses, rec_a, rec_b),
        "scalar_gradient_norm": grad_norm,
        "gradient_projection_to_constraint_kernel_norm": projected_norm,
        "relative_kernel_component": projected_norm / max(grad_norm, 1e-30),
        "smallest_nonzero_singular_value": float(singular[rank-1]) if rank else 0.0,
        "largest_numerical_null_singular_value": float(singular[rank]) if rank < 120 else 0.0,
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    ia, ib = resolve(records, LABEL_A), resolve(records, LABEL_B)
    rec_a, rec_b = records[ia], records[ib]
    samples = [audit_sample(t, body_ids, records, rec_a, rec_b)
               for t in SAMPLES]
    return {
        "status": "PASS" if (
            len(body_ids) == 20 and len(records) == 24
            and all(x["constraint_inf_norm"] < 2e-8 for x in samples)
            and all(x["jacobian_rank"] == 113 for x in samples)
            and all(math.isfinite(x["relative_kernel_component"]) for x in samples)
        ) else "FAIL",
        "frozen_labels": [LABEL_A, LABEL_B],
        "resolved_record_indices": [ia, ib],
        "sample_count": len(samples),
        "samples": samples,
        "interpretation": (
            "The projected gradient measures the first-order variation of the "
            "T335-labelled distance along the numerical tangent space of the "
            "full T323 constraint equations at each sampled M_O pose. A value "
            "near zero supports only infinitesimal constancy at that sampled "
            "point; a clearly nonzero value exhibits an infinitesimal allowed "
            "direction changing the scalar. Neither outcome alone proves "
            "global constancy, global non-constancy, or component separation."
        ),
        "epistemic_status": (
            "NUMERIC_FINITE_DIFFERENCE_JACOBIAN_AND_SCALAR_DIFFERENTIAL; "
            "LOCAL_TANGENT_DIAGNOSTIC_ONLY; GLOBAL_VARIETY_QUESTION_OPEN"
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T337 tangent witness audit failed")
