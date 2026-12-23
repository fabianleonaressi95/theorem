#!/usr/bin/env python3
"""Measure curvature of the ORIGINAL archived Q6 SO(3)/SU(2) link matrices.

This deliberately consumes R_SO3 and U_SU2 from the NPZ archive. It does not
replace them by a reconstructed connection. Face boundaries and edge lookup
reuse the canonical Q6 coordinate-square convention from T143-B.
"""
import argparse
import json
import math
from pathlib import Path
import sys

import numpy as np

# Ensure repository-root imports work when this file is executed as a script.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_t143b_original_archive_q6_plaquettes import (
    N, P, build_edge_lookup, q6_coordinate_squares, ordered_holonomy,
)


def so3_angle(matrix):
    """Stable principal SO(3) angle in [0, pi], using atan2 near flatness."""
    cosine = (float(np.trace(matrix).real) - 1.0) / 2.0
    sine = float(np.linalg.norm(matrix - matrix.T, ord="fro")) / (2.0 * math.sqrt(2.0))
    return float(np.arctan2(max(0.0, sine), np.clip(cosine, -1.0, 1.0)))


def su2_spin_angle(matrix):
    """Stable SU(2) lift angle alpha in [0, pi], retaining the central sign."""
    cosine = float(np.trace(matrix).real) / 2.0
    sine = float(np.linalg.norm(matrix - matrix.conj().T, ord="fro")) / (2.0 * math.sqrt(2.0))
    return float(np.arctan2(max(0.0, sine), np.clip(cosine, -1.0, 1.0)))


def summarize(values, tol=1e-10):
    a = np.asarray(values, dtype=float)
    return {
        "count": int(a.size),
        "flat_count": int(np.count_nonzero(a <= tol)),
        "flat_tolerance": float(tol),
        "min": float(a.min()),
        "median": float(np.median(a)),
        "mean": float(a.mean()),
        "max": float(a.max()),
        "rms": float(np.sqrt(np.mean(a*a))),
    }


def audit(fibre_path, flat_tol=1e-10):
    with np.load(fibre_path) as archive:
        edges = np.asarray(archive["edges"], dtype=int)
        r_links = np.asarray(archive["R_SO3"], dtype=float)
        u_links = np.asarray(archive["U_SU2"], dtype=complex)

    if edges.shape != (192, 3):
        raise ValueError(f"expected 192 Q6 edges, got {edges.shape}")
    if r_links.shape != (192, 3, 3) or u_links.shape != (192, 2, 2):
        raise ValueError("unexpected archived SO(3)/SU(2) link shapes")

    squares, lookup = q6_coordinate_squares(edges)
    r_angles, u_angles, u_projective_angles = [], [], []
    r_antitwin, u_antitwin, r_angle_antitwin, u_angle_antitwin = [], [], [], []
    lift_relation = []
    r_holonomies, u_holonomies = [], []

    for cycle in squares:
        image = cycle ^ 7
        hr = ordered_holonomy(cycle, r_links, lookup, spin=False)
        hpr = ordered_holonomy(image, r_links, lookup, spin=False)
        hu = ordered_holonomy(cycle, u_links, lookup, spin=True)
        hpu = ordered_holonomy(image, u_links, lookup, spin=True)

        ar = so3_angle(hr)
        au = su2_spin_angle(hu)
        # SU(2) modulo its centre maps to SO(3): both +/-I are projectively flat.
        au_projective = min(au, float(np.pi-au))
        r_angles.append(ar)
        u_angles.append(au)
        u_projective_angles.append(au_projective)
        r_antitwin.append(float(np.linalg.norm(hpr-hr, ord="fro")))
        u_antitwin.append(float(np.linalg.norm(hpu-hu, ord="fro")))
        r_angle_antitwin.append(abs(so3_angle(hpr)-ar))
        u_angle_antitwin.append(abs(su2_spin_angle(hpu)-au))
        lift_relation.append(abs(ar - 2.0*au_projective))
        r_holonomies.append(hr)
        u_holonomies.append(hu)

    return {
        "status": "ORIGINAL_ARCHIVE_Q6_PLAQUETTE_CURVATURE_MEASURED",
        "source": str(fibre_path),
        "convention": {
            "face_count": 240,
            "face_generation": "choose two of six Q6 bit directions; fix the other four",
            "holonomy": "column vectors; H = U_last ... U_first",
            "antitwin": "p(g)=g xor 7",
            "angle_ranges": {
                "SO3_principal": "[0, pi]",
                "SU2_lift": "[0, pi], central sign retained",
                "SU2_projective": "min(alpha, pi-alpha), identifies +/-I",
            },
        },
        "SO3_rotation_angle_radians": summarize(r_angles, flat_tol),
        "SU2_lift_angle_radians": summarize(u_angles, flat_tol),
        "SU2_projective_rotation_angle_radians": summarize(u_projective_angles, flat_tol),
        "central_SU2_minus_identity_count": int(np.count_nonzero(
            np.asarray(u_angles) >= np.pi-flat_tol
        )),
        "antitwin_face_holonomy": {
            "SO3_matrix_max_frobenius_residual": float(max(r_antitwin)),
            "SU2_matrix_direct_max_frobenius_residual": float(max(u_antitwin)),
            "SO3_angle_max_difference": float(max(r_angle_antitwin)),
            "SU2_lift_angle_max_difference": float(max(u_angle_antitwin)),
        },
        "SO3_SU2_double_cover_angle_relation_max_residual": float(max(lift_relation)),
        "flatness": {
            "SO3_identity_faces": int(np.count_nonzero(np.asarray(r_angles) <= flat_tol)),
            "SU2_identity_lift_faces": int(np.count_nonzero(np.asarray(u_angles) <= flat_tol)),
            "SU2_projectively_flat_faces": int(np.count_nonzero(
                np.asarray(u_projective_angles) <= flat_tol
            )),
            "interpretation": "SO3 flatness and SU2 projective flatness are distinct from SU2 lift identity; a -I lift is projectively trivial but not the identity lift.",
        },
        "sample_angles_first_12": {
            "SO3": [float(x) for x in r_angles[:12]],
            "SU2_lift": [float(x) for x in u_angles[:12]],
            "SU2_projective": [float(x) for x in u_projective_angles[:12]],
        },
        "checks": {
            "all_240_faces": len(squares) == 240,
            "antitwin_SO3_equivariant": max(r_antitwin) < 1e-10,
            "antitwin_SU2_direct_equivariant": max(u_antitwin) < 1e-10,
            "double_cover_angle_relation": max(lift_relation) < 1e-8,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fibre", required=True, help="original psu_fibre_connection_matrices.npz")
    parser.add_argument("--out", default="T148_original_q6_plaquette_curvature.json")
    args = parser.parse_args()
    report = audit(args.fibre)
    report["checks_pass"] = bool(all(report["checks"].values()))
    Path(args.out).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["checks_pass"] else 1)


if __name__ == "__main__":
    main()
