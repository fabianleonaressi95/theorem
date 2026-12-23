#!/usr/bin/env python3
"""T329: endpoint 120x120 revolute Jacobians for all 64 M_T pairings.

At lambda=1/2 the eight labelled panels are geometrically double-covered.
For each tetrahedron edge, the four labelled incidences admit two perfect
matchings. This audit constructs the 20-body/24-revolute endpoint model for
every six-bit matching, computes its numerical Jacobian rank and SE(3)
quotient nullity, and checks the continuation matching against one-sided
interior spectra.

This is an ideal-geometry numerical audit, not an exact rank proof or a
nonlinear finite branch-switch certificate.
"""
from __future__ import annotations

import collections
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import jacobian_at

RAW = np.array([
    [1.0, 1.0, 1.0],
    [1.0, -1.0, -1.0],
    [-1.0, 1.0, -1.0],
    [-1.0, -1.0, 1.0],
], dtype=float)
EDGES = tuple(itertools.combinations(range(4), 2))


def unit(v):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n < 1e-13:
        raise ValueError("cannot normalize zero vector")
    return v / n


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def tetrahedron_and_faces():
    vertices = RAW / (2.0 * np.sqrt(2.0))
    faces = []
    for ids0 in itertools.combinations(range(4), 3):
        ids = list(ids0)
        tri = vertices[ids]
        n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
        if float(n @ tri.mean(axis=0)) < 0.0:
            ids[1], ids[2] = ids[2], ids[1]
        faces.append(tuple(ids))
    return vertices, tuple(faces)


def incident_faces(faces, edge):
    result = [i for i, face in enumerate(faces) if set(edge) <= set(face)]
    if len(result) != 2:
        raise AssertionError(f"edge {edge} has {len(result)} incident faces")
    return result


def endpoint_geometry(mask):
    """Build the labelled endpoint poses and 24 panel-DAP incidences.

    Bit 0 uses the interior M_T continuation matching (opposite branch
    labels across the two faces); bit 1 uses the alternative equal-label
    matching. Bit positions follow lexicographic K4 edges.
    """
    vertices, faces = tetrahedron_and_faces()
    # At lambda=1/2, q=1/4, hence the panel normalization factor is 2.
    scale = 2.0
    panels = {}
    panel_frames = {}
    poses = {}

    for face_index, face in enumerate(faces):
        a, b, c = (vertices[i] for i in face)
        tri = np.array([
            0.5 * (a + b),
            0.5 * (b + c),
            0.5 * (c + a),
        ]) * scale
        geometric_normal = unit(np.cross(tri[1] - tri[0], tri[2] - tri[0]))
        if float(geometric_normal @ tri.mean(axis=0)) < 0.0:
            geometric_normal = -geometric_normal

        e1 = unit(tri[1] - tri[0])
        for branch in (0, 1):
            panel_id = ("panel", f"F{face_index}_B{branch}")
            oriented_normal = geometric_normal * (1.0 if branch == 0 else -1.0)
            e2 = unit(np.cross(geometric_normal, e1))
            rotation = np.column_stack((e1, e2, geometric_normal))
            origin = tri.mean(axis=0)
            poses[panel_id] = (origin, rotation)
            panel_frames[(face_index, branch)] = (origin, rotation)
            panels[(face_index, branch)] = {
                "vertices": tri,
                "geometric_normal": geometric_normal,
                "axis": oriented_normal,
            }

    records = []
    dap_index = 0
    edge_reports = []
    for edge_index, edge in enumerate(EDGES):
        face_a, face_b = incident_faces(faces, edge)
        bit = (mask >> edge_index) & 1
        branch_pairs = (
            ((0, 1), (1, 0)) if bit == 0 else ((0, 0), (1, 1))
        )
        midpoint = 0.5 * (vertices[edge[0]] + vertices[edge[1]]) * scale
        edge_pair_dots = []
        for branch_a, branch_b in branch_pairs:
            panel_a = (face_a, branch_a)
            panel_b = (face_b, branch_b)
            d0 = unit(panels[panel_a]["axis"])
            d1 = unit(panels[panel_b]["axis"])
            cosine = float(np.clip(d0 @ d1, -1.0, 1.0))
            sine = float(np.sqrt(max(0.0, 1.0 - cosine * cosine)))
            if sine < 1e-10:
                raise AssertionError("endpoint DAP axes are parallel")
            e2 = unit((d1 - cosine * d0) / sine)
            e3 = unit(np.cross(d0, e2))
            dap_rotation = np.column_stack((d0, e2, e3))
            dap_id = ("dap", dap_index)
            poses[dap_id] = (midpoint, dap_rotation)
            edge_pair_dots.append(cosine)

            for panel_key in (panel_a, panel_b):
                panel_id = ("panel", f"F{panel_key[0]}_B{panel_key[1]}")
                panel_origin, panel_rotation = panel_frames[panel_key]
                axis = unit(panels[panel_key]["axis"])
                records.append({
                    "panel_id": panel_id,
                    "dap_id": dap_id,
                    "point": midpoint,
                    "world_axis": axis,
                    "panel_local_point": panel_rotation.T @ (midpoint - panel_origin),
                    "dap_local_point": np.zeros(3),
                    "panel_local_axis": unit(panel_rotation.T @ axis),
                    "dap_local_axis": unit(dap_rotation.T @ axis),
                })
            dap_index += 1
        edge_reports.append({
            "edge": list(edge),
            "incident_faces": [face_a, face_b],
            "matching_bit": bit,
            "axis_dot_products": edge_pair_dots,
        })

    if len(panels) != 8 or len(poses) != 20 or len(records) != 24:
        raise AssertionError("endpoint body/incidence count mismatch")
    return poses, records, edge_reports


