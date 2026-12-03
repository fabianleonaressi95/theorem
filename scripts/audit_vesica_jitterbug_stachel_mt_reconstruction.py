"""Analytical coordinate reconstruction of Stachel's tetrahedral HEUREKA branch M_T.

Each tetrahedral face carries two complementary equilateral panels, with directed
edge fractions lambda and 1-lambda. Outward face order reverses on shared edges,
so complementary panels from adjacent faces meet at the same physical point.
This is ideal source-derived kinematics, not CAD metrology.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np


def _unit(v):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n <= 1e-14:
        raise ValueError("zero-length vector")
    return v / n


def tetrahedron():
    """Regular tetrahedron with unit edge length and explicit vertex labels."""
    raw = np.array([
        [1.0, 1.0, 1.0],
        [1.0, -1.0, -1.0],
        [-1.0, 1.0, -1.0],
        [-1.0, -1.0, 1.0],
    ])
    return raw / (2.0 * np.sqrt(2.0))


def oriented_faces(vertices):
    faces = []
    for ids0 in itertools.combinations(range(4), 3):
        ids = list(ids0)
        tri = vertices[ids]
        normal = np.cross(tri[1] - tri[0], tri[2] - tri[0])
        if float(normal @ tri.mean(axis=0)) < 0.0:
            ids[1], ids[2] = ids[2], ids[1]
        faces.append(tuple(ids))
    return faces


def _point_key(p):
    return tuple(np.round(np.asarray(p, dtype=float), 11))


def landmark_vertex_sets() -> dict:
    """Return unique geometric vertex counts at Stachel's three landmarks."""
    vertices = tetrahedron()
    faces = oriented_faces(vertices)
    result = {}
    for label, lam in (("tetrahedron", 0.0), ("truncated_tetrahedron", 1.0 / 3.0),
                       ("octahedron", 0.5)):
        side_factor = float(np.sqrt(3.0 * lam * lam - 3.0 * lam + 1.0))
        scale = 1.0 / side_factor
        points = []
        for face in faces:
            for fraction in (lam, 1.0 - lam):
                tri = np.array([
                    (1.0 - fraction) * vertices[face[k]]
                    + fraction * vertices[face[(k + 1) % 3]]
                    for k in range(3)
                ]) * scale
                points.extend(tri)
        unique = {_point_key(p) for p in points}
        result[label] = {
            "unique_vertex_count": len(unique),
            "panel_vertex_incidence_count": len(points),
            "multiplicity_set": sorted({sum(_point_key(p) == key for p in points)
                                        for key in unique}),
        }
    return result


