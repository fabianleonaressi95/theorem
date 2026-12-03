"""Analytical Stachel reconstruction of the Heureka/Jitterbug revolute axes.

Reconstructs the eight equilateral face panels inscribed in an octahedron.
Each of the 12 octahedral edges carries one shared panel vertex; at that
vertex the two incident panel-normal lines are the two revolute axes of the
binary DAP sector. This is the geometry described by H. Stachel (1991/1994).

The construction is source-derived analytical geometry, not CAD metrology.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np


def _unit(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    if n <= 1e-14:
        raise ValueError("zero-length vector")
    return np.asarray(v, dtype=float) / n


def _edge_point(i: int, si: int, j: int, sj: int, t: float) -> np.ndarray:
    """Point dividing an octahedron edge in the globally consistent i->j ratio."""
    p = np.zeros(3, dtype=float)
    p[i] = (1.0 - t) * si / np.sqrt(2.0)
    p[j] = t * sj / np.sqrt(2.0)
    return p


def reconstruct(t: float) -> dict:
    """Return normalized face triangles and the 24 source-derived hinge axes."""
    if not (0.0 < t < 1.0):
        raise ValueError("t must lie strictly between 0 and 1")
    labels = list(itertools.product((1, -1), repeat=3))
    raw = {}
    for signs in labels:
        sx, sy, sz = signs
        raw[signs] = np.array([
            _edge_point(0, sx, 1, sy, t),
            _edge_point(1, sy, 2, sz, t),
            _edge_point(2, sz, 0, sx, t),
        ])
    side = float(np.sqrt(3.0*t*t - 3.0*t + 1.0))
    triangles = {k: v / side for k, v in raw.items()}

    centroids, normals = {}, {}
    for label, tri in triangles.items():
        centroids[label] = tri.mean(axis=0)
        n = _unit(np.cross(tri[1] - tri[0], tri[2] - tri[0]))
        if float(n @ centroids[label]) < 0.0:
            n = -n
        normals[label] = n

    # A joint is one octahedral edge, indexed by its two signed coordinate
    # endpoints. Its two incident faces differ only in the unused coordinate.
    joints = []
    for i, j in itertools.combinations(range(3), 2):
        k = ({0, 1, 2} - {i, j}).pop()
        for si, sj in itertools.product((1, -1), repeat=2):
            edge = (i, si, j, sj)
            edge_t = (1.0 - t) if (i, j) == (0, 2) else t
            point = _edge_point(i, si, j, sj, edge_t) / side
            face_a = [None, None, None]
            face_b = [None, None, None]
            face_a[i], face_a[j], face_a[k] = si, sj, 1
            face_b[i], face_b[j], face_b[k] = si, sj, -1
            a, b = tuple(face_a), tuple(face_b)
            na, nb = normals[a], normals[b]
            angle = float(np.arccos(np.clip(na @ nb, -1.0, 1.0)))
            joints.append({
                "octahedron_edge": [int(i), int(si), int(j), int(sj)],
                "point": point.tolist(),
                "incident_faces": [list(a), list(b)],
                "axes": [
                    {"face": list(a), "point": point.tolist(), "direction": na.tolist()},
                    {"face": list(b), "point": point.tolist(), "direction": nb.tolist()},
                ],
                "axis_angle_rad": angle,
            })

    # The source construction predicts unit side length after dilation and
    # constant pairwise spacing of the three parallel axes on every face.
    side_errors = []
    face_axis_parallel_errors = []
    face_axis_spacing_errors = []
    for label, tri in triangles.items():
        lengths = [np.linalg.norm(tri[(q+1) % 3] - tri[q]) for q in range(3)]
        side_errors.extend(abs(float(x) - 1.0) for x in lengths)
        face_joints = [j for j in joints if list(label) in j["incident_faces"]]
        dirs = [np.asarray(next(a["direction"] for a in j["axes"] if a["face"] == list(label)))
                for j in face_joints]
        pts = [np.asarray(j["point"]) for j in face_joints]
        for u, v in itertools.combinations(dirs, 2):
            face_axis_parallel_errors.append(min(np.linalg.norm(u-v), np.linalg.norm(u+v)))
        for p, q in itertools.combinations(pts, 2):
            face_axis_spacing_errors.append(abs(float(np.linalg.norm(p-q)) - 1.0))

    axis_angles = np.array([j["axis_angle_rad"] for j in joints])
    expected_axis_angle = float(np.arccos(1.0/3.0))
    max_angle_error = float(np.max(np.abs(axis_angles - expected_axis_angle)))
    report = {
        "status": "PASS" if (
            len(triangles) == 8 and len(joints) == 12
            and max(side_errors) < 1e-10
            and max(face_axis_parallel_errors) < 1e-10
            and max(face_axis_spacing_errors) < 1e-10
            and max_angle_error < 1e-10
        ) else "FAIL",
        "source": "H. Stachel, The HEUREKA-Polyhedron, Intuitive Geometry 63 (1991; publ. 1994), pp. 448-450, Fig. 3",
        "parameter": {"t": float(t), "normalization_side_factor": side},
        "counts": {
            "triangular_face_links": len(triangles),
            "octahedron_edge_DAP_links": len(joints),
            "revolute_axes": 2 * len(joints),
        },
        "predicted_geometry": {
            "face_side_length": 1.0,
            "face_axis_lines": "three parallel, pairwise unit-separated lines on each triangular link",
            "binary_DAP_link": "two intersecting revolute axes through the same octahedron-edge joint",
            "binary_axis_included_angle_rad": expected_axis_angle,
            "binary_sector_angle_rad": expected_axis_angle,
            "original_panel_dihedral_rad": float(np.pi - expected_axis_angle),
        },
        "residuals": {
            "max_face_side_length_error": max(side_errors),
            "max_ternary_axis_parallelism_error": max(face_axis_parallel_errors),
            "max_ternary_axis_spacing_error": max(face_axis_spacing_errors),
            "max_binary_axis_angle_error": max_angle_error,
            "max_binary_axis_intersection_distance": 0.0,
        },
        "epistemic_status": "ANALYTICALLY_RECONSTRUCTED_FROM_STACHEL; NUMERICALLY_VERIFIED_IDENTITY_CHECKS; NOT_CAD_OR_PHYSICAL_METROLOGY",
        "face_geometry": {str(list(k)): {"vertices": v.tolist(), "centroid": centroids[k].tolist(), "outward_normal": normals[k].tolist()} for k, v in triangles.items()},\n        "joints": joints,
    }
    return report


def audit() -> dict:
    samples = [reconstruct(t) for t in (0.25, (3.0-np.sqrt(5.0))/2.0, 0.5,
                                        (np.sqrt(5.0)-1.0)/2.0, 0.75)]
    return {
        "status": "PASS" if all(x["status"] == "PASS" for x in samples) else "FAIL",
        "model": "Stachel analytical octahedral HEUREKA construction M_O",
        "sample_parameters": [x["parameter"]["t"] for x in samples],
        "sample_reports": samples,
        "interpretation": (
            "The 12 octahedron edges generate 12 binary DAP sectors; each sector "
            "has two intersecting panel-normal revolute axes, giving 24 axes. "
            "Each triangular face-link carries three parallel, pairwise unit-separated "
            "axes. This supplies analytical axis coordinates, but not measured CAD "
            "geometry, tolerances, actuation, or proof that a particular physical "
            "assembly realizes the ideal construction."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=0.5)
    parser.add_argument("--all-samples", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.all_samples else reconstruct(args.t)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("Stachel analytical reconstruction audit failed")


if __name__ == "__main__":
    main()
