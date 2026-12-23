#!/usr/bin/env python3
"""T331: global, cross-body rigid-motion invariants of the 24 hinge lines."""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration as mo_configuration
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import graph_data, audit_one_r
from scripts.audits.t329_labelled_incidence_gram import mt_records_in_aligned_frames

TOL = 2e-8

def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-13:
        raise ValueError("zero direction")
    return x/n

def hinge_lines(poses, records):
    """Recover each hinge line in one common world frame from both incident bodies."""
    rows = []
    max_point_gap = 0.0
    max_axis_gap = 0.0
    for rec in sorted(records, key=lambda x: (str(x["panel_id"]), str(x["dap_id"]))):
        op, Rp = poses[rec["panel_id"]]
        od, Rd = poses[rec["dap_id"]]
        pp = np.asarray(op) + np.asarray(Rp) @ np.asarray(rec["panel_point"])
        pd = np.asarray(od) + np.asarray(Rd) @ np.asarray(rec["dap_point"])
        up = unit(np.asarray(Rp) @ np.asarray(rec["panel_axis"]))
        ud = unit(np.asarray(Rd) @ np.asarray(rec["dap_axis"]))
        point_gap = float(np.linalg.norm(pp-pd))
        axis_gap = float(min(np.linalg.norm(up-ud), np.linalg.norm(up+ud)))
        max_point_gap = max(max_point_gap, point_gap)
        max_axis_gap = max(max_axis_gap, axis_gap)
        if float(np.dot(up, ud)) < 0:
            ud = -ud
        axis = unit(up+ud)
        point = 0.5*(pp+pd)
        rows.append({
            "panel_id": str(rec["panel_id"]),
            "dap_id": str(rec["dap_id"]),
            "point": point,
            "axis": axis,
        })
    if len(rows) != 24:
        raise AssertionError(f"expected 24 hinge lines, got {len(rows)}")
    return rows, max_point_gap, max_axis_gap

def global_invariants(rows):
    points = np.asarray([r["point"] for r in rows], dtype=float)
    axes = np.asarray([unit(r["axis"]) for r in rows], dtype=float)
    point_distances = np.linalg.norm(points[:,None,:]-points[None,:,:], axis=2)
    axis_projective_gram = np.abs(axes @ axes.T)
    point_to_axis = np.zeros((len(rows),len(rows)))
    line_line = np.zeros((len(rows),len(rows)))
    for i, pi in enumerate(points):
        for j, (pj, uj) in enumerate(zip(points, axes)):
            point_to_axis[i,j] = np.linalg.norm(np.cross(pi-pj, uj))
            cross = np.cross(axes[i], uj)
            denom = float(np.linalg.norm(cross))
            delta = pj-points[i]
            if denom > 1e-12:
                line_line[i,j] = abs(float(np.dot(delta,cross)))/denom
            else:
                line_line[i,j] = np.linalg.norm(np.cross(delta, axes[i]))
    return {
        "labels": [(r["panel_id"],r["dap_id"]) for r in rows],
        "point_distance_matrix": point_distances,
        "axis_projective_gram": axis_projective_gram,
        "point_to_axis_distance_matrix": point_to_axis,
        "line_to_line_distance_matrix": line_line,
    }

def compare(a,b):
    if a["labels"] != b["labels"]:
        raise AssertionError("M_O and relabelled M_T hinge labels/order differ")
    errors={}
    for key in ("point_distance_matrix","axis_projective_gram",
                "point_to_axis_distance_matrix","line_to_line_distance_matrix"):
        errors[key]=float(np.max(np.abs(a[key]-b[key])))
    return errors

def audit():
    body_ids, mo_records = body_local_joint_data(0.5)
    mo_poses, _ = mo_configuration(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    mt_records = mt_records_in_aligned_frames(
        0.25, body_ids, mo_records, mapping, mt_nodes, mt_edges
    )
    mt_result = audit_one_r(0.25, body_ids, mo_records, mapping,
                            mt_nodes, mt_edges, include_poses=True)
    mt_poses = mt_result["_aligned_poses"]
    mo_rows, mo_point_gap, mo_axis_gap = hinge_lines(mo_poses, mo_records)
    mt_rows, mt_point_gap, mt_axis_gap = hinge_lines(mt_poses, mt_records)
    mo_inv, mt_inv = global_invariants(mo_rows), global_invariants(mt_rows)
    errors = compare(mo_inv, mt_inv)
    max_error = max(errors.values())
    internal_ok = max(mo_point_gap,mt_point_gap,mo_axis_gap,mt_axis_gap) < TOL
    return {
        "status": "PASS" if internal_ok and np.isfinite(max_error) else "FAIL",
        "model": "24 global hinge lines recovered from both incident body poses",
        "exact_incidence_counts": {"panels":len(mt_nodes),"DAPs":len(mt_edges),"hinge_lines":24},
        "T324_graph_isomorphisms": iso_count,
        "M_T_sample_parameter":0.25,
        "internal_hinge_consistency":{
            "M_O_max_point_gap":mo_point_gap,
            "M_O_max_axis_gap":mo_axis_gap,
            "M_T_max_point_gap":mt_point_gap,
            "M_T_max_axis_gap":mt_axis_gap,
            "tolerance":TOL
        },
        "cross_body_global_invariant_max_errors":errors,
        "max_global_invariant_error":max_error,
        "global_package_distinguishes_sampled_representatives":bool(max_error>=TOL),
        "invariants":"24x24 pairwise hinge-point distances; projective axis Gram; point-to-axis distances; line-to-line distances",
        "interpretation":(
            "These matrices are invariant under one common rigid motion of the whole assembly, "
            "but unlike T330 they retain cross-body spatial relations. A mismatch distinguishes "
            "the sampled representatives by this global scalar package. Agreement would only "
            "show that this finite package does not distinguish them; neither outcome proves "
            "global connectedness or a finite path in the full configuration variety."
        ),
        "epistemic_status":"EXACT_INCIDENCE_BOOKKEEPING; NUMERIC_GLOBAL_RIGID_MOTION_INVARIANTS; GLOBAL_COMPONENT_CONNECTIVITY_OPEN"
    }

if __name__ == "__main__":
    result=audit()
    print(json.dumps(result,indent=2))
    if result["status"]!="PASS":
        raise SystemExit("T331 global hinge-line audit failed")
