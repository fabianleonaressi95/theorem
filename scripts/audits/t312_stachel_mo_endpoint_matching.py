#!/usr/bin/env python3
"""Endpoint matching audit for the Stachel M_O segment under a C3 octahedral symmetry.

The audit compares t -> 0+ with t -> 1- using the fixed coordinate cycle
x -> y -> z -> x. It checks all eight panel poses and twelve DAP frames
under an explicit body permutation. It deliberately does not claim an M_T
pose reconstruction or a closed 20-body cycle.
"""
from __future__ import annotations
import itertools
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct

G = np.array([[0., 0., 1.], [1., 0., 0.], [0., 1., 0.]])

def unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)

def face_key(v):
    return tuple(int(x) for x in v)

def endpoint_poses(t):
    src = reconstruct(t)
    panels = {}
    for raw, data in src["face_geometry"].items():
        face = face_key(json.loads(raw))
        tri = np.asarray(data["vertices"], dtype=float)
        origin = tri.mean(axis=0)
        e1 = unit(tri[1] - tri[0])
        normal = unit(data["outward_normal"])
        e2 = unit(np.cross(normal, e1))
        panels[face] = (origin, np.column_stack((e1, e2, normal)))
    daps = {}
    for joint in src["joints"]:
        i, si, j, sj = (int(x) for x in joint["octahedron_edge"])
        axes = joint["axes"]
        d0 = unit(axes[0]["direction"])
        d1 = unit(axes[1]["direction"])
        c = float(np.clip(d0 @ d1, -1., 1.))
        e2 = unit(d1 - c*d0)
        e3 = unit(np.cross(d0, e2))
        origin = np.asarray(joint["point"], dtype=float)
        daps[(i, j, si, sj)] = (origin, np.column_stack((d0, e2, e3)))
    return panels, daps

def audit(eps=1e-7):
    p0, d0 = endpoint_poses(eps)
    p1, d1 = endpoint_poses(1. - eps)
    panel_origin_errors, panel_frame_errors = [], []
    dap_frame_errors, dap_origin_displacements = [], []
    panel_permutation = {}
    dap_permutation = {}
    for face, (o, R) in p0.items():
        target = (face[2], face[0], face[1])
        panel_permutation[str(face)] = str(target)
        o1, R1 = p1[target]
        panel_origin_errors.append(float(np.linalg.norm(G @ o - o1)))
        panel_frame_errors.append(float(np.linalg.norm(G @ R - R1)))
    for edge, (o, R) in d0.items():
        i, j, si, sj = edge
        if (i, j) == (0, 1):
            target = (1, 2, si, sj)
        elif (i, j) == (0, 2):
            target = (0, 1, sj, si)
        else:
            target = (0, 2, sj, si)
        dap_permutation[str(edge)] = str(target)
        o1, R1 = d1[target]
        dap_origin_displacements.append(float(np.linalg.norm(G @ o - o1)))
        dap_frame_errors.append(float(np.linalg.norm(G @ R - R1)))
    result = {
        "status": "PASS" if (
            max(panel_origin_errors) < 1e-8
            and max(panel_frame_errors) < 1e-6
            and max(dap_frame_errors) < 1e-8
            and max(abs(x - 1.) for x in dap_origin_displacements) < 1e-6
        ) else "FAIL",
        "comparison": {"t_start": eps, "t_end": 1. - eps, "global_rotation": "x->y->z->x"},
        "counts": {"panel_bodies": len(p0), "DAP_bodies": len(d0)},
        "max_panel_origin_error": max(panel_origin_errors),
        "max_panel_frame_error": max(panel_frame_errors),
        "max_DAP_frame_error": max(dap_frame_errors),
        "DAP_origin_displacement_min": min(dap_origin_displacements),
        "DAP_origin_displacement_max": max(dap_origin_displacements),
        "panel_permutation": panel_permutation,
        "DAP_permutation": dap_permutation,
        "interpretation": {
            "panel_poses": "MATCH_AFTER_GLOBAL_C3_ROTATION_AND_PANEL_PERMUTATION",
            "DAP_orientations": "MATCH_AFTER_GLOBAL_C3_ROTATION_AND_DAP_PERMUTATION",
            "DAP_origins": "EACH_TRANSLATED_BY_ONE_UNIT; FULL_20_BODY_POSE_NOT_CLOSED",
            "M_T_splice": "OPEN; M_T must supply a compatible continuation of the DAP origins and all 24 incidences",
        },
        "epistemic_status": "NUMERIC_ENDPOINT_LIMIT_AUDIT; NOT_AN_M_T_POSE_MATCH_OR_GLOBAL_SPIN_HOLONOMY",
    }
    return result

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Stachel M_O endpoint matching audit failed")
