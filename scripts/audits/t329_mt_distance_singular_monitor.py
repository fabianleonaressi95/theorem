#!/usr/bin/env python3
"""T329: singular-value monitoring and gauge-quotient comparison with M_T.

T329 extends the T328 finite adaptive trace with diagnostics for the retained
Jacobian spectrum and tangent curvature. It independently lifts several
interior M_T poses into the same frozen T323 constraint variety, aligns their
global SE(3) gauge to the M_O chart, and measures distance to the finite trace.

All continuation and distance outputs are numerical. A small distance to a
finite trace is not a path certificate and does not establish component
connectivity.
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
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import audit_one_r, graph_data, pack, unpack, so3_log
from scripts.audits.t327_pseudo_arclength_frozen_variety import (
    make_chart, residual_y, central_jacobian, null_tangent, corrector,
)

INITIAL_STEP = 0.01
MIN_STEP = 0.0025
MAX_STEP = 0.02
STEPS_PER_DIRECTION = 20
MAX_RETRIES = 5
RESIDUAL_TOL = 2e-8
RANK_EXPECTED = 113
MT_SAMPLES = (0.05, 0.125, 1.0 / 3.0, 0.375, 0.49)


def pose_product_distance(a, b, body_ids):
    total_sq = 0.0
    max_body = 0.0
    for body in body_ids:
        pa, Ra = a[body]
        pb, Rb = b[body]
        dt = float(np.linalg.norm(np.asarray(pa) - np.asarray(pb)))
        angle = float(np.linalg.norm(so3_log(np.asarray(Rb) @ np.asarray(Ra).T)))
        d = math.hypot(dt, angle)
        total_sq += d * d
        max_body = max(max_body, d)
    return math.sqrt(total_sq), max_body


def align_global_gauge(poses, body_ids, anchor_pose):
    first = body_ids[0]
    p, R = poses[first]
    p0, R0 = anchor_pose
    Q = np.asarray(R0) @ np.asarray(R).T
    t = np.asarray(p0) - Q @ np.asarray(p)
    return {
        body: (Q @ np.asarray(poses[body][0]) + t,
               Q @ np.asarray(poses[body][1]))
        for body in body_ids
    }


def trace_with_diagnostics(y0, tangent0, direction, expand, body_ids, records):
    y = y0.copy()
    tangent = direction * tangent0.copy()
    step_size = INITIAL_STEP
    points = [{
        "direction": 0, "step": 0, "y": y.copy(),
        "constraint_inf_norm": float(np.linalg.norm(residual_y(y, expand, body_ids, records), ord=np.inf)),
        "rank": RANK_EXPECTED, "nullity": 1,
        "smallest_retained_singular_value": None, "condition_proxy": None,
        "tangent_alignment": None, "curvature_proxy": None,
    }]
    rejected = 0
    travelled = 0.0
    for index in range(STEPS_PER_DIRECTION):
        success = False
        for retry in range(MAX_RETRIES + 1):
            predictor = y + step_size * tangent
            result, residual = corrector(predictor, tangent, expand, body_ids, records)
            if result.success and residual <= RESIDUAL_TOL:
                J = central_jacobian(
                    lambda z: residual_y(z, expand, body_ids, records), result.x
                )
                next_tangent, rank, singular = null_tangent(J, tangent)
                alignment = float(abs(next_tangent @ tangent))
                if rank == RANK_EXPECTED and alignment >= 0.90:
                    success = True
                    break
            rejected += 1
            step_size *= 0.5
            if step_size < MIN_STEP:
                raise RuntimeError(
                    f"continuation stalled direction={direction}, step={index}, "
                    f"residual={residual:.3e}, step_size={step_size:.3e}"
                )
        if not success:
            raise RuntimeError(f"corrector failed direction={direction}, step={index}")
        y = result.x
        travelled += step_size
        retained = float(singular[-2])
        condition_proxy = float(singular[0] / retained)
        curvature = float(np.linalg.norm(next_tangent - tangent) / step_size)
        points.append({
            "direction": direction, "step": index + 1, "y": y.copy(),
            "constraint_inf_norm": float(residual), "rank": int(rank),
            "nullity": int(J.shape[1] - rank),
            "smallest_retained_singular_value": retained,
            "smallest_singular_value": float(singular[-1]),
            "condition_proxy": condition_proxy, "tangent_alignment": alignment,
            "curvature_proxy": curvature, "accepted_step": float(step_size),
            "cumulative_arclength": float(travelled), "retries": int(retry),
            "corrector_nfev": int(result.nfev),
        })
        tangent = direction * next_tangent
        if retry == 0 and result.nfev <= 3 and alignment > 0.995:
            step_size = min(MAX_STEP, 1.25 * step_size)
        elif retry > 0 or alignment < 0.97:
            step_size = max(MIN_STEP, 0.75 * step_size)
    return points, rejected, travelled


def lift_mt_samples(body_ids, records, seed, trace_points):
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    anchor = seed[body_ids[0]]
    path_poses = [(point, unpack(point["x"], body_ids)) for point in []]
    reports = []
    for r in MT_SAMPLES:
        report = audit_one_r(
            float(r), body_ids, records, mapping, mt_nodes, mt_edges, include_poses=True
        )
        mt_poses = report.pop("_aligned_poses")
        aligned = align_global_gauge(mt_poses, body_ids, anchor)
        mt_y = pack(aligned, body_ids)[6:]
        distances = []
        for point in trace_points:
            path_pose = unpack(point["y_full"], body_ids)
            metric, max_body = pose_product_distance(path_pose, aligned, body_ids)
            distances.append({
                "product_metric_distance": metric,
                "max_single_body_distance": max_body,
                "chart_coordinate_distance": float(np.linalg.norm(point["y"] - mt_y)),
                "trace_direction": point["direction"],
                "trace_step": point["step"],
            })
        nearest = min(distances, key=lambda x: x["product_metric_distance"])
        reports.append({
            "r": float(r),
            "frozen_constraint_inf_norm": report["constraint_inf_norm"],
            "local_frame_alignment_error": report["max_body_local_alignment_error"],
            "finite_difference_jacobian_rank": report["finite_difference_jacobian_rank"],
            "nearest_finite_trace_point": nearest,
            "interpretation": "Gauge-quotient distance to a sampled finite trace; not a path certificate.",
        })
    return {
        "incidence_graph_isomorphisms": iso_count,
        "cube_graph_vertex_count": len(cube_nodes),
        "cube_graph_edge_count": len(cube_edges),
        "M_T_interior_samples": reports,
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    seed, _ = configuration(0.5)
    _, _, free, expand, y0 = make_chart(seed, body_ids)
    F0 = residual_y(y0, expand, body_ids, records)
    J0 = central_jacobian(lambda z: residual_y(z, expand, body_ids, records), y0)
    tangent0, rank0, singular0 = null_tangent(J0)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("unexpected frozen T323 mechanism dimensions")
    if J0.shape != (120, 114) or rank0 != RANK_EXPECTED:
        raise AssertionError(f"unexpected initial Jacobian {J0.shape}, rank={rank0}")
    if np.linalg.norm(F0, ord=np.inf) > 2e-9:
        raise AssertionError("M_O seed does not satisfy the frozen constraints")

    plus, rejected_plus, length_plus = trace_with_diagnostics(
        y0, tangent0, +1, expand, body_ids, records
    )
    minus, rejected_minus, length_minus = trace_with_diagnostics(
        y0, tangent0, -1, expand, body_ids, records
    )
    trace_points = minus + plus[1:]
    accepted = [p for p in trace_points if p["step"] > 0]
    max_residual = max([float(np.linalg.norm(F0, ord=np.inf))] +
                       [p["constraint_inf_norm"] for p in accepted])
    min_retained = min(p["smallest_retained_singular_value"] for p in accepted)
    max_condition = max(p["condition_proxy"] for p in accepted)
    max_curvature = max(p["curvature_proxy"] for p in accepted)

    # Store both chart coordinates and full poses for the quotient-metric comparison.
    trace_for_compare = []
    for point in trace_points:
        y_full = expand(point["y"])
        trace_for_compare.append({
            **point,
            "y_full": y_full,
            "x": point["y"],
        })
    mt_comparison = lift_mt_samples(body_ids, records, seed, trace_for_compare)
    mt_reports = mt_comparison["M_T_interior_samples"]
    mt_ok = all(
        x["frozen_constraint_inf_norm"] < RESIDUAL_TOL
        and x["local_frame_alignment_error"] < RESIDUAL_TOL
        and x["finite_difference_jacobian_rank"] == RANK_EXPECTED
        for x in mt_reports
    )
    trace_ok = (
        len(plus) == STEPS_PER_DIRECTION + 1
        and len(minus) == STEPS_PER_DIRECTION + 1
        and all(p["rank"] == RANK_EXPECTED and p["nullity"] == 1 for p in accepted)
        and max_residual < RESIDUAL_TOL
        and min_retained > 0.0
    )
    passed = trace_ok and mt_ok and len(mt_reports) == len(MT_SAMPLES)

    trace_summary = []
    for p in trace_points:
        q = {k: v for k, v in p.items() if k not in ("y", "y_full", "x")}
        trace_summary.append(q)
    return {
        "status": "PASS" if passed else "FAIL",
        "task": "T329 singular-spectrum monitoring and gauge-quotient M_T proximity audit",
        "model": "T323 frozen 120 scalar revolute constraints on SE(3)^20",
        "gauge_fixed_chart": {
            "jacobian_shape": list(J0.shape), "free_coordinate_count": len(free),
            "initial_rank": int(rank0), "initial_nullity": int(J0.shape[1] - rank0),
            "initial_constraint_inf_norm": float(np.linalg.norm(F0, ord=np.inf)),
            "initial_smallest_retained_singular_value": float(singular0[-2]),
        },
        "continuation": {
            "accepted_points_each_direction": STEPS_PER_DIRECTION,
            "total_trace_points_including_seed": len(trace_points),
            "rejected_attempts": rejected_plus + rejected_minus,
            "forward_arclength": length_plus, "backward_arclength": length_minus,
            "max_constraint_inf_norm": max_residual,
            "minimum_smallest_retained_singular_value": min_retained,
            "maximum_condition_proxy": max_condition,
            "maximum_tangent_curvature_proxy": max_curvature,
            "points": trace_summary,
        },
        "M_T_comparison": mt_comparison,
        "interpretation": (
            "The audit numerically monitors the retained Jacobian spectrum and "
            "tangent variation along a finite bidirectional trace from M_O. It "
            "also measures gauge-quotient product-metric distances from several "
            "interior M_T lifts to that finite trace. These distances quantify "
            "proximity only: they do not prove that the trace reaches M_T, that "
            "the two families share a connected component, or that no singular "
            "stratum occurs between sampled points."
        ),
        "epistemic_status": (
            "NUMERIC_FINITE_BIDIRECTIONAL_CONTINUATION_AND_SPECTRAL_MONITORING; "
            "NUMERIC_GAUGE_QUOTIENT_M_T_PROXIMITY; "
            "GLOBAL_M_O_TO_M_T_CONNECTIVITY_AND_SINGULAR_STRATA_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T329 singular-spectrum/M_T proximity audit failed")