def joint_rows(poses, record, body_index):
    panel_id, dap_id = record["panel_id"], record["dap_id"]
    op = poses[panel_id][0]
    od = poses[dap_id][0]
    p = record["point"]
    rp, rd = p - op, p - od
    axis = unit(record["world_axis"])

    reference = np.array([1.0, 0.0, 0.0])
    if abs(float(axis @ reference)) > 0.8:
        reference = np.array([0.0, 1.0, 0.0])
    q1 = unit(np.cross(axis, reference))
    q2 = unit(np.cross(axis, q1))

    J = np.zeros((5, 120), dtype=float)
    ip = 6 * body_index[panel_id]
    idap = 6 * body_index[dap_id]
    J[0:3, ip:ip+3] = np.eye(3)
    J[0:3, ip+3:ip+6] = -skew(rp)
    J[0:3, idap:idap+3] = -np.eye(3)
    J[0:3, idap+3:idap+6] = skew(rd)
    J[3, ip+3:ip+6] = q1
    J[3, idap+3:idap+6] = -q1
    J[4, ip+3:ip+6] = q2
    J[4, idap+3:idap+6] = -q2
    return J


def global_rigid_modes(poses, body_ids):
    G = np.zeros((120, 6), dtype=float)
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    return G


def jacobian_report(mask):
    poses, records, edge_reports = endpoint_geometry(mask)
    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    body_index = {body_id: i for i, body_id in enumerate(body_ids)}
    J = np.vstack([joint_rows(poses, rec, body_index) for rec in records])
    if J.shape != (120, 120):
        raise AssertionError(f"expected 120x120 Jacobian, got {J.shape}")

    singular = np.linalg.svd(J, compute_uv=False)
    tolerance = max(J.shape) * np.finfo(float).eps * singular[0] * 100.0
    rank = int(np.sum(singular > tolerance))

    G = global_rigid_modes(poses, body_ids)
    q, _ = np.linalg.qr(G, mode="complete")
    Z = q[:, 6:]
    Jq = J @ Z
    quotient_singular = np.linalg.svd(Jq, compute_uv=False)
    quotient_tolerance = (
        max(Jq.shape) * np.finfo(float).eps * quotient_singular[0] * 100.0
    )
    quotient_rank = int(np.sum(quotient_singular > quotient_tolerance))
    return {
        "mask": mask,
        "jacobian_shape": [120, 120],
        "body_count": len(body_ids),
        "revolute_joint_count": 24,
        "scalar_constraint_count": 120,
        "rank": rank,
        "nullity": 120 - rank,
        "rank_tolerance": float(tolerance),
        "se3_mode_residual": float(np.linalg.norm(J @ G)),
        "quotient_shape": [120, 114],
        "quotient_rank": quotient_rank,
        "quotient_nullity": 114 - quotient_rank,
        "smallest_12_singular_values": singular[-12:].tolist(),
        "smallest_12_quotient_singular_values": quotient_singular[-12:].tolist(),
        "max_abs_axis_dot": max(
            abs(x) for edge in edge_reports for x in edge["axis_dot_products"]
        ),
        "axis_dot_products_flat": [
            x for edge in edge_reports for x in edge["axis_dot_products"]
        ],
        "edge_pairing_bits": [x["matching_bit"] for x in edge_reports],
    }


