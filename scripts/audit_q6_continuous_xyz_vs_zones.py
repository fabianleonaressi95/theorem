#!/usr/bin/env python3
"""Compare exact continuous binocular triangulation with Q6 zone quantization."""
from __future__ import annotations
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
import numpy as np

BASELINE = 0.065
EYE_HEIGHT = 1.6
# Exact thresholds reused from merged PR #1384; scene-derived, not universal.
EDGES = np.array([0.16835871803629107, 0.32732595961597327,
                  0.533915971298763])


def project(point: np.ndarray, eye_sign: int):
    """Return zone, azimuth, elevation for one parallel-axis pinhole eye."""
    x, y, z = point
    eye = np.array([eye_sign * BASELINE / 2, EYE_HEIGHT, 0.0])
    dx, dy, dz = np.asarray(point) - eye
    azimuth = np.arctan2(dx, dz)
    elevation = np.arctan2(dy, np.hypot(dx, dz))
    band = int(np.searchsorted(EDGES, abs(azimuth)))
    zone = 2 * band + int(elevation >= 0)
    return zone, azimuth, elevation


def reconstruct(az_l, az_r, el_l, el_r):
    """Invert continuous calibrated angles for parallel pinhole cameras."""
    u_l, u_r = np.tan(az_l), np.tan(az_r)
    disparity = u_l - u_r
    if disparity <= 0:
        raise ValueError("Expected positive depth and positive left-right disparity")
    depth = BASELINE / disparity
    x = depth * (u_l + u_r) / 2
    y_l = EYE_HEIGHT + np.tan(el_l) * np.hypot(x + BASELINE / 2, depth)
    y_r = EYE_HEIGHT + np.tan(el_r) * np.hypot(x - BASELINE / 2, depth)
    return np.array([x, (y_l + y_r) / 2, depth]), abs(y_l - y_r)


def main():
    xs = np.linspace(-0.4, 0.4, 17)
    ys = np.linspace(1.1, 2.1, 11)
    zs = np.linspace(0.5, 4.0, 15)
    buckets = defaultdict(list)
    max_xyz_error = 0.0
    max_vertical_disagreement = 0.0

    for x, y, z in product(xs, ys, zs):
        point = np.array([x, y, z])
        zone_l, az_l, el_l = project(point, -1)
        zone_r, az_r, el_r = project(point, +1)
        recovered, y_disagreement = reconstruct(az_l, az_r, el_l, el_r)
        max_xyz_error = max(max_xyz_error,
                            float(np.max(np.abs(recovered - point))))
        max_vertical_disagreement = max(max_vertical_disagreement,
                                         float(y_disagreement))
        buckets[(zone_l, zone_r)].append(point)

    multiplicities = {key: len(points) for key, points in buckets.items()}
    max_code = max(multiplicities, key=multiplicities.get)
    max_points = np.asarray(buckets[max_code])
    point_a = max_points[np.argmax(np.linalg.norm(
        max_points - max_points.mean(axis=0), axis=1))]
    point_b = max_points[np.argmax(np.linalg.norm(
        max_points - point_a, axis=1))]

    # A second, explicit collision witness with a large 3-D separation.
    witness_code = (1, 1)
    witness_points = np.asarray(buckets[witness_code])
    witness_a = np.array([-0.05, 2.1, 0.5])
    witness_b = np.array([0.4, 1.6, 4.0])
    assert any(np.allclose(p, witness_a) for p in witness_points)
    assert any(np.allclose(p, witness_b) for p in witness_points)

    n_points = len(xs) * len(ys) * len(zs)
    n_codes = len(buckets)
    assert max_xyz_error < 1e-10
    assert n_codes < 64 and max(multiplicities.values()) > 1

    out = {
        "audit": "continuous binocular XYZ reconstruction versus Q6 zone quantization",
        "status": {
            "continuous_pinhole_inverse": "EXACT_CERTIFICATE",
            "abstract_8_zone_label_bijection_to_F2_3": "EXACT_CERTIFICATE",
            "finite_3d_grid": "NUMERIC",
            "unique_xyz_reconstruction_from_zone_pair": "FALSE_NONINJECTIVE",
            "physiological_validation": "OPEN"
        },
        "camera": {
            "baseline_m": BASELINE,
            "eye_height_m": EYE_HEIGHT,
            "eye_centres": "E_L=(-B/2,H,0), E_R=(+B/2,H,0)",
            "axes": "parallel, forward +Z, normalized focal length 1",
            "zone_edges_abs_azimuth_rad": EDGES.tolist(),
            "zone_rule": "2*searchsorted(edges,abs(azimuth))+int(elevation>=0)",
            "threshold_warning": "reused from PR #1384; scene-derived, not universal"
        },
        "continuous_inverse": {
            "uL": "tan(azimuth_L)=(X+B/2)/Z",
            "uR": "tan(azimuth_R)=(X-B/2)/Z",
            "disparity": "uL-uR=B/Z",
            "Z": "B/(uL-uR)",
            "X": "Z*(uL+uR)/2",
            "YL": "H+tan(elevation_L)*sqrt((X+B/2)^2+Z^2)",
            "YR": "H+tan(elevation_R)*sqrt((X-B/2)^2+Z^2)",
            "Y": "(YL+YR)/2"
        },
        "grid": {
            "X_m": [float(xs[0]), float(xs[-1]), len(xs)],
            "Y_m": [float(ys[0]), float(ys[-1]), len(ys)],
            "Z_m": [float(zs[0]), float(zs[-1]), len(zs)],
            "points": n_points,
            "distinct_zone_pairs": n_codes,
            "possible_zone_pairs": 64,
            "zone_pairs_with_multiple_3d_points": sum(v > 1 for v in multiplicities.values()),
            "max_points_sharing_one_zone_pair": max(multiplicities.values())
        },
        "numerical_checks": {
            "max_abs_xyz_reconstruction_error_m": max_xyz_error,
            "max_abs_left_right_vertical_reconstruction_disagreement_m": max_vertical_disagreement
        },
        "collision_witness": {
            "zone_pair": list(witness_code),
            "point_A_m": witness_a.tolist(),
            "point_B_m": witness_b.tolist(),
            "euclidean_separation_m": float(np.linalg.norm(witness_a - witness_b))
        },
        "max_multiplicity_code": {
            "zone_pair": list(max_code),
            "multiplicity": multiplicities[max_code],
            "coordinate_span_m": np.ptp(max_points, axis=0).tolist()
        },
        "interpretation": [
            "Continuous calibrated binocular angles recover XYZ in this ideal noiseless pinhole geometry.",
            "The pair of 8-zone labels is a many-to-one quantization: distinct 3-D targets share the same Q6 code.",
            "The 64-state code organizes coarse binocular categories but cannot by itself uniquely reconstruct continuous XYZ.",
            "The 49 mixed sector is not automatically equivalent to full 3-D depth information.",
            "A mutual-information comparison requires an explicit 3-D stimulus prior and observation-noise model."
        ]
    }
    output = Path(__file__).resolve().parents[1] / "audits" / "Q6_CONTINUOUS_XYZ_VS_ZONES.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
