#!/usr/bin/env python3
"""T326: gauge-reduced singular-stratum reconnaissance on known M_O/M_T branches.

This audit removes the six global SE(3) infinitesimal motions before measuring
the constraint Jacobian. It scans the already exhibited M_O and M_T families,
including one-sided samples near the physical M_T endpoints. It is a diagnostic
on these branches, not a global search of the full nonlinear variety.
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
    body_local_joint_data, nonlinear_constraints, finite_difference_jacobian,
)
from scripts.audits.t324_mt_frozen_variety_lift import graph_data, audit_one_r


def gauge_matrix(poses, body_ids):
    """Six infinitesimal global rigid motions in body-wise (v, omega) coordinates."""
    G = np.zeros((120, 6), dtype=float)
    for i, body in enumerate(body_ids):
        origin, _ = poses[body]
        x, y, z = np.asarray(origin, dtype=float)
        G[6*i:6*i+3, :3] = np.eye(3)
        G[6*i:6*i+3, 3:] = np.array([
            [0.0, z, -y], [-z, 0.0, x], [y, -x, 0.0]
        ])
        G[6*i+3:6*i+6, 3:] = np.eye(3)
    return G


def reduced_diagnostic(poses, body_ids, records):
    J = finite_difference_jacobian(poses, body_ids, records)
    G = gauge_matrix(poses, body_ids)
    gauge_residual = float(np.linalg.norm(J @ G, ord=2) /
                           max(np.linalg.norm(J, ord=2) * np.linalg.norm(G, ord=2), 1e-30))
    U, sG, Vt = np.linalg.svd(G, full_matrices=True)
    gauge_rank = int(np.sum(sG > 1e-10 * sG[0]))
    if gauge_rank != 6:
        raise AssertionError(f"global SE(3) gauge rank {gauge_rank}, expected 6")
    Q = U[:, 6:]  # orthonormal complement of the six-dimensional gauge orbit
    Jred = J @ Q
    singular = np.linalg.svd(Jred, compute_uv=False)
    threshold = 1e-8 * float(singular[0])
    rank = int(np.sum(singular > threshold))
    positive = singular[singular > threshold]
    return {
        "full_jacobian_shape": list(J.shape),
        "gauge_rank": gauge_rank,
        "gauge_annihilation_relative_residual": gauge_residual,
        "reduced_jacobian_shape": list(Jred.shape),
        "reduced_rank": rank,
        "reduced_nullity": int(Jred.shape[1] - rank),
        "relative_rank_threshold": 1e-8,
        "smallest_retained_singular_value": float(positive[-1]) if len(positive) else None,
        "largest_singular_value": float(singular[0]),
        "smallest_singular_values": singular[-8:].tolist(),
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    mt_parameters = [1e-4, 1e-3, 1e-2, 0.05, 0.125, 0.25, 1/3, 0.375, 0.49, 0.499, 0.4999]
    mt_reports = []
    for r in mt_parameters:
        report = audit_one_r(r, body_ids, records, mapping, mt_nodes, mt_edges,
                             include_poses=True)
        poses = report.pop("_aligned_poses")
        report.update(reduced_diagnostic(poses, body_ids, records))
        report["r"] = float(r)
        mt_reports.append(report)

    mo_parameters = [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
    mo_reports = []
    for t in mo_parameters:
        poses, _ = configuration(float(t))
        diag = reduced_diagnostic(poses, body_ids, records)
        residual = float(np.linalg.norm(
            nonlinear_constraints(poses, body_ids, records), ord=np.inf))
        mo_reports.append({"t": float(t), "constraint_inf_norm": residual, **diag})

    all_ranks = [x["reduced_rank"] for x in mt_reports + mo_reports]
    max_residual = max(
        [x["constraint_inf_norm"] for x in mo_reports] +
        [x["constraint_inf_norm"] for x in mt_reports]
    )
    max_gauge_residual = max(
        x["gauge_annihilation_relative_residual"] for x in mt_reports + mo_reports
    )
    rank_drop_candidates = [
        {"family": "M_T", "parameter": x["r"], "rank": x["reduced_rank"]}
        for x in mt_reports if x["reduced_rank"] < 113
    ] + [
        {"family": "M_O", "parameter": x["t"], "rank": x["reduced_rank"]}
        for x in mo_reports if x["reduced_rank"] < 113
    ]
    passed = (
        len(mt_nodes) == 8 and len(mt_edges) == 12 and iso_count == 48
        and len(mt_reports) == 11 and len(mo_reports) == 7
        and max_residual < 2e-8
        and max_gauge_residual < 2e-7
        and all(rank == 113 for rank in all_ranks)
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "method": "finite-difference Jacobian followed by orthogonal quotient of the six global SE(3) gauge directions",
        "constraint_model": "T323 fixed 120 scalar revolute constraints on SE(3)^20",
        "gauge_dimension": 6,
        "expected_smooth_mechanism_rank_after_gauge_removal": 113,
        "expected_remaining_local_mechanism_nullity": 1,
        "M_T_parameter_samples": mt_parameters,
        "M_T_reports": mt_reports,
        "M_O_parameter_samples": mo_parameters,
        "M_O_reports": mo_reports,
        "max_constraint_inf_norm": max_residual,
        "max_gauge_annihilation_relative_residual": max_gauge_residual,
        "rank_drop_candidates_on_scanned_families": rank_drop_candidates,
        "interpretation": (
            "The six global rigid motions are explicitly quotiented out before "
            "testing the local mechanism rank. The sampled M_O and M_T points "
            "retain reduced rank 113 and one non-rigid infinitesimal mechanism "
            "direction; this scan finds no rank-drop candidate on those sampled "
            "families. It does not exclude singular points away from the known "
            "families, prove constant rank on either entire family, or decide "
            "whether M_O and M_T lie in the same connected component."
        ),
        "epistemic_status": (
            "NUMERIC_GAUGE_REDUCED_JACOBIAN_SCAN_ON_KNOWN_FAMILIES; "
            "NO_RANK_DROP_DETECTED_ON_SAMPLED_POINTS; "
            "GLOBAL_SINGULAR_STRATA_AND_COMPONENT_CONNECTIVITY_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T326 gauge-reduced singular-stratum reconnaissance failed")
