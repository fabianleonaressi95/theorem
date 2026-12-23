#!/usr/bin/env python3
"""T330: independently continue the frozen variety from interior M_T seeds.

This is a numerical local test at five M_T configurations. It does not certify
that any resulting local arc connects to the M_O component or to another seed.
"""
from __future__ import annotations
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import audit_one_r, graph_data
from scripts.audits.t327_pseudo_arclength_frozen_variety import (
    make_chart, pack, residual_y, central_jacobian, null_tangent, corrector,
)
from scripts.audits.t329_mt_distance_singular_monitor import align_global_gauge

SAMPLES = (0.05, 0.125, 1.0/3.0, 0.375, 0.49)
STEPS = 4
TOL = 2e-8
RANK = 113

def continue_seed(y0, expand, body_ids, records, tangent0, sign):
    y = y0.copy()
    tangent = sign * tangent0.copy()
    rows = []
    for k in range(STEPS):
        pred = y + 0.005 * tangent
        result, residual = corrector(pred, tangent, expand, body_ids, records)
        if not result.success or residual > TOL:
            raise RuntimeError(f"r-seed continuation failed sign={sign} step={k}: {residual:.3e}")
        y = result.x
        J = central_jacobian(lambda z: residual_y(z, expand, body_ids, records), y)
        next_tangent, rank, singular = null_tangent(J, tangent)
        if rank != RANK:
            raise RuntimeError(f"rank changed to {rank} at sign={sign} step={k}")
        alignment = float(abs(next_tangent @ tangent))
        rows.append({
            "step": k+1, "direction": sign, "constraint_inf_norm": float(residual),
            "rank": int(rank), "nullity": int(J.shape[1]-rank),
            "smallest_retained_singular_value": float(singular[-2]),
            "tangent_alignment": alignment,
        })
        tangent = next_tangent
    return rows

def audit():
    body_ids, records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    if len(body_ids) != 20 or len(records) != 24 or iso_count != 48:
        raise AssertionError("unexpected T323/T324 frozen mechanism data")
    # Use the first M_T seed only as the gauge anchor; all seeds are aligned to it.
    first = audit_one_r(SAMPLES[0], body_ids, records, mapping, mt_nodes, mt_edges, True)
    anchor = first["_aligned_poses"][body_ids[0]]
    reports = []
    for r in SAMPLES:
        lifted = audit_one_r(r, body_ids, records, mapping, mt_nodes, mt_edges, True)
        poses = align_global_gauge(lifted["_aligned_poses"], body_ids, anchor)
        x = pack(poses, body_ids)
        _, _, free, expand, y0 = make_chart(poses, body_ids)
        F = residual_y(y0, expand, body_ids, records)
        J = central_jacobian(lambda z: residual_y(z, expand, body_ids, records), y0)
        tangent, rank, singular = null_tangent(J)
        if J.shape != (120, 114) or rank != RANK or np.linalg.norm(F, np.inf) > TOL:
            raise RuntimeError(f"invalid M_T seed r={r}: rank={rank}, residual={np.linalg.norm(F,np.inf):.3e}")
        plus = continue_seed(y0, expand, body_ids, records, tangent, +1)
        minus = continue_seed(y0, expand, body_ids, records, tangent, -1)
        reports.append({
            "r": float(r), "seed_constraint_inf_norm": float(np.linalg.norm(F, np.inf)),
            "jacobian_shape": list(J.shape), "rank": int(rank),
            "nullity": int(J.shape[1]-rank),
            "smallest_retained_singular_value": float(singular[-2]),
            "positive_direction": plus, "negative_direction": minus,
        })
    passed = len(reports) == len(SAMPLES) and all(
        len(q["positive_direction"]) == STEPS and len(q["negative_direction"]) == STEPS
        and q["rank"] == RANK
        and max([q["seed_constraint_inf_norm"]] +
                [p["constraint_inf_norm"] for p in q["positive_direction"]+q["negative_direction"]]) < TOL
        for q in reports
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "task": "T330 independent M_T-seeded local continuation",
        "model": "T323 frozen 120 scalar revolute constraints on SE(3)^20",
        "M_T_seed_count": len(reports), "accepted_steps_per_direction_per_seed": STEPS,
        "total_corrected_steps": len(reports)*2*STEPS, "seeds": reports,
        "interpretation": (
            "Each sampled interior M_T pose admits a numerically corrected local "
            "pseudo-arclength trace in both tangent directions after fixing the "
            "global SE(3) gauge. This is a local existence/continuation diagnostic "
            "only; it does not connect any M_T trace to M_O or prove global component "
            "connectivity, uniqueness, or completeness of the singular set."
        ),
        "epistemic_status": (
            "NUMERIC_M_T_SEEDED_LOCAL_BIDIRECTIONAL_CONTINUATION; "
            "GLOBAL_M_O_TO_M_T_CONNECTIVITY_AND_SINGULAR_STRATA_OPEN"
        ),
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T330 M_T-seeded continuation audit failed")
