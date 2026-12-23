#!/usr/bin/env python3
"""T327: gauge-fixed pseudo-arclength continuation in the frozen T323 variety.

This is a numerical local continuation engine, not a global component search.
It fixes one body's pose to remove the global SE(3) gauge, computes the
one-dimensional null tangent of the remaining 120x114 constraint Jacobian,
and applies a pseudo-arclength corrector.
"""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration
from scripts.audits.t323_nonlinear_se20_constraint_map import (
    body_local_joint_data, nonlinear_constraints,
)

STEP = 0.005
STEPS_PER_DIRECTION = 4
RANK_REL_TOL = 1e-8
CORRECTOR_TOL = 2e-8


def pack(poses, body_ids):
    values = []
    for body in body_ids:
        p, R = poses[body]
        values.extend(np.asarray(p, dtype=float).tolist())
        values.extend(Rotation.from_matrix(np.asarray(R, dtype=float)).as_rotvec().tolist())
    return np.asarray(values, dtype=float)


def unpack(x, body_ids):
    poses = {}
    for i, body in enumerate(body_ids):
        block = x[6*i:6*i+6]
        poses[body] = (block[:3].copy(), Rotation.from_rotvec(block[3:]).as_matrix())
    return poses


def make_chart(seed, body_ids):
    x0 = pack(seed, body_ids)
    # Pin the first body's world pose; this removes exactly the six global
    # rigid-motion gauge coordinates without imposing an internal mechanism pin.
    anchor = x0[:6].copy()
    free = np.arange(6, len(x0), dtype=int)

    def expand(y):
        x = x0.copy()
        x[:6] = anchor
        x[free] = y
        return x

    return x0, anchor, free, expand, x0[free].copy()


def residual_y(y, expand, body_ids, records):
    return nonlinear_constraints(unpack(expand(y), body_ids), body_ids, records)


def central_jacobian(fun, x, h=1e-6):
    f0 = np.asarray(fun(x), dtype=float)
    J = np.empty((len(f0), len(x)), dtype=float)
    for k in range(len(x)):
        d = np.zeros_like(x)
        d[k] = h
        J[:, k] = (fun(x+d)-fun(x-d))/(2*h)
    return J


def null_tangent(J, previous=None):
    _, singular, Vt = np.linalg.svd(J, full_matrices=True)
    threshold = RANK_REL_TOL * float(singular[0])
    rank = int(np.sum(singular > threshold))
    tangent = Vt[-1].copy()
    norm = float(np.linalg.norm(tangent))
    if norm == 0:
        raise RuntimeError("zero pseudo-arclength tangent")
    tangent /= norm
    if previous is not None and float(tangent @ previous) < 0:
        tangent = -tangent
    return tangent, rank, singular


def corrector(y_pred, tangent, expand, body_ids, records):
    def augmented(y):
        F = residual_y(y, expand, body_ids, records)
        phase = float((y-y_pred) @ tangent)
        return np.concatenate((F, [phase]))

    result = least_squares(
        augmented, y_pred, method="trf", jac="3-point",
        xtol=2e-12, ftol=2e-12, gtol=2e-12,
        max_nfev=160, x_scale="jac",
    )
    F = residual_y(result.x, expand, body_ids, records)
    return result, float(np.linalg.norm(F, ord=np.inf))


