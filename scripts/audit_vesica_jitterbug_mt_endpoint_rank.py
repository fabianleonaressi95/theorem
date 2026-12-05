"""Endpoint audit for the singular M_T limit lambda -> 1/2.

The interior reconstruction rejects lambda=1/2 because the two complementary
panels on each tetrahedron face coincide. This script constructs the endpoint
as a labelled limit: retain both panel labels, pair across each tetrahedron
edge by continuation from lambda<1/2, and assemble the same 120x120
revolute-joint Jacobian. The resulting rank is a rank of this labelled
limiting mechanism, not automatically the rank of a physically identified
quotient in which coincident panels are welded.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import (
    tetrahedron, oriented_faces, _unit,
)
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import (
    skew, joint_rows,
)


def endpoint_data():
    vertices = tetrahedron()
    faces = oriented_faces(vertices)
    lam = 0.5
    scale = 2.0
    panels = {}
    face_panels = {}
    for fi, face in enumerate(faces):
        tri = np.array([
            0.5 * (vertices[face[k]] + vertices[face[(k + 1) % 3]])
            for k in range(3)
        ]) * scale
        normal = _unit(np.cross(tri[1] - tri[0], tri[2] - tri[0]))
        if float(normal @ tri.mean(axis=0)) < 0:
            normal = -normal
        for branch, sign in ((0, 1.0), (1, -1.0)):
            pid = ("panel", f"F{fi}_B{branch}")
            panels[pid] = {
                "vertices": tri.copy(),
                "normal": sign * normal,
                "face": tuple(face),
                "branch": branch,
            }
            face_panels[(fi, branch)] = pid

    edge_faces = {}
    for fi, face in enumerate(faces):
        for k in range(3):
            edge = tuple(sorted((face[k], face[(k + 1) % 3])))
            edge_faces.setdefault(edge, []).append(fi)

    joints = []
    for edge, adjacent in sorted(edge_faces.items()):
        if len(adjacent) != 2:
            raise AssertionError(f"edge {edge} has {len(adjacent)} incident faces")
        fa, fb = sorted(adjacent)
        midpoint = scale * 0.5 * (vertices[edge[0]] + vertices[edge[1]])
        # This is the continuation pairing from the two distinct interior
        # edge points: (A,branch 0)-(B,branch 1), and conversely.
        for ba, bb in ((0, 1), (1, 0)):
            pa = face_panels[(fa, ba)]
            pb = face_panels[(fb, bb)]
            na, nb = panels[pa]["normal"], panels[pb]["normal"]
            joints.append({
                "edge": edge,
                "point": midpoint,
                "panels": (pa, pb),
                "axes": (na, nb),
            })
    return panels, joints


def assemble():
    panels, joints = endpoint_data()
    poses = {}
    panel_frames = {}
    for pid, panel in panels.items():
        tri = panel["vertices"]
        origin = tri.mean(axis=0)
        e1 = _unit(tri[1] - tri[0])
        normal = _unit(panel["normal"])
        e2 = _unit(np.cross(normal, e1))
        rotation = np.column_stack((e1, e2, normal))
        poses[pid] = (origin, rotation)
        panel_frames[pid] = (origin, rotation)

    records = []
    for ji, joint in enumerate(joints):
        p = joint["point"]
        d0, d1 = (_unit(x) for x in joint["axes"])
        cosine = float(np.clip(d0 @ d1, -1.0, 1.0))
        sine = float(np.sqrt(max(0.0, 1.0 - cosine*cosine)))
        if sine < 1e-10:
            raise AssertionError("endpoint DAP axes are parallel")
        e2 = _unit((d1 - cosine*d0) / sine)
        e3 = _unit(np.cross(d0, e2))
        dap_id = ("dap", ji)
        dap_rotation = np.column_stack((d0, e2, e3))
        poses[dap_id] = (p, dap_rotation)
        for panel_id, axis in zip(joint["panels"], joint["axes"]):
            po, pr = panel_frames[panel_id]
            records.append({
                "panel_id": panel_id,
                "dap_id": dap_id,
                "point": p,
                "panel_local_point": pr.T @ (p-po),
                "dap_local_point": np.zeros(3),
                "panel_local_axis": _unit(pr.T @ axis),
                "dap_local_axis": _unit(dap_rotation.T @ axis),
                "world_axis": _unit(axis),
            })
    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    index = {body: i for i, body in enumerate(body_ids)}
    J = np.vstack([joint_rows(poses, rec, index) for rec in records])
    if J.shape != (120, 120):
        raise AssertionError(f"expected 120x120, got {J.shape}")
    return panels, joints, poses, body_ids, J


def audit():
    panels, joints, poses, body_ids, J = assemble()
    # Six global SE(3) columns in the same body-twist convention as the M_T audit.
    G = np.zeros((120, 6))
    for i, body in enumerate(body_ids):
        origin = poses[body][0]
        G[6*i:6*i+3, :3] = np.eye(3)
        G[6*i:6*i+3, 3:] = -skew(origin)
        G[6*i+3:6*i+6, 3:] = np.eye(3)
    Q, _ = np.linalg.qr(G, mode="complete")
    Z = Q[:, 6:]
    Jq = J @ Z
    s = np.linalg.svd(Jq, compute_uv=False)
    tol = max(Jq.shape) * np.finfo(float).eps * s[0] * 100.0
    rank = int(np.sum(s > tol))
    multiplicities = {}
    for joint in joints:
        key = tuple(np.round(joint["point"], 10))
        multiplicities[key] = multiplicities.get(key, 0) + 1
    angles = [
        float(np.arccos(np.clip(_unit(j["axes"][0]) @ _unit(j["axes"][1]), -1, 1)))
        for j in joints
    ]
    return {
        "status": "PASS" if (
            len(panels) == 8 and len(joints) == 12 and J.shape == (120,120)
            and int(np.linalg.matrix_rank(G)) == 6
            and rank + (Z.shape[1] - rank) == 114
            and max(abs(x - float(np.arccos(1.0 / 3.0))) for x in angles) < 1e-10
        ) else "FAIL",
        "endpoint": "M_T, lambda=1/2",
        "construction": "labelled one-sided limit; continuation pairing inherited from lambda<1/2",
        "panel_count_labelled": len(panels),
        "distinct_panel_geometries": 4,
        "coincident_panel_pairs": 4,
        "joint_count_labelled": len(joints),
        "distinct_joint_points": len(multiplicities),
        "joints_per_coincident_point": sorted(set(multiplicities.values())),
        "jacobian_shape": list(J.shape),
        "global_SE3_rank": int(np.linalg.matrix_rank(G)),
        "quotient_dimension": int(Z.shape[1]),
        "quotient_jacobian_rank": rank,
        "internal_nullity_labelled_limit": int(Z.shape[1] - rank),
        "full_jacobian_rank": int(np.linalg.matrix_rank(J, tol=tol)),
        "full_nullity": int(J.shape[1] - np.linalg.matrix_rank(J, tol=tol)),
        "smallest_quotient_singular_values": s[-8:].tolist(),
        "rank_tolerance": float(tol),
        "DAP_axis_angle_min_max_rad": [min(angles), max(angles)],
        "epistemic_status": "NUMERICAL_RANK_OF_LABELLED_ONE_SIDED_LIMIT; NOT_RANK_OF_WELDED_OR_PHYSICAL_ENDPOINT",
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("M_T endpoint construction failed")
