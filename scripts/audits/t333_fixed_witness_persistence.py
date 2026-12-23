#!/usr/bin/env python3
"""T333: fixed-label scalar witness persistence on the physical M_T interval.

This deliberately does not call a changing argmax a symbolic formula. It
freezes one matrix entry and its two hinge labels at r=1/4, then tracks that
same scalar comparison over a dense finite grid. The frame alignment still
uses the numerical T324 Kabsch/SVD construction.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import graph_data, audit_one_r
from scripts.audits.t329_labelled_incidence_gram import mt_records_in_aligned_frames
from scripts.audits.t331_global_hinge_line_invariants import hinge_lines, global_invariants
from scripts.audits.t332_global_invariant_witness_sweep import compare_with_witness

TOL = 2e-8
LEFT = 0.0
RIGHT = 0.5
GRID_SIZE = 101

def build_invariants(r, body_ids, mo_records, mapping, mt_nodes, mt_edges):
    mt_records = mt_records_in_aligned_frames(
        r, body_ids, mo_records, mapping, mt_nodes, mt_edges
    )
    result = audit_one_r(
        r, body_ids, mo_records, mapping, mt_nodes, mt_edges,
        include_poses=True
    )
    rows, point_gap, axis_gap = hinge_lines(result["_aligned_poses"], mt_records)
    return global_invariants(rows), max(point_gap, axis_gap)

def audit():
    body_ids, mo_records = body_local_joint_data(0.5)
    mo_poses, _ = __import__(
        "scripts.audit_vesica_jitterbug_revolute_jacobian",
        fromlist=["configuration"]
    ).configuration(0.5)
    mo_rows, mo_point_gap, mo_axis_gap = hinge_lines(mo_poses, mo_records)
    mo_inv = global_invariants(mo_rows)
    mt_nodes, mt_edges, _, _, mapping, iso_count = graph_data()

    anchor_r = 0.25
    anchor_inv, anchor_gap = build_invariants(
        anchor_r, body_ids, mo_records, mapping, mt_nodes, mt_edges
    )
    _, anchor_witness, _ = compare_with_witness(mo_inv, anchor_inv)
    key = anchor_witness["matrix"]
    i, j = anchor_witness["row"], anchor_witness["column"]
    labels = [list(mo_inv["labels"][i]), list(mo_inv["labels"][j])]
    mo_value = float(mo_inv[key][i, j])

    reports = []
    for r in np.linspace(LEFT + 1e-5, RIGHT - 1e-5, GRID_SIZE):
        mt_inv, internal_gap = build_invariants(
            float(r), body_ids, mo_records, mapping, mt_nodes, mt_edges
        )
        if mt_inv["labels"] != mo_inv["labels"]:
            raise AssertionError("fixed witness labels changed along parameter grid")
        mt_value = float(mt_inv[key][i, j])
        delta = abs(mo_value - mt_value)
        reports.append({
            "r": float(r),
            "M_O_entry": mo_value,
            "M_T_entry": mt_value,
            "absolute_difference": delta,
            "internal_hinge_gap": internal_gap,
        })

    min_item = min(reports, key=lambda x: x["absolute_difference"])
    max_gap = max(x["internal_hinge_gap"] for x in reports)
    min_delta = min_item["absolute_difference"]
    passed = (
        len(reports) == GRID_SIZE
        and iso_count == 48
        and max(mo_point_gap, mo_axis_gap, max_gap) < TOL
        and min_delta > TOL
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "model": "one fixed T332 global-invariant matrix entry, frozen at r=1/4",
        "interval": "(0, 1/2), physical M_T segment-fraction interval",
        "grid_size": GRID_SIZE,
        "anchor_parameter": anchor_r,
        "fixed_matrix": key,
        "fixed_row": i,
        "fixed_column": j,
        "fixed_label_pair": labels,
        "M_O_fixed_entry": mo_value,
        "minimum_sampled_absolute_separation": min_delta,
        "minimum_at_r": min_item["r"],
        "maximum_internal_hinge_gap": max_gap,
        "tolerance": TOL,
        "T324_graph_isomorphisms": iso_count,
        "samples": reports,
        "epistemic_status": (
            "NUMERIC_FIXED_SCALAR_WITNESS_ON_101_POINT_GRID; "
            "SYMBOLIC_FORMULA_AND_CONTINUOUS_INTERVAL_CERTIFICATE_OPEN"
        ),
        "limitation": (
            "The same labelled scalar entry is tracked throughout the grid, "
            "rather than selecting a new argmax at each r. Nevertheless the "
            "poses and frame alignment are floating-point T324 constructions "
            "using Kabsch/SVD. A finite grid is not a proof for every r and "
            "does not establish global component connectivity."
        ),
    }

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T333 fixed-witness persistence audit failed")
