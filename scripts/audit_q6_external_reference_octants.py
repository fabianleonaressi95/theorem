#!/usr/bin/env python3
"""Audit the external fixation reference, 3-D octants, and binocular triangulation.

Coordinate convention
---------------------
C = midpoint of the two eye centres; F = external fixation point.
The common orthonormal frame is built from:
  e_x: left-to-right baseline,
  e_r: C-to-F direction, orthogonalized against e_x,
  e_y: e_r cross e_x.
The eight *spatial* octants are the sign triples of P-F in this frame.
This is deliberately distinct from the old per-eye angular 8-zone
quantizer: octants are not inferred from that quantizer.

For each eye, the ray O_i + s_i u_i(P) is formed. Closest-line
triangulation reconstructs P from the two rays. For ideal synthetic
data the two rays intersect exactly (up to floating-point error).

The original PR #1364 sampling is also replayed with seed 31 to expose
its exact missing Q6 pair. No physical or physiological claim is made.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import numpy as np

B = 1.0
D = 4.0
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
C = (EL + ER) / 2
F = np.array([0.0, 0.0, D])
TOL = 1e-10


def unit(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    if n <= TOL:
        raise ValueError("Cannot normalize a zero vector")
    return v / n


def common_frame():
    ex = unit(ER - EL)
    raw_er = F - C
    er = unit(raw_er - np.dot(raw_er, ex) * ex)
    ey = unit(np.cross(er, ex))
    # Re-orthogonalize to avoid accumulated numerical error.
    er = unit(np.cross(ex, ey))
    return ex, ey, er


EX, EY, ERAD = common_frame()


def octant_coordinates(P: np.ndarray) -> np.ndarray:
    q = P - F
    return np.array([np.dot(q, EX), np.dot(q, EY), np.dot(q, ERAD)])


def octant_id(P: np.ndarray) -> int:
    x, y, z = octant_coordinates(P)
    # Boundary convention: a zero coordinate is assigned to the positive side.
    return (4 if x >= 0 else 0) + (2 if y >= 0 else 0) + (1 if z >= 0 else 0)


def ray(E: np.ndarray, P: np.ndarray) -> np.ndarray:
    return unit(P - E)


def triangulate(P: np.ndarray):
    """Closest-point triangulation of rays from EL and ER."""
    u = ray(EL, P)
    v = ray(ER, P)
    w = EL - ER
    c = float(np.dot(u, v))
    A = np.array([[1.0, -c], [-c, 1.0]])
    rhs = np.array([-np.dot(u, w), np.dot(v, w)])
    if abs(np.linalg.det(A)) <= TOL:
        raise ValueError("Degenerate/parallel viewing rays")
    s, t = np.linalg.solve(A, rhs)
    ql = EL + s * u
    qr = ER + t * v
    return (ql + qr) / 2, float(np.linalg.norm(ql - qr)), float(s), float(t)


def old_zone(h: float, v: float) -> int:
    ah = abs(h)
    band = 0 if ah < 0.05 else 1 if ah < 0.15 else 2 if ah < 0.35 else 3
    sign = 0 if h >= 0 else 1
    z_h = band * 2 + sign
    return (z_h + (1 if v >= 0 else 0)) % 8


def old_q6_state(P: np.ndarray):
    result = []
    for E in (EL, ER):
        u = ray(E, P)
        uf = ray(E, F)
        ap = np.arctan2(u[0], u[2])
        af = np.arctan2(uf[0], uf[2])
        vp = np.arctan2(u[1], np.hypot(u[0], u[2]))
        vf = np.arctan2(uf[1], np.hypot(uf[0], uf[2]))
        result.append(old_zone(ap - af, vp - vf))
    return tuple(result)


def main():
    # Eight explicit witnesses: one point in each octant around F.
    witnesses = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                P = F + 1.25 * (sx * EX + sy * EY + sz * ERAD)
                reconstructed, gap, s, t = triangulate(P)
                err = float(np.linalg.norm(reconstructed - P))
                witnesses.append({
                    "signs": [sx, sy, sz],
                    "octant": octant_id(P),
                    "point": P.tolist(),
                    "triangulation_error": err,
                    "ray_gap": gap,
                    "positive_ray_parameters": [s, t],
                })

    # Reproduce the exact original 20,000-point PR #1364 sample.
    rng = np.random.default_rng(31)
    scene = [
        np.array([rng.uniform(-3, 3), rng.uniform(-1.5, 1.5),
                  rng.uniform(0.8, 8)])
        for _ in range(20000)
    ]
    q6_states = {old_q6_state(P) for P in scene}
    all_q6 = {(a, b) for a in range(8) for b in range(8)}
    missing = sorted(all_q6 - q6_states)

    octant_counts = Counter(octant_id(P) for P in scene)
    max_triangulation_error = 0.0
    max_ray_gap = 0.0
    for P in scene:
        reconstructed, gap, s, t = triangulate(P)
        max_triangulation_error = max(
            max_triangulation_error, float(np.linalg.norm(reconstructed - P)))
        max_ray_gap = max(max_ray_gap, gap)

    result = {
        "coordinate_frame": {
            "origin": "external fixation point F",
            "axes": {
                "e_x": "left-to-right eye baseline",
                "e_y": "e_r cross e_x",
                "e_r": "midpoint of eyes C toward F, orthogonalized to e_x",
            },
            "octant_definition": "signs of ((P-F).e_x, (P-F).e_y, (P-F).e_r)",
            "boundary_convention": "zero coordinate belongs to positive half-space",
        },
        "octants": {
            "witness_count": len(witnesses),
            "distinct_octants_witnessed": sorted({w["octant"] for w in witnesses}),
            "all_eight_witnessed": len({w["octant"] for w in witnesses}) == 8,
            "witnesses": witnesses,
            "original_scene_counts": {str(k): octant_counts.get(k, 0) for k in range(8)},
        },
        "binocular_triangulation": {
            "method": "closest points between the two calibrated eye rays",
            "scene_points": len(scene),
            "max_reconstruction_error": max_triangulation_error,
            "max_ray_gap": max_ray_gap,
            "all_rays_forward": all(
                triangulate(P)[2] > 0 and triangulate(P)[3] > 0 for P in scene
            ),
        },
        "legacy_q6_replay": {
            "seed": 31,
            "scene_points": len(scene),
            "states_reached": len(q6_states),
            "max_possible": 64,
            "missing_states": [list(x) for x in missing],
            "surjective": len(q6_states) == 64,
        },
        "interpretation": {
            "proved_by_this_audit": [
                "the external fixation point defines a reproducible common spatial frame",
                "the eight octants are all geometrically nonempty",
                "the two ideal calibrated rays reconstruct every sampled synthetic point",
                "the legacy seed-31 run misses exactly the Q6 pair(s) listed above",
            ],
            "not_proved": [
                "that an octant is identical to one of the eight per-eye angular zones",
                "that the legacy 63/64 deficit is caused by triangulation",
                "that this synthetic geometry is a physiological model of Panum's area",
            ],
        },
    }
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_EXTERNAL_REFERENCE_OCTANTS.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