def trace_direction(y0, tangent0, sign, expand, body_ids, records):
    y = y0.copy()
    tangent = sign*tangent0.copy()
    reports = []
    for index in range(STEPS_PER_DIRECTION):
        predictor = y + STEP*tangent
        result, residual = corrector(predictor, tangent, expand, body_ids, records)
        if not result.success or residual > CORRECTOR_TOL:
            raise RuntimeError(
                f"corrector failed at direction={sign}, step={index}: "
                f"success={result.success}, residual={residual:.3e}, "
                f"message={result.message}"
            )
        y = result.x
        J = central_jacobian(
            lambda z: residual_y(z, expand, body_ids, records), y
        )
        next_tangent, rank, singular = null_tangent(J, tangent)
        if rank != 113:
            raise RuntimeError(
                f"gauge-fixed Jacobian rank changed to {rank} at step {index}"
            )
        reports.append({
            "step": index+1,
            "direction": sign,
            "arclength_step": STEP,
            "constraint_inf_norm": residual,
            "corrector_nfev": int(result.nfev),
            "corrector_optimality": float(result.optimality),
            "gauge_fixed_jacobian_shape": list(J.shape),
            "gauge_fixed_rank": rank,
            "remaining_nullity": int(J.shape[1]-rank),
            "smallest_retained_singular_value": float(singular[-2]),
            "tangent_alignment": float(abs(next_tangent @ tangent)),
        })
        tangent = next_tangent
    return reports


def audit():
    body_ids, records = body_local_joint_data(0.5)
    seed, _ = configuration(0.5)
    x0, anchor, free, expand, y0 = make_chart(seed, body_ids)
    initial = residual_y(y0, expand, body_ids, records)
    J0 = central_jacobian(
        lambda y: residual_y(y, expand, body_ids, records), y0
    )
    tangent, rank, singular = null_tangent(J0)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("unexpected T323 mechanism dimensions")
    if J0.shape != (120, 114) or rank != 113:
        raise AssertionError(
            f"expected gauge-fixed Jacobian 120x114 rank 113, got {J0.shape} rank {rank}"
        )
    if np.linalg.norm(initial, ord=np.inf) > 2e-9:
        raise AssertionError("initial M_O seed does not satisfy frozen constraints")

    plus = trace_direction(y0, tangent, +1, expand, body_ids, records)
    minus = trace_direction(y0, tangent, -1, expand, body_ids, records)
    all_reports = minus[::-1] + plus
    max_residual = max([float(np.linalg.norm(initial, ord=np.inf))] +
                       [x["constraint_inf_norm"] for x in all_reports])
    passed = (
        len(plus) == STEPS_PER_DIRECTION
        and len(minus) == STEPS_PER_DIRECTION
        and max_residual < CORRECTOR_TOL
        and all(x["gauge_fixed_rank"] == 113 for x in all_reports)
        and all(x["remaining_nullity"] == 1 for x in all_reports)
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "method": "gauge-fixed pseudo-arclength predictor/corrector with central-difference tangent and scipy least_squares",
        "model": "T323 fixed 120 scalar revolute constraints on SE(3)^20",
        "body_count": len(body_ids),
        "joint_count": len(records),
        "constraint_count": 120,
        "gauge_fix": "first body's six world-pose coordinates pinned to the M_O seed",
        "free_coordinate_count": len(free),
        "initial_gauge_fixed_jacobian_shape": list(J0.shape),
        "initial_gauge_fixed_rank": rank,
        "initial_nullity": int(J0.shape[1]-rank),
        "initial_constraint_inf_norm": float(np.linalg.norm(initial, ord=np.inf)),
        "step_size": STEP,
        "steps_per_direction": STEPS_PER_DIRECTION,
        "positive_direction": plus,
        "negative_direction": minus,
        "max_constraint_inf_norm": max_residual,
        "interpretation": (
            "The corrector locally continues the one-dimensional mechanism "
            "curve after fixing global SE(3). It validates a reusable numerical "
            "continuation primitive near the M_O seed only. It does not show "
            "that the continued curve reaches M_T, locate a singular stratum, "
            "or establish global component connectivity."
        ),
        "epistemic_status": (
            "NUMERIC_LOCAL_PSEUDO_ARCLENGTH_CORRECTOR; "
            "GAUGE_FIXED_LOCAL_CURVE_CONTINUATION_ONLY; "
            "GLOBAL_SINGULAR_STRATA_AND_M_O_TO_M_T_CONNECTIVITY_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T327 pseudo-arclength continuation audit failed")
