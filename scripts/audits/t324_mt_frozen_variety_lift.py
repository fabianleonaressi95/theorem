#!/usr/bin/env python3
"""T324: lift Stachel M_T into the same frozen SE(3)^20 variety as M_O.

The script proves the panel--DAP incidence graph is the cube graph by exact
finite enumeration, constructs an explicit graph isomorphism, aligns every
M_T panel and DAP body-local frame to the frozen M_O body-local geometry, and
evaluates the T323 nonlinear constraint map on several M_T poses.
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration as mo_configuration
from scripts.audits.t312_stachel_mt_finite_pose import build as mt_build
from scripts.audits.t323_nonlinear_se20_constraint_map import (
    body_local_joint_data,
    nonlinear_constraints,
    finite_difference_jacobian,
)


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-13:
        raise ValueError("zero vector")
    return x / n


def graph_data():
    mt_nodes = [(i, tag) for i in range(4) for tag in ("plus", "minus")]
    cube_nodes = list(itertools.product((-1, 1), repeat=3))
    mt_edges = set()
    for omitted in range(4):
        others = [i for i in range(4) if i != omitted]
        for tag in ("plus", "minus"):
            mt_edges.add(tuple(sorted(((omitted, tag),
                                       (others[0], "minus" if tag == "plus" else "plus")))))
            mt_edges.add(tuple(sorted(((omitted, tag),
                                       (others[1], "minus" if tag == "plus" else "plus")))))
            mt_edges.add(tuple(sorted(((omitted, tag),
                                       (others[2], "minus" if tag == "plus" else "plus")))))
    # The tetrahedral edge-fraction construction determines the actual
    # incidence graph. Build it from its twelve shared edge points below.
    mt_edges = set()
    V = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
    V = V / (2.0 * math.sqrt(2.0))
    faces = []
    for omitted in range(4):
        ids = [i for i in range(4) if i != omitted]
        A, B, C = (V[i] for i in ids)
        outward = unit(-V[omitted])
        if np.dot(np.cross(B-A, C-A), outward) < 0:
            ids[1], ids[2] = ids[2], ids[1]
        faces.append((omitted, tuple(ids)))
    r = 0.23
    ell = math.sqrt(3*r*r - 3*r + 1)
    V = V / ell
    records = {}
    for omitted, ids in faces:
        A, B, C = (V[i] for i in ids)
        for tag, frac in (("plus", r), ("minus", 1-r)):
            tri = ((1-frac)*A+frac*B,
                   (1-frac)*B+frac*C,
                   (1-frac)*C+frac*A)
            for q, p in enumerate(tri):
                i, j = ids[q], ids[(q+1) % 3]
                lo, hi = sorted((i, j))
                edge_fraction = float(np.linalg.norm(p-V[lo]) /
                                      np.linalg.norm(V[hi]-V[lo]))
                key = (lo, hi, round(edge_fraction, 10))
                records.setdefault(key, []).append((omitted, tag))
    for pair in records.values():
        if len(pair) != 2:
            raise AssertionError("each tetrahedron-edge hinge point must have degree two")
        mt_edges.add(tuple(sorted(pair)))

    cube_edges = {
        tuple(sorted((a, b)))
        for a in cube_nodes for b in cube_nodes
        if sum(x != y for x, y in zip(a, b)) == 1
    }
    mt_adj = {v: set() for v in mt_nodes}
    cube_adj = {v: set() for v in cube_nodes}
    for a, b in mt_edges:
        mt_adj[a].add(b); mt_adj[b].add(a)
    for a, b in cube_edges:
        cube_adj[a].add(b); cube_adj[b].add(a)
    isomorphisms = []
    for image in itertools.permutations(cube_nodes):
        mapping = dict(zip(mt_nodes, image))
        if all({mapping[w] for w in mt_adj[v]} == cube_adj[mapping[v]]
               for v in mt_nodes):
            isomorphisms.append(mapping)
    if len(mt_edges) != 12 or any(len(mt_adj[v]) != 3 for v in mt_nodes):
        raise AssertionError("M_T incidence graph is not cubic with 12 DAPs")
    if len(isomorphisms) != 48:
        raise AssertionError(f"expected 48 cube graph isomorphisms, got {len(isomorphisms)}")
    return mt_nodes, mt_edges, cube_nodes, cube_edges, isomorphisms[0], len(isomorphisms)


def kabsch(src, dst):
    """Proper rotation A and translation b with dst ~= A*src+b (column vectors)."""
    src = np.asarray(src, dtype=float)
    dst = np.asarray(dst, dtype=float)
    cs, cd = src.mean(axis=0), dst.mean(axis=0)
    H = (src-cs).T @ (dst-cd)
    U, _, Vt = np.linalg.svd(H)
    A = Vt.T @ U.T
    if np.linalg.det(A) < 0:
        Vt[-1, :] *= -1
        A = Vt.T @ U.T
    b = cd - A @ cs
    err = float(np.max(np.linalg.norm((A @ src.T).T+b-dst, axis=1)))
    return A, b, err


def frame_from_axes(a0, a1):
    e1 = unit(a0)
    cosine = float(np.dot(e1, unit(a1)))
    e2 = unit(unit(a1)-cosine*e1)
    e3 = unit(np.cross(e1, e2))
    return np.column_stack((e1, e2, e3))


def audit_one_r(r, body_ids, target_records, mapping, mt_nodes, mt_edges, include_poses=False):
    panels, joints, _ = mt_build(float(r))
    target_by_panel_dap = {
        (rec["panel_id"], rec["dap_id"]): rec for rec in target_records
    }
    mo_edge_to_dap = {}
    for dap_id in {rec["dap_id"] for rec in target_records}:
        endpoints = frozenset(rec["panel_id"][1]
                              for rec in target_records if rec["dap_id"] == dap_id)
        if len(endpoints) != 2:
            raise AssertionError("M_O DAP must join two distinct panels")
        mo_edge_to_dap[endpoints] = dap_id

    # Recover the M_T-to-M_O DAP correspondence from the graph isomorphism.
    mt_joint_target = {}
    for jidx, joint in enumerate(joints):
        mt_panels = [inc[0] for inc in joint["incidences"]]
        mapped = [("panel", mapping[p]) for p in mt_panels]
        target_edge = frozenset(p[1] for p in mapped)
        if target_edge not in mo_edge_to_dap:
            raise AssertionError("graph isomorphism failed to map a DAP edge")
        mt_joint_target[jidx] = mo_edge_to_dap[target_edge]

    source_poses = {}
    for pkey, panel in panels.items():
        source_poses[("panel", pkey)] = (panel["origin"], panel["rotation"])
    for jidx, joint in enumerate(joints):
        d0, d1 = (unit(a) for a in joint["axes"])
        source_poses[("dap", jidx)] = (
            np.asarray(joint["point"], dtype=float),
            frame_from_axes(d0, d1),
        )

    # Gather M_T local hinge data keyed by the mapped target body incidence.
    mt_panel_data = {pkey: [] for pkey in panels}
    mt_dap_data = {jidx: [] for jidx in range(len(joints))}
    for jidx, joint in enumerate(joints):
        dap_id = mt_joint_target[jidx]
        for side, (pkey, vertex_index) in enumerate(joint["incidences"]):
            origin, rotation = source_poses[("panel", pkey)]
            point = np.asarray(joint["point"], dtype=float)
            axis = unit(joint["axes"][side])
            mt_panel_data[pkey].append((
                dap_id,
                rotation.T @ (point-origin),
                unit(rotation.T @ axis),
            ))
            d_origin, d_rotation = source_poses[("dap", jidx)]
            mt_dap_data[jidx].append((
                ("panel", mapping[pkey]),
                unit(d_rotation.T @ axis),
            ))

    aligned_poses = {}
    alignment_errors = []
    # Panels: align the three labelled hinge points; check their parallel axes.
    for pkey in mt_nodes:
        target_panel_id = ("panel", mapping[pkey])
        entries = mt_panel_data[pkey]
        if len(entries) != 3:
            raise AssertionError("each triangular panel must have three hinges")
        src_points, dst_points, axis_errors = [], [], []
        for dap_id, src_point, src_axis in entries:
            target = target_by_panel_dap[(target_panel_id, dap_id)]
            src_points.append(src_point)
            dst_points.append(target["panel_point"])
            axis_errors.append((src_axis, target["panel_axis"]))
        A, b, err = kabsch(src_points, dst_points)
        alignment_errors.append(err)
        for src_axis, dst_axis in axis_errors:
            alignment_errors.append(min(
                np.linalg.norm(A @ src_axis - dst_axis),
                np.linalg.norm(A @ src_axis + dst_axis),
            ))
        source_origin, source_rotation = source_poses[("panel", pkey)]
        new_rotation = source_rotation @ A.T
        new_origin = source_origin - new_rotation @ b
        aligned_poses[target_panel_id] = (new_origin, new_rotation)

    # DAPs: align their two intersecting axis lines in the target local frame.
    for jidx, joint in enumerate(joints):
        dap_id = mt_joint_target[jidx]
        entries = mt_dap_data[jidx]
        target_axes = []
        for panel_id, _ in entries:
            target_axes.append(target_by_panel_dap[(panel_id, dap_id)]["dap_axis"])
        src_axes = [axis for _, axis in entries]
        src_frame = frame_from_axes(src_axes[0], src_axes[1])
        dst_frame = frame_from_axes(target_axes[0], target_axes[1])
        A = dst_frame @ src_frame.T
        axis_error = max(
            min(np.linalg.norm(A @ src_axes[k]-target_axes[k]),
                np.linalg.norm(A @ src_axes[k]+target_axes[k]))
            for k in range(2)
        )
        alignment_errors.append(float(axis_error))
        source_origin, source_rotation = source_poses[("dap", jidx)]
        new_rotation = source_rotation @ A.T
        aligned_poses[dap_id] = (source_origin.copy(), new_rotation)

    F = nonlinear_constraints(aligned_poses, body_ids, target_records)
    J = finite_difference_jacobian(aligned_poses, body_ids, target_records)
    singular_values = np.linalg.svd(J, compute_uv=False)
    machine_rank_tol = max(J.shape) * np.finfo(float).eps * float(singular_values[0]) * 100.0
    robust_rank_tol = 1e-8 * float(singular_values[0])
    jacobian_rank = int(np.sum(singular_values > robust_rank_tol))
    return {
        "r": float(r),
        "constraint_inf_norm": float(np.linalg.norm(F, ord=np.inf)),
        "constraint_l2_norm": float(np.linalg.norm(F)),
        "max_body_local_alignment_error": max(alignment_errors),
        "finite_difference_jacobian_rank": jacobian_rank,
        "finite_difference_jacobian_nullity": 120 - jacobian_rank,
        "smallest_retained_singular_value": float(singular_values[jacobian_rank-1]),
        "machine_rank_tolerance": float(machine_rank_tol),
        "robust_relative_rank_tolerance": float(robust_rank_tol),
        "smallest_12_singular_values": singular_values[-12:].tolist(),
        "mapped_DAP_count": len(set(mt_joint_target.values())),
        "mapped_panel_count": len(mt_nodes),
        **({"_aligned_poses": aligned_poses} if include_poses else {}),
    }


def so3_log(R):
    cosine = float(np.clip((np.trace(R)-1.0)/2.0, -1.0, 1.0))
    theta = math.acos(cosine)
    vee = np.array([R[2,1]-R[1,2], R[0,2]-R[2,0], R[1,0]-R[0,1]])
    if theta < 1e-8:
        return 0.5*vee
    return theta/(2.0*math.sin(theta))*vee


def mt_branch_tangent(body_ids, target_records, mapping, mt_nodes, mt_edges, r=0.25, h=1e-4):
    minus = audit_one_r(r-h, body_ids, target_records, mapping, mt_nodes, mt_edges, True)["_aligned_poses"]
    center = audit_one_r(r, body_ids, target_records, mapping, mt_nodes, mt_edges, True)["_aligned_poses"]
    plus = audit_one_r(r+h, body_ids, target_records, mapping, mt_nodes, mt_edges, True)["_aligned_poses"]
    tangent = np.zeros(120)
    G = np.zeros((120, 6))
    for i, body_id in enumerate(body_ids):
        om, Rm = minus[body_id]
        op, Rp = plus[body_id]
        origin, rotation = center[body_id]
        tangent[6*i:6*i+3] = (op-om)/(2*h)
        tangent[6*i+3:6*i+6] = so3_log(Rp @ Rm.T)/(2*h)
        G[6*i:6*i+3, 0:3] = np.eye(3)
        x,y,z = origin
        G[6*i:6*i+3, 3:6] = np.array([[0,z,-y],[-z,0,x],[y,-x,0]])
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    coeff, *_ = np.linalg.lstsq(G, tangent, rcond=None)
    nonrigid = tangent-G@coeff
    J = finite_difference_jacobian(center, body_ids, target_records)
    return {
        "r": r,
        "step": h,
        "tangent_norm": float(np.linalg.norm(tangent)),
        "nonrigid_tangent_norm_after_SE3_quotient": float(np.linalg.norm(nonrigid)),
        "full_tangent_relative_constraint_residual": float(np.linalg.norm(J@tangent)/max(np.linalg.norm(tangent),1e-30)),
        "nonrigid_tangent_relative_constraint_residual": float(np.linalg.norm(J@nonrigid)/max(np.linalg.norm(nonrigid),1e-30)),
    }


def audit():
    body_ids, target_records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    samples = [0.05, 0.125, 1/3, 0.375, 0.49]
    reports = [
        audit_one_r(r, body_ids, target_records, mapping, mt_nodes, mt_edges)
        for r in samples
    ]
    max_f = max(x["constraint_inf_norm"] for x in reports)
    max_align = max(x["max_body_local_alignment_error"] for x in reports)
    passed = (
        len(mt_nodes) == len(cube_nodes) == 8
        and len(mt_edges) == len(cube_edges) == 12
        and iso_count == 48
        and all(x["mapped_DAP_count"] == 12 and x["mapped_panel_count"] == 8
                for x in reports)
        and max_f < 2e-8
        and max_align < 2e-8
        and all(x["finite_difference_jacobian_rank"] <= 113 for x in reports)
    )
    tangent_report = mt_branch_tangent(body_ids, target_records, mapping, mt_nodes, mt_edges)
    passed = passed and (
        tangent_report["nonrigid_tangent_norm_after_SE3_quotient"] > 1e-6
        and tangent_report["nonrigid_tangent_relative_constraint_residual"] < 2e-5
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "incidence_graph": "M_T panel-DAP graph is isomorphic to the M_O cube graph Q3",
        "exact_combinatorial_checks": {
            "M_T_panel_vertices": len(mt_nodes),
            "M_T_DAP_edges": len(mt_edges),
            "all_panel_degrees": [3]*8,
            "all_DAP_degrees": [2]*12,
            "cube_graph_isomorphisms_exhaustively_found": iso_count,
            "chosen_isomorphism": {str(k): list(v) for k,v in mapping.items()},
        },
        "frozen_model": "T323 body-local panel triangles and DAP axis pairs at M_O t=1/2",
        "M_T_parameter_samples": samples,
        "max_constraint_inf_norm": max_f,
        "max_body_local_alignment_error": max_align,
        "finite_difference_jacobian_ranks": [x["finite_difference_jacobian_rank"] for x in reports],
        "finite_difference_jacobian_nullities": [x["finite_difference_jacobian_nullity"] for x in reports],
        "M_T_nonrigid_branch_tangent": tangent_report,
        "samples": reports,
        "interpretation": (
            "After a panel/DAP relabelling and proper rigid changes of each body's "
            "local frame, the sampled M_T finite poses satisfy the same frozen "
            "nonlinear SE(3)^20 revolute constraints as M_O. Thus M_O and M_T are "
            "two explicitly exhibited finite-motion families in one fixed "
            "abstract linkage configuration variety. This does not show they "
            "belong to the same connected component."
        ),
        "epistemic_status": (
            "EXACT_COMBINATORIAL_GRAPH_ISOMORPHISM; NUMERIC_LOCAL_FRAME_LIFT, "
            "FROZEN_CONSTRAINT_RESIDUALS_AND_M_T_NONRIGID_TANGENT; GLOBAL_COMPONENT_CONNECTIVITY_OPEN"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T324 M_T frozen-variety lift audit failed")
