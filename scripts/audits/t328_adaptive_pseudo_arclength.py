#!/usr/bin/env python3
"""T328: adaptive, bidirectional pseudo-arclength continuation from M_O.

T328 extends the local T327 corrector with step-size control, retry/halving,
curvature diagnostics, and explicit rank/residual monitoring. The finite
continuation length remains local; it is not a global M_O-to-M_T connection
claim.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t327_pseudo_arclength_frozen_variety import (
    make_chart, residual_y, central_jacobian, null_tangent, corrector,
)

INITIAL_STEP = 0.01
MIN_STEP = 0.0025
MAX_STEP = 0.02
MAX_ACCEPTED_STEPS = 20
MAX_RETRIES = 5
RESIDUAL_TOL = 2e-8
RANK_EXPECTED = 113


def trace_adaptive(y0, tangent0, direction, expand, body_ids, records):
    y = y0.copy()
    tangent = direction * tangent0.copy()
    step_size = INITIAL_STEP
    accepted = []
    rejected = 0
    travelled = 0.0
    for index in range(MAX_ACCEPTED_STEPS):
        success = False
        for retry in range(MAX_RETRIES + 1):
            predictor = y + step_size * tangent
            result, residual = corrector(
                predictor, tangent, expand, body_ids, records
            )
            if result.success and residual <= RESIDUAL_TOL:
                J = central_jacobian(
                    lambda z: residual_y(z, expand, body_ids, records),
                    result.x,
                )
                next_tangent, rank, singular = null_tangent(J, tangent)
                if rank == RANK_EXPECTED:
                    alignment = float(abs(next_tangent @ tangent))
                    if alignment >= 0.90:
                        success = True
                        break
            rejected += 1
            step_size *= 0.5
            if step_size < MIN_STEP:
                raise RuntimeError(
                    f"adaptive continuation stalled: direction={direction}, "
                    f"accepted={index}, retries={retry}, step={step_size:.3e}, "
                    f"residual={residual:.3e}, rank={rank if 'rank' in locals() else 'n/a'}"
                )
        if not success:
            raise RuntimeError(
                f"no convergent corrector step in direction {direction}"
            )

        y = result.x
        travelled += step_size
        accepted.append({
            "step": index + 1,
            "direction": direction,
            "accepted_arclength_step": float(step_size),
            "cumulative_arclength": float(travelled),
            "retries_before_accept": retry,
            "corrector_nfev": int(result.nfev),
            "constraint_inf_norm": float(residual),
            "gauge_fixed_jacobian_shape": list(J.shape),
            "gauge_fixed_rank": int(rank),
            "remaining_nullity": int(J.shape[1] - rank),
            "smallest_retained_singular_value": float(singular[-2]),
            "tangent_alignment": alignment,
        })
        tangent = direction * next_tangent

        # Conservative controller: grow only after an easy, nearly straight
        # correction; otherwise hold the step. Never jump above MAX_STEP.
        if retry == 0 and result.nfev <= 3 and alignment > 0.995:
            step_size = min(MAX_STEP, 1.25 * step_size)
        elif retry > 0 or alignment < 0.97:
            step_size = max(MIN_STEP, 0.75 * step_size)

    return {
        "accepted_steps": accepted,
        "accepted_count": len(accepted),
        "rejected_attempts": rejected,
        "total_arclength": travelled,
        "final_step_size": float(step_size),
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    seed, _ = configuration(0.5)
    _, _, _, expand, y0 = make_chart(seed, body_ids)
    F0 = residual_y(y0, expand, body_ids, records)
    J0 = central_jacobian(
        lambda y: residual_y(y, expand, body_ids, records), y0
    )
    tangent0, rank0, singular0 = null_tangent(J0)
    if J0.shape != (120, 114) or rank0 != RANK_EXPECTED:
        raise AssertionError(
            f"unexpected initial gauge-fixed Jacobian {J0.shape}, rank {rank0}"
        )
    if np.linalg.norm(F0, ord=np.inf) > 2e-9:
        raise AssertionError("M_O seed does not satisfy the frozen constraints")

    forward = trace_adaptive(
        y0, tangent0, +1, expand, body_ids, records
    )
    backward = trace_adaptive(
        y0, tangent0, -1, expand, body_ids, records
    )
    all_steps = forward["accepted_steps"] + backward["accepted_steps"]
    max_residual = max(
        [float(np.linalg.norm(F0, ord=np.inf))]
        + [x["constraint_inf_norm"] for x in all_steps]
    )
    passed = (
        forward["accepted_count"] == MAX_ACCEPTED_STEPS
        and backward["accepted_count"] == MAX_ACCEPTED_STEPS
        and all(x["gauge_fixed_rank"] == RANK_EXPECTED for x in all_steps)
        and all(x["remaining_nullity"] == 1 for x in all_steps)
        and max_residual < RESIDUAL_TOL
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "method": "bidirectional adaptive pseudo-arclength predictor/corrector",
        "model": "T323 fixed 120 scalar revolute constraints on SE(3)^20",
        "gauge_fix": "first body's six world-pose coordinates pinned at M_O seed",
        "initial_jacobian_shape": list(J0.shape),
        "initial_rank": rank0,
        "initial_nullity": int(J0.shape[1] - rank0),
        "initial_constraint_inf_norm": float(np.linalg.norm(F0, ord=np.inf)),
        "initial_smallest_retained_singular_value": float(singular0[-2]),
        "controller": {
            "initial_step": INITIAL_STEP,
            "minimum_step": MIN_STEP,
            "maximum_step": MAX_STEP,
            "maximum_accepted_steps_per_direction": MAX_ACCEPTED_STEPS,
            "maximum_retries_per_step": MAX_RETRIES,
            "growth_rule": "factor 1.25 after retry-free correction with nfev<=3 and tangent alignment>0.995",
            "reduction_rule": "halve after failed correction; factor 0.75 after retry or alignment<0.97",
        },
        "forward": forward,
        "backward": backward,
        "max_constraint_inf_norm": max_residual,
        "total_accepted_points": len(all_steps),
        "interpretation": (
            "Adaptive pseudo-arclength continuation numerically traces the "
            "one-dimensional frozen-constraint mechanism in both directions "
            "for the reported finite arclength. The result remains local and "
            "does not prove that either trace reaches M_T, a singular stratum, "
            "or another connected component."
        ),
        "epistemic_status": (
            "NUMERIC_ADAPTIVE_BIDIRECTIONAL_LOCAL_CONTINUATION; "
            "FINITE_ARCLENGTH_ONLY; "
            "M_O_TO_M_T_CONNECTIVITY_AND_GLOBAL_SINGULAR_STRATA_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T328 adaptive pseudo-arclength audit failed")
