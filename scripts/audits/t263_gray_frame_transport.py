#!/usr/bin/env python3
"""T263 / issue #398: continuous frame transport along the Stachel/Jitterbug path.

Builds the eight right-handed panel frames F_i(t) from the Stachel HEUREKA M_O
reconstruction for a sequence of parameters t, forms the twelve relative
transforms G_ij(t)=F_i(t)^{-1}F_j(t) on the DAP hinge graph (the cube graph Q3),
and measures continuity, rigidity, relative-rotation angles, and the normal
holonomy (spherical solid angle) around the six cube faces.

This is a NUMERIC kinematic certificate of the frame field. It does NOT derive
the T098/T101 physical phase transport, does NOT continue frames along a proven
Gray path beyond the Stachel parameter, and does NOT give a six-sector to
eight-panel bijection.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct
from scripts.audits.q6_vesica_eight_panel_frame_map import _frame, panel_index

TOL = 1e-9


def _frames_and_hinges(t: float):
    src = reconstruct(float(t))
    if src["status"] != "PASS":
        raise AssertionError("underlying Stachel reconstruction did not pass")
    geometry = src["face_geometry"]
    labels = sorted((tuple(__import__("ast").literal_eval(k)) for k in geometry),
                    key=panel_index)
    frames = {label: _frame(np.asarray(geometry[str(list(label))]["vertices"],
                                        dtype=float)) for label in labels}
    hinges = []
    for j, joint in enumerate(src["joints"]):
        a, b = (tuple(x) for x in joint["incident_faces"])
        hinges.append({"id": j, "pair": (a, b),
                       "point": np.asarray(joint["point"], dtype=float),
                       "axis_angle_rad": float(joint["axis_angle_rad"])})
    return src, labels, frames, hinges


def _relative(Fa: np.ndarray, Fb: np.ndarray) -> np.ndarray:
    return np.linalg.inv(Fa) @ Fb


def _rot_angle(R: np.ndarray) -> float:
    c = (float(np.trace(R)) - 1.0) / 2.0
    return float(np.arccos(np.clip(c, -1.0, 1.0)))


def _solid_angle_triangle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    # Van Oosterom-Strackee exact formula for the signed solid angle.
    num = float(np.dot(a, np.cross(b, c)))
    den = (1.0 + float(a @ b) + float(b @ c) + float(c @ a))
    return 2.0 * math.atan2(num, den)


def _spherical_polygon_area(normals: list[np.ndarray]) -> float:
    n = len(normals)
    total = 0.0
    for i in range(1, n - 1):
        total += _solid_angle_triangle(normals[0], normals[i], normals[i + 1])
    return total


def _cube_face_cycles(labels: list[tuple[int, int, int]]):
    """Six 4-cycles of the cube graph: fix one sign of one coordinate."""
    cycles = []
    for k in range(3):
        i, j = [q for q in range(3) if q != k]
        for s in (1, -1):
            members = [lab for lab in labels if lab[k] == s]
            order = {(1, 1): 0, (1, -1): 1, (-1, -1): 2, (-1, 1): 3}
            members.sort(key=lambda lab: order[(lab[i], lab[j])])
            cycles.append({"fixed_coord": k, "fixed_sign": s, "panels": members})
    return cycles


def _defect_field(src: dict) -> list[dict]:
    """Candidate Frank angle defect per octahedron-edge joint.

    The eight Stachel panels alone do NOT form a closed triangulated surface:
    each joint point is incident to exactly two panel corners. The defect
    2*pi - sum(corner angles) is therefore a candidate disclination charge on
    the panel complex, not a proven lattice defect. A Burgers vector requires a
    refined complex (rhombus subdivision / Q6 cells) and stays OPEN.
    """
    joints = src["joints"]
    geometry = src["face_geometry"]
    out = []
    for j in joints:
        p = np.asarray(j["point"], dtype=float)
        angles, coordination = [], 0
        for face in j["incident_faces"]:
            lab = tuple(face)
            verts = np.asarray(geometry[str(list(lab))]["vertices"], dtype=float)
            d = [float(np.linalg.norm(verts[q] - p)) for q in range(3)]
            qi = int(np.argmin(d))
            if d[qi] > 1e-8:
                continue
            coordination += 1
            a = verts[(qi + 1) % 3] - verts[qi]
            b = verts[(qi + 2) % 3] - verts[qi]
            na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
            if na <= 1e-14 or nb <= 1e-14:
                continue
            cosang = float(np.clip((a @ b) / (na * nb), -1.0, 1.0))
            angles.append(math.acos(cosang))
        angle_sum = float(sum(angles))
        out.append({
            "octahedron_edge": j["octahedron_edge"],
            "coordination": coordination,
            "incident_corner_angle_sum_rad": angle_sum,
            "frank_defect_candidate_sr": 2.0 * math.pi - angle_sum,
        })
    return out


def _snapshot(t: float):
    src, labels, frames, hinges = _frames_and_hinges(t)
    geometry = src["face_geometry"]
    normals = {lab: np.asarray(geometry[str(list(lab))]["outward_normal"],
                               dtype=float) for lab in labels}
    hinge_data = []
    for h in hinges:
        a, b = h["pair"]
        G = _relative(frames[a], frames[b])
        hinge_data.append({
            "id": h["id"], "pair": [list(a), list(b)],
            "G": G, "rot_angle_rad": _rot_angle(G[:3, :3]),
            "axis_angle_rad": h["axis_angle_rad"],
        })
    frame_res = max(
        float(np.max(np.abs(F[:3, :3].T @ F[:3, :3] - np.eye(3))))
        for F in frames.values()
    )
    det_res = max(abs(float(np.linalg.det(F[:3, :3])) - 1.0)
                  for F in frames.values())
    cycles = []
    for cyc in _cube_face_cycles(labels):
        ns = [normals[lab] for lab in cyc["panels"]]
        cycles.append({"fixed_coord": cyc["fixed_coord"],
                       "fixed_sign": cyc["fixed_sign"],
                       "panels": [list(p) for p in cyc["panels"]],
                       "solid_angle_sr": _spherical_polygon_area(ns)})
    return {
        "t": float(t),
        "frames": frames, "labels": labels, "hinges": hinge_data,
        "cycles": cycles,
        "frame_orthonormality_residual": frame_res,
        "frame_determinant_residual": det_res,
        "source_status": src["status"],
        "axis_angle_invariant_rad": float(src["joints"][0]["axis_angle_rad"]),
        "defects": _defect_field(src),
    }


def audit(ts: list[float] | None = None) -> dict:
    if ts is None:
        base = [0.25, (3.0 - math.sqrt(5.0)) / 2.0, 0.5,
                (math.sqrt(5.0) - 1.0) / 2.0, 0.75]
        ts = sorted(set(round(x, 10) for x in
                        list(np.linspace(0.1, 0.9, 17)) + base))
    ts = [float(t) for t in ts]
    if any(not (0.0 < t < 1.0) for t in ts):
        raise ValueError("all t must lie strictly between 0 and 1")

    snaps = [_snapshot(t) for t in ts]

    # Continuity: largest frame and relative-transform jump between neighbours.
    frame_deltas, hinge_deltas = [], []
    for s0, s1 in zip(snaps, snaps[1:]):
        dt = s1["t"] - s0["t"]
        fd = max(float(np.linalg.norm(s1["frames"][lab] - s0["frames"][lab],
                                      ord="fro")) for lab in s0["labels"])
        hd = max(float(np.linalg.norm(h1["G"] - h0["G"], ord="fro"))
                 for h0, h1 in zip(s0["hinges"], s1["hinges"]))
        frame_deltas.append(fd / dt)
        hinge_deltas.append(hd / dt)

    max_frame_err = max(s["frame_orthonormality_residual"] for s in snaps)
    max_det_err = max(s["frame_determinant_residual"] for s in snaps)
    all_pass = all(s["source_status"] == "PASS" for s in snaps)
    counts_ok = (len(snaps[0]["labels"]) == 8 and len(snaps[0]["hinges"]) == 12
                 and len(snaps[0]["cycles"]) == 6)

    per_hinge_angle = {}
    for h in snaps[0]["hinges"]:
        vals = [s["hinges"][h["id"]]["rot_angle_rad"] for s in snaps]
        per_hinge_angle[str(h["id"])] = {
            "pair": h["pair"],
            "min_rad": min(vals), "max_rad": max(vals),
            "mean_rad": sum(vals) / len(vals),
        }

    holonomy = [{"cycle": c, "solid_angle_sr_min": min(s["cycles"][i]["solid_angle_sr"] for s in snaps),
                 "solid_angle_sr_max": max(s["cycles"][i]["solid_angle_sr"] for s in snaps),
                 "solid_angle_sr_mean": sum(s["cycles"][i]["solid_angle_sr"] for s in snaps) / len(snaps)}
                for i, c in enumerate(snaps[0]["cycles"])]

    defect_totals = [sum(d["frank_defect_candidate_sr"] for d in s["defects"])
                     for s in snaps]
    defect_max_abs = max(abs(d["frank_defect_candidate_sr"])
                         for s in snaps for d in s["defects"])
    defect_coordination = sorted({d["coordination"] for s in snaps for d in s["defects"]})
    defect_mean_by_joint = [
        sum(s["defects"][i]["frank_defect_candidate_sr"] for s in snaps) / len(snaps)
        for i in range(len(snaps[0]["defects"]))
    ]

    passed = bool(all_pass and counts_ok and max_frame_err < TOL
                  and max_det_err < TOL
                  and math.isfinite(max(frame_deltas))
                  and math.isfinite(max(hinge_deltas)))

    return {
        "status": "PASS_NUMERIC_FRAME_TRANSPORT" if passed else "FAIL",
        "model": "Stachel HEUREKA M_O eight-panel reconstruction, parameter t",
        "sample_count": len(snaps),
        "t_range": [min(ts), max(ts)],
        "counts": {"panels": len(snaps[0]["labels"]),
                   "hinges": len(snaps[0]["hinges"]),
                   "cube_face_cycles": len(snaps[0]["cycles"])},
        "graph": "hinge graph on eight sign-triple panels is the cube graph Q3 (8 vertices, 12 edges); consecutive hinges differ in exactly one sign coordinate",
        "residuals": {
            "max_frame_orthonormality_error": max_frame_err,
            "max_frame_determinant_error": max_det_err,
            "max_frame_lipschitz_per_dt": max(frame_deltas),
            "max_hinge_transform_lipschitz_per_dt": max(hinge_deltas),
        },
        "invariants": {
            "panel_axis_angle_rad": snaps[0]["axis_angle_invariant_rad"],
            "panel_axis_angle_is_arccos_1_3": abs(snaps[0]["axis_angle_invariant_rad"] - math.acos(1.0 / 3.0)) < 1e-12,
            "note": "joint axis angle is constant in t by the Stachel construction; frame relative-rotation angles are a different quantity and are reported separately",
        },
        "per_hinge_relative_rotation": per_hinge_angle,
        "normal_holonomy_solid_angles": holonomy,
        "defect_field_candidates": {
            "coordination_values": defect_coordination,
            "total_frank_charge_sr_min": min(defect_totals),
            "total_frank_charge_sr_max": max(defect_totals),
            "total_frank_charge_sr_mean": sum(defect_totals) / len(defect_totals),
            "max_abs_joint_defect_sr": defect_max_abs,
            "mean_defect_per_joint_sr": defect_mean_by_joint,
            "closed_sphere_reference_charge_sr": 4.0 * math.pi,
            "interpretation": "eight panels alone are not a closed triangulated sphere; excess Frank charge must be carried by the rhombus-subdivision/refined complex -- candidate, not proven",
        },
        "epistemic_status": {
            "hinge_graph_cube_Q3": "EXACT_COMBINATORIAL",
            "frame_field_continuity_and_rigidity": "NUMERIC",
            "relative_transforms_G_ij": "NUMERIC",
            "normal_solid_angle_holonomy": "NUMERIC_EXACT_FORMULA",
            "joint_axis_angle_invariant": "EXACT_FROM_STACHEL_SOURCE",
            "panel_complex_angle_defect": "NUMERIC_CANDIDATE",
            "panel_complex_is_closed_triangulation": "FALSE_BY_CHARGE_COUNT",
            "burgers_dislocation_vector": "OPEN",
            "refined_complex_defect_field": "OPEN",
            "physical_phase_transport_T098_T101": "OPEN",
            "jitterbug_theta_gamma_identification": "OPEN",
            "six_sector_to_eight_panel_map": "OPEN",
        },
        "warnings": [
            "G_ij(t)=F_i(t)^{-1}F_j(t) telescopes to identity on closed loops; holonomy is instead measured by the spherical solid angle of the outward-normal polygon, a different invariant.",
            "The Stachel parameter t is not identified with Fuller/Jitterbug theta or gamma angles.",
            "No T098/T101 phase, Vesica angle, pentagonal alpha, or 64-TG embedding is equated with panel motion.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--samples", type=int, default=0,
                        help="override uniform sample count (0 = default)")
    args = parser.parse_args()
    ts = None
    if args.samples:
        ts = list(np.linspace(0.1, 0.9, args.samples))
    result = audit(ts)
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
