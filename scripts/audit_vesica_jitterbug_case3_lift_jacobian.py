"""Exact Case-3 static lift candidate and full 20-body/24-joint tangent audit.

The candidate is deliberately classified as singular: three distinct DAP
joint centres coincide, and the unique non-rigid full-mechanism tangent
breaks the two normal-identification pairs defining the Case-3 quotient.
No finite integrability or collision-free realization is claimed.
"""
from __future__ import annotations
import itertools
import json
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_jitterbug_case3_panel_lift import PANEL_LABELS, NORMAL_NODE, panel_incidence
from scripts.audit_vesica_jitterbug_stachel_case3_graph import configuration, spherical_jacobian, _parameter_tangents, COS_BAR

THETA = 2.0 * np.pi / 3.0

def exact_candidate_points():
    """Twelve shared DAP points; radicals are exact Stachel-normalized coordinates."""
    r3, r6 = np.sqrt(3.0), np.sqrt(6.0)
    return np.array([
        [0.0, -0.5, -r6/4.0],
        [-r3/2.0, 0.0, -r6/4.0],
        [0.0, 0.5, -r6/4.0],
        [-1.0/(2.0*r3), -1.0, r6/12.0],
        [1.0/r3, -0.5, r6/12.0],
        [-1.0/(2.0*r3), 0.0, r6/12.0],
        [0.0, 0.5, -r6/4.0],
        [1.0/r3, -0.5, r6/12.0],
        [-1.0/(2.0*r3), 0.0, r6/12.0],
        [-1.0/(2.0*r3), 1.0, r6/12.0],
        [1.0/(2.0*r3), 0.0, 5.0*r6/12.0],
        [1.0/r3, 0.5, r6/12.0],
    ], dtype=float)

def _unit(v):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n < 1e-14:
        raise ValueError("zero-length axis")
    return v / n

def _skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])

def _assemble_mechanical_jacobian(points, normals, edges, incident):
    poses = {}
    for panel in PANEL_LABELS:
        tri = np.array([points[next(i for i, edge in enumerate(edges) if edge == e)] for e in incident[panel]])
        poses[("panel", panel)] = tri.mean(axis=0)
    joint_records = []
    edge_index = {edge: i for i, edge in enumerate(edges)}
    for edge in edges:
        dap_id = ("dap", edge)
        point = points[edge_index[edge]]
        poses[dap_id] = point
        for panel in edge:
            joint_records.append({
                "panel_id": ("panel", panel), "dap_id": dap_id,
                "point": point, "world_axis": normals[panel],
            })
    body_ids = sorted(poses, key=lambda item: (item[0], item[1]))
    body_index = {body_id: i for i, body_id in enumerate(body_ids)}
    blocks = []
    for rec in joint_records:
        panel_id, dap_id = rec["panel_id"], rec["dap_id"]
        op, od, point = poses[panel_id], poses[dap_id], rec["point"]
        axis = _unit(rec["world_axis"])
        rp, rd = point - op, point - od
        reference = np.array([1.0, 0.0, 0.0])
        if abs(float(axis @ reference)) > 0.8:
            reference = np.array([0.0, 1.0, 0.0])
        q1 = _unit(np.cross(axis, reference))
        q2 = _unit(np.cross(axis, q1))
        block = np.zeros((5, 120))
        ip, idap = 6*body_index[panel_id], 6*body_index[dap_id]
        block[0:3, ip:ip+3] = np.eye(3)
        block[0:3, ip+3:ip+6] = -_skew(rp)
        block[0:3, idap:idap+3] = -np.eye(3)
        block[0:3, idap+3:idap+6] = _skew(rd)
        block[3, ip+3:ip+6] = q1
        block[3, idap+3:idap+6] = -q1
        block[4, ip+3:ip+6] = q2
        block[4, idap+3:idap+6] = -q2
        blocks.append(block)
    return np.vstack(blocks), poses, body_ids

