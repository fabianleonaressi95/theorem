#!/usr/bin/env python3
"""T332: parameter sweep and explicit scalar witnesses for T331 separation."""
from __future__ import annotations
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration as mo_configuration
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import graph_data, audit_one_r
from scripts.audits.t329_labelled_incidence_gram import mt_records_in_aligned_frames
from scripts.audits.t331_global_hinge_line_invariants import hinge_lines, global_invariants

TOL = 2e-8
SAMPLES = [0.05, 0.125, 0.25, 0.375, 0.49]
KEYS = (
    "point_distance_matrix",
    "axis_projective_gram",
    "point_to_axis_distance_matrix",
    "line_to_line_distance_matrix",
)

def compare_with_witness(reference, candidate):
    if reference["labels"] != candidate["labels"]:
        raise AssertionError("M_O and M_T hinge labels/order differ")
    errors = {}
    witnesses = {}
    for key in KEYS:
        delta = np.abs(reference[key] - candidate[key])
        flat = int(np.argmax(delta))
        i, j = np.unravel_index(flat, delta.shape)
        errors[key] = float(delta[i, j])
        witnesses[key] = {
            "matrix": key,
            "row": int(i),
            "column": int(j),
            "label_pair": [list(reference["labels"][i]), list(reference["labels"][j])],
            "M_O_entry": float(reference[key][i, j]),
            "M_T_entry": float(candidate[key][i, j]),
            "absolute_difference": float(delta[i, j]),
        }
    winner = max(KEYS, key=lambda key: errors[key])
    return errors, witnesses[winner], winner

def audit():
    body_ids, mo_records = body_local_joint_data(0.5)
    mo_poses, _ = mo_configuration(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    mo_rows, mo_point_gap, mo_axis_gap = hinge_lines(mo_poses, mo_records)
    mo_inv = global_invariants(mo_rows)

    reports = []
    for r in SAMPLES:
        mt_records = mt_records_in_aligned_frames(
            r, body_ids, mo_records, mapping, mt_nodes, mt_edges
        )
        mt_result = audit_one_r(
            r, body_ids, mo_records, mapping, mt_nodes, mt_edges,
            include_poses=True
        )
        mt_rows, mt_point_gap, mt_axis_gap = hinge_lines(
            mt_result["_aligned_poses"], mt_records
        )
        mt_inv = global_invariants(mt_rows)
        errors, witness, winning_matrix = compare_with_witness(
            mo_inv, mt_inv
        )
        max_error = max(errors.values())
        internal_gap = max(
            mo_point_gap, mo_axis_gap, mt_point_gap, mt_axis_gap
        )
        reports.append({
            "r": r,
            "status": "PASS" if internal_gap < TOL and max_error >= TOL else "FAIL",
            "internal_hinge_max_gap": internal_gap,
            "per_matrix_max_errors": errors,
            "max_error": max_error,
            "separating_matrix": winning_matrix,
            "scalar_witness": witness,
            "separation_margin_over_tolerance": max_error / TOL,
        })

    all_pass = len(reports) == len(SAMPLES) and all(
        item["status"] == "PASS" for item in reports
    )
    return {
        "status": "PASS" if all_pass else "FAIL",
        "model": "T331 global 24-hinge-line invariants, swept over M_T parameter",
        "exact_incidence_bookkeeping": {
            "panels": len(mt_nodes),
            "DAPs": len(mt_edges),
            "hinge_lines": 24,
            "T324_graph_isomorphisms": iso_count,
        },
        "M_T_parameter_samples": SAMPLES,
        "tolerance": TOL,
        "sample_reports": reports,
        "minimum_separation_margin_over_tolerance": min(
            item["separation_margin_over_tolerance"] for item in reports
        ),
        "epistemic_status": (
            "EXACT_FINITE_INCIDENCE_BOOKKEEPING; NUMERIC_PARAMETER_SWEEP_AND_SCALAR_WITNESSES; "
            "SYMBOLIC_EXACTNESS_AND_GLOBAL_COMPONENT_CONNECTIVITY_OPEN"
        ),
        "interpretation": (
            "At each listed M_T parameter, a recorded entry of one global invariant "
            "matrix separates the sampled M_O and relabelled M_T representatives. "
            "This is a numerical finite-sample result, not an exact algebraic "
            "certificate for all r and not a proof of connectedness or disconnection "
            "of the full configuration variety."
        ),
    }

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T332 global invariant witness sweep failed")
