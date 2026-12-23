#!/usr/bin/env python3
"""T338: predictor-corrector continuation along a T337 witness-changing tangent.

This is a numerical local integrability experiment on the frozen T323 map.
At each step it computes the T323 finite-difference Jacobian, projects the
T335 distance gradient onto its numerical kernel, predicts along that
direction, and Newton-corrects back to F=0 with a pseudo-arclength phase
condition. It makes no global component or exact-rank claim.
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
START_T = 0.25
STEPS = 5
STEP_SIZE = 1.0e-4
JAC_EPS = 2.0e-6
GRAD_EPS = 2.0e-6
CONSTRAINT_TOL = 2.0e-9
PHASE_TOL = 2.0e-9
MAX_CORRECTIONS = 10


def skew(x):
    a, b, c = np.asarray(x, dtype=float)
    return np.array([[0.0, -c, b], [c, 0.0, -a], [-b, a, 0.0]])


def exp_so3(w):
    w = np.asarray(w, dtype=float)
    theta = float(np.linalg.norm(w))
    K = skew(w)
    if theta < 1.0e-12:
        return np.eye(3) + K
    K = K / theta
    return np.eye(3) + math.sin(theta) * K + (1.0 - math.cos(theta)) * (K @ K)


def log_so3(R):
    c = float(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))
    theta = float(np.arccos(c))
    vee = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    if theta < 1.0e-8:
        return 0.5 * vee
    return theta * vee / (2.0 * math.sin(theta))


def apply_increment(poses, body_ids, delta):
    changed = dict(poses)
    for i, body in enumerate(body_ids):
        origin, rotation = poses[body]
        d = delta[6*i:6*i+6]
        changed[body] = (
            np.asarray(origin, dtype=float) + d[:3],
            exp_so3(d[3:]) @ np.asarray(rotation, dtype=float),
        )
    return changed


def pose_difference(a, b, body_ids):
    out = np.zeros(6 * len(body_ids), dtype=float)
    for i, body in enumerate(body_ids):
        oa, Ra = a[body]
        ob, Rb = b[body]
        out[6*i:6*i+3] = np.asarray(oa) - np.asarray(ob)
        out[6*i+3:6*i+6] = log_so3(np.asarray(Ra) @ np.asarray(Rb).T)
    return out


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
    return float(np.linalg.norm(marked_point(poses, rec_a) - marked_point(poses, rec_b)))


def scalar_gradient(poses, body_ids, rec_a, rec_b):
    grad = np.zeros(120, dtype=float)
    for k in range(120):
        plus = perturb_pose_vector(poses, body_ids, k, GRAD_EPS)
        minus = perturb_pose_vector(poses, body_ids, k, -GRAD_EPS)
        grad[k] = (witness_distance(plus, rec_a, rec_b)
                   - witness_distance(minus, rec_a, rec_b)) / (2.0 * GRAD_EPS)
    return grad


def tangent_direction(poses, body_ids, records, rec_a, rec_b):
    J = finite_difference_jacobian(poses, body_ids, records, eps=JAC_EPS)
    _, singular, vh = np.linalg.svd(J, full_matrices=True)
    # T337 established a seven-dimensional *numerical* kernel at the
    # sampled on-manifold configurations.  Here the finite-difference
    # Jacobian has roundoff modes near 1e-11, while the first non-kernel
    # singular values are O(1e-1).  Estimate effective rank using the
    # observed spectral gap, not a machine-epsilon cutoff that can count
    # cancellation noise as an extra physical constraint.
    relative_cutoff = 1.0e-8
    tol = float(singular[0]) * relative_cutoff
    rank = int(np.sum(singular > tol))
    if rank != 113:
        spectrum = ", ".join(f"{float(x):.6e}" for x in singular[-12:])
        raise AssertionError(
            f"expected numerical rank 113, got {rank}; "
            f"tol={tol:.6e}; smallest 12 singular values=[{spectrum}]"
        )
    null_basis = vh[rank:, :]
    grad = scalar_gradient(poses, body_ids, rec_a, rec_b)
    projected = null_basis.T @ (null_basis @ grad)
    norm = float(np.linalg.norm(projected))
    if norm < 1.0e-7:
        raise AssertionError(f"witness-changing tangent too small: {norm}")
    return projected / norm, norm, rank


def correct_step(current, predictor, direction, body_ids, records):
    candidate = predictor
    corrections = 0
    for iteration in range(MAX_CORRECTIONS + 1):
        F = nonlinear_constraints(candidate, body_ids, records)
        phase = float(direction @ pose_difference(candidate, predictor, body_ids))
        residual = float(np.linalg.norm(F, ord=np.inf))
        if residual < CONSTRAINT_TOL and abs(phase) < PHASE_TOL:
            return candidate, corrections, residual, abs(phase)
        if iteration == MAX_CORRECTIONS:
            break
        J = finite_difference_jacobian(candidate, body_ids, records, eps=JAC_EPS)
        augmented = np.vstack((J, direction.reshape(1, -1)))
        rhs = -np.concatenate((F, np.array([phase])))
        delta, *_ = np.linalg.lstsq(augmented, rhs, rcond=1.0e-12)
        if not np.all(np.isfinite(delta)):
            raise AssertionError("non-finite Newton correction")
        candidate = apply_increment(candidate, body_ids, delta)
        corrections += 1
    final_F = nonlinear_constraints(candidate, body_ids, records)
    final_phase = float(direction @ pose_difference(candidate, predictor, body_ids))
    raise AssertionError(
        f"corrector failed: F_inf={np.linalg.norm(final_F, ord=np.inf):.3e}, "
        f"phase={abs(final_phase):.3e}"
    )


def audit():
    body_ids, records = body_local_joint_data(0.5)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("T323 model cardinalities changed")
    ia, ib = resolve(records, LABEL_A), resolve(records, LABEL_B)
    rec_a, rec_b = records[ia], records[ib]
    current, _ = configuration(START_T)
    initial_residual = float(np.linalg.norm(
        nonlinear_constraints(current, body_ids, records), ord=np.inf
    ))
    initial_distance = witness_distance(current, rec_a, rec_b)
    reports = []

    for step in range(1, STEPS + 1):
        direction, projected_gradient_norm, rank = tangent_direction(
            current, body_ids, records, rec_a, rec_b
        )
        predictor = apply_increment(current, body_ids, STEP_SIZE * direction)
        corrected, iterations, residual, phase_error = correct_step(
            current, predictor, direction, body_ids, records
        )
        distance = witness_distance(corrected, rec_a, rec_b)
        increment = distance - initial_distance if step == 1 else distance - reports[-1]["witness_distance"]
        reports.append({
            "step": step,
            "jacobian_rank_at_predictor": rank,
            "projected_gradient_norm": projected_gradient_norm,
            "newton_correction_iterations": iterations,
            "constraint_inf_norm": residual,
            "phase_error": phase_error,
            "witness_distance": distance,
            "witness_distance_increment": increment,
        })
        if not math.isfinite(distance) or increment <= 1.0e-9:
            raise AssertionError(f"witness did not increase at step {step}: {increment}")
        current = corrected

    final_residual = float(np.linalg.norm(
        nonlinear_constraints(current, body_ids, records), ord=np.inf
    ))
    final_distance = witness_distance(current, rec_a, rec_b)
    total_change = final_distance - initial_distance
    return {
        "status": "PASS" if (
            initial_residual < CONSTRAINT_TOL
            and final_residual < CONSTRAINT_TOL
            and total_change > 1.0e-7
            and len(reports) == STEPS
        ) else "FAIL",
        "model": "fixed-local T323 nonlinear revolute constraints on SE(3)^20",
        "method": "finite-difference tangent predictor + Newton pseudo-arclength corrector",
        "start_parameter_on_MO": START_T,
        "body_count": len(body_ids),
        "revolute_incidence_count": len(records),
        "scalar_constraint_count": 120,
        "initial_constraint_inf_norm": initial_residual,
        "final_constraint_inf_norm": final_residual,
        "step_size": STEP_SIZE,
        "step_count": STEPS,
        "initial_T335_witness_distance": initial_distance,
        "final_T335_witness_distance": final_distance,
        "total_T335_witness_change": total_change,
        "steps": reports,
        "epistemic_status": (
            "NUMERIC_LOCAL_PREDICTOR_CORRECTOR_CONTINUATION; "
            "FINITE_DIFFERENCE_JACOBIAN; NOT AN EXACT INTEGRABILITY PROOF; "
            "NO GLOBAL COMPONENT OR M_O_TO_M_T CLAIM"
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T338 integrated tangent continuation failed")