def audit():
    points = exact_candidate_points()
    names = ("A", "B", "C", "D", "E", "F")
    graph_normals = configuration(THETA, THETA)
    normals = {panel: graph_normals[names.index(NORMAL_NODE[label])]
               for panel, label in PANEL_LABELS.items()}
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    plane_residuals, metric_residuals = [], []
    offsets = {}
    for panel in PANEL_LABELS:
        n = normals[panel]
        ids = [edge_index[e] for e in incident[panel]]
        values = points[ids] @ n
        offsets[panel] = float(np.mean(values))
        plane_residuals.extend(values - values.mean())
        for i, j in itertools.combinations(ids, 2):
            metric_residuals.append(float(np.sum((points[i] - points[j])**2) - 1.0))
    dap_cosines = [float(normals[a] @ normals[b]) for a, b in edges]
    coincident = []
    for i, j in itertools.combinations(range(len(edges)), 2):
        if np.linalg.norm(points[i] - points[j]) < 1e-10:
            coincident.append([i, j])
    plane_keys = set()
    for panel in PANEL_LABELS:
        n = normals[panel].copy()
        h = offsets[panel]
        first = next((v for v in n if abs(float(v)) > 1e-10), 1.0)
        if first < 0.0:
            n, h = -n, -h
        plane_keys.add(tuple(np.round(np.r_[n, h], 9)))

    J, poses, body_ids = _assemble_mechanical_jacobian(points, normals, edges, incident)
    singular_values = np.linalg.svd(J, compute_uv=False)
    tolerance = max(J.shape) * np.finfo(float).eps * float(singular_values[0]) * 100.0
    rank = int(np.sum(singular_values > tolerance))
    nullity = int(J.shape[1] - rank)
    _, _, vh = np.linalg.svd(J, full_matrices=True)
    null_basis = vh[rank:, :].T
    rigid = np.zeros((120, 6))
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id]
        rigid[6*i:6*i+3, 0:3] = np.eye(3)
        rigid[6*i:6*i+3, 3:6] = -_skew(origin)
        rigid[6*i+3:6*i+6, 3:6] = np.eye(3)
    projected = null_basis - rigid @ np.linalg.lstsq(rigid, null_basis, rcond=None)[0]
    u, projected_singular, _ = np.linalg.svd(projected, full_matrices=False)
    internal = u[:, 0]
    internal_residual = float(np.linalg.norm(J @ internal))
    normal_rates = {}
    for i, body_id in enumerate(body_ids):
        if body_id[0] == "panel":
            panel = body_id[1]
            omega = internal[6*i+3:6*i+6]
            normal_rates[panel] = np.cross(omega, normals[panel])
    pair_defs = {
        "A": ((1, 2, 3), (1, 5, 4)),
        "B": ((6, 2, 3), (6, 5, 4)),
    }
    pair_mismatches = {name: float(np.linalg.norm(normal_rates[a] - normal_rates[b]))
                       for name, (a, b) in pair_defs.items()}
    graph_jacobian, bases = spherical_jacobian(graph_normals)
    graph_parameter_tangents = _parameter_tangents(THETA, THETA, bases, step=1e-6)
    graph_rank = int(np.linalg.matrix_rank(graph_jacobian, tol=1e-10))
    graph_parameter_rank = int(np.linalg.matrix_rank(graph_parameter_tangents, tol=1e-9))
    max_plane = float(np.max(np.abs(plane_residuals)))
    max_metric = float(np.max(np.abs(metric_residuals)))
    max_angle = max(abs(value - COS_BAR) for value in dap_cosines)
    passed = (max_plane < 1e-12 and max_metric < 1e-12 and max_angle < 1e-12
              and J.shape == (120, 120) and rank == 113 and nullity == 7
              and graph_rank == 7 and graph_parameter_rank == 2
              and min(pair_mismatches.values()) > 1e-3 and len(coincident) == 3)
    return {
        "status": "PASS" if passed else "FAIL",
        "classification": "SINGULAR_STATIC_LIFT; CASE3_QUOTIENT_TANGENT_NOT_LIFTED_AT_THIS_CONFIGURATION",
        "graph_parameters": {"theta_C": THETA, "theta_D": THETA},
        "static_lift": {
            "labelled_panels": 8, "physical_DAP_joints": 12,
            "max_panel_plane_residual": max_plane,
            "max_unit_side_squared_residual": max_metric,
            "max_DAP_axis_cosine_residual": max_angle,
            "distinct_panel_planes": len(plane_keys),
            "coincident_DAP_joint_center_pairs": coincident,
            "coincident_DAP_joint_center_pair_count": len(coincident),
            "status": "EXACT_RADICAL_COORDINATES_NUMERICALLY_VERIFIED",
        },
        "full_mechanical_jacobian": {
            "shape": list(J.shape), "bodies": len(body_ids),
            "revolute_joints": len(joint_records), "scalar_constraints": 120,
            "rank": rank, "nullity_including_SE3": nullity,
            "SE3_gauge_dimension": 6, "instantaneous_internal_nullity": nullity - 6,
            "smallest_nonzero_singular_value": float(singular_values[rank-1]),
            "largest_numerical_null_singular_value": float(singular_values[rank]),
            "internal_tangent_constraint_residual": internal_residual,
            "projected_nullspace_singular_values": projected_singular.tolist(),
        },
        "case3_graph_tangent": {
            "spherical_jacobian_shape": list(graph_jacobian.shape),
            "spherical_jacobian_rank": graph_rank,
            "internal_graph_modes_modulo_SO3": 2,
            "independent_parameter_tangent_rank": graph_parameter_rank,
            "normal_identification_pair_rate_mismatch": pair_mismatches,
            "case3_quotient_tangent_lifted": False,
            "reason": "The unique non-rigid full-mechanism tangent changes the two panels in each identified-normal pair at different rates; global SE(3) motion cannot remove this mismatch.",
        },
        "epistemic_limits": [
            "This is one special Case-3 graph point, not a generic lift theorem.",
            "The point has extra C=E and D=F normal coincidences and three coincident pairs of distinct DAP joint centres.",
            "Instantaneous nullity one does not prove second-order integrability or a finite mechanism.",
            "No collision-free, thickness-aware, CAD, load, or dynamic validation is claimed.",
            "The two Case-3 graph internal modes do not lift at this candidate; other graph configurations remain untested.",
        ],
    }

def main():
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Case-3 exact lift/Jacobian audit failed")

if __name__ == "__main__":
    main()