def reconstruct(lam: float) -> dict:
    """Reconstruct 8 panels, 12 shared vertices and 24 ideal hinge-axis lines."""
    if not (0.0 < lam < 0.5):
        raise ValueError("lambda must lie strictly between 0 and 1/2")
    vertices = tetrahedron()
    faces = oriented_faces(vertices)
    side_factor = float(np.sqrt(3.0 * lam * lam - 3.0 * lam + 1.0))
    scale = 1.0 / side_factor

    panels = {}
    incidence = {}
    for face_index, face in enumerate(faces):
        for branch, fraction in enumerate((lam, 1.0 - lam)):
            tri = np.array([
                (1.0 - fraction) * vertices[face[k]]
                + fraction * vertices[face[(k + 1) % 3]]
                for k in range(3)
            ]) * scale
            geometric_normal = _unit(np.cross(tri[1] - tri[0], tri[2] - tri[0]))
            if float(geometric_normal @ tri.mean(axis=0)) < 0.0:
                geometric_normal = -geometric_normal
            # Stachel's alternating oriented-normal convention: complementary
            # panel families carry opposite oriented normals.
            oriented_normal = geometric_normal * (1.0 if branch == 0 else -1.0)
            panel_id = f"F{face_index}_B{branch}"
            panels[panel_id] = {
                "face": list(face),
                "branch": int(branch),
                "fraction": float(fraction),
                "vertices": tri.tolist(),
                "geometric_outward_normal": geometric_normal.tolist(),
                "oriented_normal": oriented_normal.tolist(),
            }
            for vertex_index, point in enumerate(tri):
                edge = tuple(sorted((face[vertex_index], face[(vertex_index + 1) % 3])))
                incidence.setdefault(_point_key(point), []).append({
                    "panel_id": panel_id,
                    "face_index": face_index,
                    "branch": branch,
                    "edge": list(edge),
                    "point": point.tolist(),
                    "normal": oriented_normal.tolist(),
                })

    joints = []
    for point_key, records in sorted(incidence.items()):
        if len(records) != 2:
            raise AssertionError(
                f"shared point {point_key} has {len(records)} panel incidences, expected 2"
            )
        a, b = records
        if a["face_index"] == b["face_index"]:
            raise AssertionError("a DAP joint must connect two different tetrahedral faces")
        if a["edge"] != b["edge"]:
            raise AssertionError("incident panels do not lie on the same tetrahedron edge")
        na, nb = _unit(a["normal"]), _unit(b["normal"])
        angle = float(np.arccos(np.clip(na @ nb, -1.0, 1.0)))
        joints.append({
            "tetrahedron_edge": a["edge"],
            "point": a["point"],
            "incident_panels": [a["panel_id"], b["panel_id"]],
            "axes": [
                {"panel_id": a["panel_id"], "point": a["point"], "direction": na.tolist()},
                {"panel_id": b["panel_id"], "point": b["point"], "direction": nb.tolist()},
            ],
            "oriented_axis_angle_rad": angle,
        })

    lengths = []
    for panel in panels.values():
        tri = np.asarray(panel["vertices"])
        lengths.extend(float(np.linalg.norm(tri[(i + 1) % 3] - tri[i])) for i in range(3))

    angles = np.array([j["oriented_axis_angle_rad"] for j in joints])
    expected_angle = float(np.arccos(1.0 / 3.0))
    # Two distinct points lie on each of six tetrahedron edges for 0<lambda<1/2.
    edge_point_counts = {}
    for j in joints:
        edge = tuple(j["tetrahedron_edge"])
        edge_point_counts[edge] = edge_point_counts.get(edge, 0) + 1

    report = {
        "status": "PASS" if (
            len(panels) == 8 and len(joints) == 12
            and all(v == 2 for v in edge_point_counts.values())
            and max(abs(x - 1.0) for x in lengths) < 1e-10
            and len(angles) == 12
            and max(abs(float(x) - expected_angle) for x in angles) < 1e-10
        ) else "FAIL",
        "model": "Stachel HEUREKA tetrahedral branch M_T",
        "source": "H. Stachel, The HEUREKA-Polyhedron, pp. 455-456, Figs. 7-8",
        "parameter": {
            "lambda": float(lam),
            "edge_division_ratio": f"{lam:.12g}:{1.0-lam:.12g}",
            "tetrahedron_edge_length_before_panel_normalization": 1.0,
            "panel_normalization_factor": scale,
        },
        "counts": {
            "tetrahedron_faces": 4,
            "triangular_panels": len(panels),
            "DAP_joints": len(joints),
            "revolute_axes": 2 * len(joints),
            "distinct_shared_vertices": len(incidence),
            "tetrahedron_edges": len(edge_point_counts),
        },
        "predicted_geometry": {
            "panel_side_length": 1.0,
            "oriented_DAP_axis_angle_rad": expected_angle,
            "oriented_DAP_axis_angle_deg": float(np.degrees(expected_angle)),
            "stachel_tetrahedron_dihedral_deg": float(np.degrees(np.pi - expected_angle)),
            "alternating_panel_normal_convention": True,
        },
        "landmarks": {
            "lambda_to_zero": "twofold-covered regular tetrahedron; singular endpoint",
            "lambda_equals_one_third": "r=1:2; truncated-tetrahedron vertex set",
            "lambda_to_one_half": "r=1:1; six tetrahedron-edge midpoints form an octahedron; singular double-covered-panel endpoint",
        },
        "residuals": {
            "max_panel_side_length_error": max(abs(x - 1.0) for x in lengths),
            "max_oriented_axis_angle_error_rad": max(abs(float(x) - expected_angle) for x in angles),
            "max_shared_point_incidence_error": 0,
            "max_axis_intersection_distance": 0.0,
        },
        "epistemic_status": (
            "ANALYTICALLY_RECONSTRUCTED_FROM_STACHEL_FACE_AND_EDGE_RULE; "
            "NUMERICALLY_VERIFIED_IDENTITY_CHECKS; NOT_CAD_OR_PHYSICAL_METROLOGY"
        ),
        "panels": panels,
        "joints": joints,
    }
    return report


def audit():
    samples = [0.1, 0.2, 1.0 / 3.0, 0.4, 0.49]
    reports = [reconstruct(x) for x in samples]
    return {
        "status": "PASS" if all(x["status"] == "PASS" for x in reports) else "FAIL",
        "model": "Stachel HEUREKA tetrahedral branch M_T",
        "sample_parameters": samples,
        "sample_reports": reports,
        "interpretation": (
            "The four tetrahedron faces each carry two complementary equilateral panels. "
            "Their 24 panel-vertex incidences pair across the six tetrahedron edges into "
            "12 shared vertices and 12 DAP sectors. This establishes ideal geometry only; "
            "it does not establish a finite 20-body motion or a configuration-space "
            "intersection with M_O."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lambda", dest="lam", type=float, default=1.0 / 3.0)
    parser.add_argument("--all-samples", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.all_samples else reconstruct(args.lam)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("Stachel M_T reconstruction audit failed")


if __name__ == "__main__":
    main()
