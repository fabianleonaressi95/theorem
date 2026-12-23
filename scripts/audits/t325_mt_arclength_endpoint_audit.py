#!/usr/bin/env python3
"""T325: arc-length trace of the physical M_T branch and exact endpoint obstruction.

This is a continuation audit of the already parameterized M_T branch, not a
claim that a numerical solver has connected M_T to M_O.  It samples the full
physical parameter interval, lifts each pose into the T323 frozen variety,
measures an SE(3) product-metric polygonal arc length, and imports the exact
signed-trace and endpoint-incidence certificates from T312.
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

from scripts.audits.t324_mt_frozen_variety_lift import (
    graph_data, audit_one_r, so3_log,
)
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t312_stachel_mt_finite_pose import (
    signed_trace_audit, octahedral_endpoint_support_audit,
)


def pose_distance(a, b, body_ids, rotation_length=1.0):
    """Product metric on SE(3)^20: translation and length-scaled SO(3) angle."""
    total = 0.0
    maximum = 0.0
    for body in body_ids:
        pa, Ra = a[body]
        pb, Rb = b[body]
        dt = float(np.linalg.norm(np.asarray(pb)-np.asarray(pa)))
        dr = float(np.linalg.norm(so3_log(np.asarray(Rb) @ np.asarray(Ra).T)))
        d = math.sqrt(dt*dt + (rotation_length*dr)**2)
        total += d*d
        maximum = max(maximum, d)
    return math.sqrt(total), maximum


def audit():
    body_ids, target_records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, _, _, mapping, iso_count = graph_data()
    # Stay strictly inside the open construction domain; the exact endpoint
    # incidence audit below treats r=1/2 separately.
    eps = 1e-4
    samples = np.linspace(eps, 0.5-eps, 13)
    poses = []
    reports = []
    for r in samples:
        report = audit_one_r(float(r), body_ids, target_records, mapping,
                             mt_nodes, mt_edges, include_poses=True)
        poses.append(report.pop("_aligned_poses"))
        reports.append(report)

    segments = []
    for i in range(len(poses)-1):
        length, max_body_step = pose_distance(
            poses[i], poses[i+1], body_ids
        )
        segments.append({
            "r0": float(samples[i]), "r1": float(samples[i+1]),
            "product_metric_step": length,
            "max_single_body_step": max_body_step,
        })
    polygonal_length = sum(x["product_metric_step"] for x in segments)
    max_step = max(x["product_metric_step"] for x in segments)
    max_constraint = max(x["constraint_inf_norm"] for x in reports)
    max_alignment = max(x["max_body_local_alignment_error"] for x in reports)
    ranks = [x["finite_difference_jacobian_rank"] for x in reports]

    trace = signed_trace_audit()
    endpoint = octahedral_endpoint_support_audit()
    # These are exact symbolic/discrete obstructions, not numerical failures.
    endpoint_obstruction = (
        trace["M_O_intersection_on_physical_M_T_interval"] == "EMPTY"
        and endpoint["exact_conclusion"] ==
            "NO_20_PANEL_POSE_MATCH_AT_OCTAHEDRAL_ENDPOINT: M_T doubles four of the eight M_O face planes, omits the other four, and has a different local DAP axis-pair multiplicity."
    )
    passed = (
        iso_count == 48
        and len(reports) == 13
        and max_constraint < 2e-8
        and max_alignment < 2e-8
        and all(rank == 113 for rank in ranks)
        and polygonal_length > 0.0
        and max_step < 2.0
        and endpoint_obstruction
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "continuation_type": "sampled arc-length trace of the analytic physical M_T parameter branch",
        "physical_parameter_interval": "[0, 1/2]",
        "interior_samples": [float(x) for x in samples],
        "sample_count": len(samples),
        "incidence_graph_isomorphisms": iso_count,
        "max_frozen_constraint_inf_norm": max_constraint,
        "max_body_local_alignment_error": max_alignment,
        "jacobian_ranks": ranks,
        "jacobian_nullities": [120-r for r in ranks],
        "product_metric": "sqrt(sum_b(||delta p_b||^2 + ||Log(R_b^+ R_b^-T)||^2)); panel side length is the unit scale",
        "polygonal_product_metric_arc_length": polygonal_length,
        "maximum_adjacent_sample_step": max_step,
        "segments": segments,
        "endpoint_obstruction": {
            "exact_signed_trace_domain": trace,
            "exact_octahedral_incidence": endpoint,
            "confirmed": endpoint_obstruction,
        },
        "interpretation": (
            "The physical M_T branch is continuously traceable inside its own "
            "parameter domain and its sampled lifted poses remain on the frozen "
            "T323 variety. The exact T312 certificates show that this physical "
            "branch has no M_O signed-trace intersection and its octahedral "
            "endpoint has a different panel-plane/DAP multiplicity. Therefore "
            "this audit does not produce an M_O-to-M_T path; a connection, if "
            "one exists in the frozen variety, must leave the physical M_T "
            "parameterized subfamily and pass through another stratum."
        ),
        "epistemic_status": (
            "NUMERIC_SAMPLED_ARCLENGTH_TRACE_AND_FROZEN_RESIDUALS; "
            "EXACT_SIGNED_TRACE_DOMAIN_OBSTRUCTION; "
            "EXACT_ENDPOINT_INCIDENCE_OBSTRUCTION; "
            "GLOBAL_COMPONENT_CONNECTIVITY_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T325 M_T arc-length/endpoint audit failed")