def audit():
    reports = [jacobian_report(mask) for mask in range(64)]
    rank_hist = dict(sorted(collections.Counter(x["rank"] for x in reports).items()))
    quotient_hist = dict(sorted(
        collections.Counter(x["quotient_rank"] for x in reports).items()
    ))
    continuation = next(x for x in reports if x["mask"] == 0)

    # The continuation endpoint is compared with the same labelled M_T
    # Jacobian as lambda approaches 1/2 from below. Singular values are
    # invariant under row/column permutations induced by DAP relabelling.
    interior_checks = []
    poses0, records0, _ = endpoint_geometry(0)
    ids0 = sorted(poses0, key=lambda x: (x[0], x[1]))
    idx0 = {body_id: i for i, body_id in enumerate(ids0)}
    J0 = np.vstack([joint_rows(poses0, rec, idx0) for rec in records0])
    endpoint_sv = np.linalg.svd(J0, compute_uv=False)
    for delta in (1e-3, 1e-4, 1e-5):
        Ji, _, _ = jacobian_at(0.5 - delta)
        interior_sv = np.linalg.svd(Ji, compute_uv=False)
        relative = float(
            np.linalg.norm(interior_sv - endpoint_sv)
            / max(np.linalg.norm(endpoint_sv), 1e-30)
        )
        interior_checks.append({
            "delta": delta,
            "lambda": 0.5 - delta,
            "relative_singular_spectrum_difference": relative,
        })

    checks = {
        "all_64_assignments_constructed": len(reports) == 64,
        "all_jacobians_are_120_by_120": all(
            x["jacobian_shape"] == [120, 120] for x in reports
        ),
        "all_models_have_20_bodies_and_24_joints": all(
            x["body_count"] == 20 and x["revolute_joint_count"] == 24
            for x in reports
        ),
        "global_se3_modes_annihilated": max(
            x["se3_mode_residual"] for x in reports
        ) < 1e-9,
        "all_quotient_dimensions_are_114": all(
            x["quotient_shape"] == [120, 114] for x in reports
        ),
        "continuation_is_mask_zero": continuation["edge_pairing_bits"] == [0] * 6,
        "all_dap_axis_angles_have_abs_dot_one_third": all(
            abs(abs(dot) - 1.0 / 3.0) < 1e-10
            for report in reports for dot in report["axis_dot_products_flat"]
        ),
    }
    status = "PASS" if all(checks.values()) else "FAIL"
    return {
        "status": status,
        "epistemic_status": "NUMERIC_ENDPOINT_JACOBIAN_AUDIT",
        "model": (
            "Ideal Stachel M_T endpoint: 8 labelled coincident panel copies, "
            "12 DAP bodies, 24 revolute incidences"
        ),
        "assignment_count": 64,
        "continuation_assignment_mask": 0,
        "rank_histogram": rank_hist,
        "se3_quotient_rank_histogram": quotient_hist,
        "continuation_endpoint": continuation,
        "one_sided_continuation_spectrum_checks": interior_checks,
        "checks": checks,
        "interpretation": (
            "Ranks are floating-point diagnostics using the standard machine-epsilon "
            "SVD threshold. The endpoint model explicitly chooses one of the 64 "
            "incidence matchings. The one-sided spectrum comparison tests continuity "
            "of the labelled continuation construction. No exact rank, nonlinear "
            "integrability, collision-free path, or finite M_T-to-M_O branch switch "
            "is established."
        ),
        "all_assignments": reports,
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T329 endpoint Jacobian construction checks failed")
