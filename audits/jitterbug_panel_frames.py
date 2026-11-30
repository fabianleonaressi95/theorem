"""Frame-field reconstruction for all eight rigid panels of the standard Jitterbug.

This module adds a reproducible panel-level geometric layer to the verified
12-joint/24-strut Jitterbug path. It does NOT identify planar Vesica phases with
the eight panels, nor does it embed the 64-TG complex into the mechanism.
"""
from __future__ import annotations

import json
from itertools import product
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_gray_kinematics import (
    cuboctahedron, edge_list, rigid_triangles, tetrahedral_group,
    orbit_data, jitterbug_path, configs,
)


def panel_frame(points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (centroid, SO(3) frame) from an ordered nondegenerate triangle.

    The first axis follows vertex 0 -> vertex 1; the third follows the ordered
    triangle normal. The second axis completes a right-handed orthonormal frame.
    """
    P = np.asarray(points, dtype=float)
    if P.shape != (3, 3):
        raise ValueError("panel points must have shape (3, 3)")
    e1 = P[1] - P[0]
    n_raw = np.cross(e1, P[2] - P[0])
    n1 = float(np.linalg.norm(e1))
    nn = float(np.linalg.norm(n_raw))
    if n1 <= 1e-14 or nn <= 1e-14:
        raise ValueError("degenerate triangular panel")
    x = e1 / n1
    z = n_raw / nn
    y = np.cross(z, x)
    R = np.column_stack((x, y, z))
    return P.mean(axis=0), R


def panel_incidence() -> dict:
    """Canonical sign-triple panel labels and their three Jitterbug vertex IDs."""
    V = cuboctahedron()
    tris = rigid_triangles(V)
    labels = [tuple(int(s) for s in eps)
              for eps in product((1, -1), repeat=3)]
    mapping = {eps: tuple(int(i) for i in tris[eps]) for eps in labels}
    vertex_panels = {i: tuple(eps for eps in labels if i in mapping[eps])
                     for i in range(len(V))}
    return {
        "panel_labels": labels,
        "panel_vertices": mapping,
        "vertex_panels": vertex_panels,
        "n_vertices": int(len(V)),
        "n_panels": int(len(mapping)),
        "panel_vertex_incidences": int(sum(len(v) for v in mapping.values())),
    }


def build_panel_frame_field(ds: float = 0.02) -> dict:
    """Continue the Gray constraint path and extract all eight panel frames."""
    if not (0.0 < ds <= 0.05):
        raise ValueError("ds must lie in (0, 0.05]")
    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A, Qs, ds=ds)
    W = configs(path, A)
    labels = [tuple(int(s) for s in eps)
              for eps in product((1, -1), repeat=3)]
    tris = rigid_triangles(V0)

    centroids = np.empty((len(W), 8, 3), dtype=float)
    rotations = np.empty((len(W), 8, 3, 3), dtype=float)
    for k, frame in enumerate(W):
        for j, eps in enumerate(labels):
            ids = tris[eps]
            centroids[k, j], rotations[k, j] = panel_frame(frame[ids])

    increments = np.einsum("...ij,...kj->...ik",
                           rotations[1:], rotations[:-1])
    relative = np.einsum("...ij,...kj->...ik",
                         rotations, rotations[0:1])
    return {
        "path": path,
        "vertices": W,
        "labels": labels,
        "triangles": tris,
        "centroids": centroids,
        "rotations": rotations,
        "relative_rotations": relative,
        "increments": increments,
    }


def audit_panel_frame_field(ds: float = 0.02) -> dict:
    data = build_panel_frame_field(ds=ds)
    V0 = cuboctahedron()
    rods = edge_list(V0)
    W = data["vertices"]
    R = data["rotations"]
    labels = data["labels"]
    tris = data["triangles"]

    orth = []
    det = []
    rigidity = []
    for k in range(len(W)):
        for j, eps in enumerate(labels):
            Q = R[k, j]
            orth.append(float(np.linalg.norm(Q.T @ Q - np.eye(3))))
            det.append(float(np.linalg.det(Q) - 1.0))
            P = W[k, list(tris[eps])]
            d = [np.linalg.norm(P[a] - P[b])
                 for a, b in ((0, 1), (1, 2), (2, 0))]
            rigidity.extend(abs(float(x) - 1.0) for x in d)

    incidence = panel_incidence()
    vertex_multiplicities = [len(v) for v in incidence["vertex_panels"].values()]
    frame_steps = np.linalg.norm(np.diff(data["centroids"], axis=0), axis=-1)
    angle_steps = []
    for Q in data["increments"].reshape(-1, 3, 3):
        c = np.clip((np.trace(Q) - 1.0) / 2.0, -1.0, 1.0)
        angle_steps.append(float(np.arccos(c)))

    return {
        "status": "JITTERBUG_EIGHT_PANEL_FRAME_FIELD_AUDIT",
        "classification": {
            "panel_incidence": "exact finite combinatorial definition",
            "panel_frames": "numerically reconstructed from the constraint path",
            "Vesica_to_panel_phase_map": "OPEN; no 6-to-8 bijection assumed",
            "64TG_to_Jitterbug_immersion": "OPEN; not implemented here",
        },
        "counts": {
            "vertices": incidence["n_vertices"],
            "struts": len(rods),
            "panels": incidence["n_panels"],
            "panel_vertex_incidences": incidence["panel_vertex_incidences"],
            "path_steps": int(len(W)),
        },
        "residuals": {
            "max_panel_orthogonality": max(orth),
            "max_panel_determinant_error": max(abs(x) for x in det),
            "max_panel_edge_length_error": max(rigidity),
        },
        "continuation": {
            "max_centroid_step": float(frame_steps.max()),
            "max_panel_rotation_step_rad": max(angle_steps, default=0.0),
            "path_parameter": "pseudo-arclength; not physical time",
        },
        "vertex_panel_multiplicities": vertex_multiplicities,
        "panel_labels": [list(eps) for eps in labels],
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit_panel_frame_field(ds=args.ds)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    r = report["residuals"]
    if max(r.values()) > 1e-8:
        raise SystemExit("Jitterbug panel-frame audit failed")


if __name__ == "__main__":
    main()
