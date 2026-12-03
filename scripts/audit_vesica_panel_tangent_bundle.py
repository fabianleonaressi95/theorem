"""Induced SO(2) connection on the tangent planes of the Vesica C6 panel cycle.

Each panel frame supplies an oriented Stiefel coframe Q_a in R^(3x2) and
normal n_a. Along a C6 contact, Levi-Civita parallel transport on the unit
normal sphere is the shortest SO(3) rotation taking n_b to n_a. Its tangent
restriction gives U_ab = Q_a^T S_ab Q_b in SO(2).

This is a canonical connection on the rank-two tangent-plane bundle over the
selected panel cycle. It is NOT the physical HEUREKA hinge law, not the
continuous fibre coframe phi(y) of issue #400, and not a Cartan torsion
calculation. The nontrivial loop holonomy is the spherical area enclosed by
the six panel normals (modulo 2*pi), i.e. Gauss-map/Levi-Civita holonomy.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_panel_frames import build_panel_frame_field
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE


def skew(v: np.ndarray) -> np.ndarray:
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def unit(v: np.ndarray) -> np.ndarray:
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n < 1e-14:
        raise ValueError("zero vector in normal transport")
    return v / n


def shortest_rotation(source: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Unique shortest proper rotation mapping one unit vector to another."""
    a, b = unit(source), unit(target)
    c = float(np.clip(a @ b, -1.0, 1.0))
    v = np.cross(a, b)
    s = float(np.linalg.norm(v))
    if c < -1.0 + 1e-10:
        raise ValueError("antipodal normals do not define a unique shortest arc")
    if s < 1e-14:
        return np.eye(3)
    K = skew(v)
    return np.eye(3) + K + (K @ K) / (1.0 + c)


def rot2(angle: float) -> np.ndarray:
    c, s = float(np.cos(angle)), float(np.sin(angle))
    return np.array([[c, -s], [s, c]])


def wrap_angle(angle: float) -> float:
    return float((angle + np.pi) % (2.0 * np.pi) - np.pi)


def so2_angle(U: np.ndarray) -> float:
    return float(np.arctan2(U[1, 0] - U[0, 1], U[0, 0] + U[1, 1]))


def spherical_triangle_area(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    """Signed oriented area of a unit-sphere geodesic triangle."""
    numerator = float(np.linalg.det(np.column_stack((a, b, c))))
    denominator = float(1.0 + a @ b + b @ c + c @ a)
    return float(2.0 * np.arctan2(numerator, denominator))


def spherical_polygon_area(normals: np.ndarray) -> float:
    """Fan-triangulated oriented area, valid modulo 4*pi."""
    n = np.asarray(normals, dtype=float)
    return float(sum(
        spherical_triangle_area(n[0], n[i], n[i + 1])
        for i in range(1, len(n) - 1)
    ))


def panel_tangent_connection(rotations: np.ndarray, labels: list[tuple[int, ...]]) -> dict:
    """Build the C6 tangent-plane SO(2) connection and its loop holonomy."""
    index = {tuple(label): i for i, label in enumerate(labels)}
    Q = []
    normals = []
    for label in VESICA_CYCLE:
        R = rotations[index[tuple(label)]]
        Q.append(R[:, :2])
        normals.append(unit(R[:, 2]))
    Q = np.asarray(Q)
    normals = np.asarray(normals)

    links = []
    transports = []
    max_map = 0.0
    max_so2 = 0.0
    for i, a in enumerate(VESICA_CYCLE):
        j = (i + 1) % len(VESICA_CYCLE)
        b = VESICA_CYCLE[j]
        S = shortest_rotation(normals[j], normals[i])
        U = Q[i].T @ S @ Q[j]
        transports.append(U)
        max_map = max(max_map, float(np.linalg.norm(S @ normals[j] - normals[i])))
        max_so2 = max(
            max_so2,
            float(np.linalg.norm(U.T @ U - np.eye(2))),
            abs(float(np.linalg.det(U)) - 1.0),
        )
        links.append({
            "from_panel": list(a),
            "to_panel": list(b),
            "normal_dot": float(normals[i] @ normals[j]),
            "transport_angle_rad": so2_angle(U),
        })

    H = np.eye(2)
    for U in transports:
        H = H @ U
    holonomy_angle = wrap_angle(so2_angle(H))

    area = spherical_polygon_area(normals)
    area_angle = wrap_angle(area)
    area_error = min(
        abs(wrap_angle(holonomy_angle - area_angle)),
        abs(wrap_angle(holonomy_angle + area_angle)),
    )

    gauges = [rot2(0.137 * (i + 1)) for i in range(6)]
    H_gauge = np.eye(2)
    for i, U in enumerate(transports):
        j = (i + 1) % 6
        H_gauge = H_gauge @ (gauges[i].T @ U @ gauges[j])
    expected_H_gauge = gauges[0].T @ H @ gauges[0]
    gauge_residual = float(np.linalg.norm(H_gauge - expected_H_gauge))
    gauge_angle_residual = abs(wrap_angle(so2_angle(H_gauge) - holonomy_angle))

    return {
        "links": links,
        "holonomy_matrix": H.tolist(),
        "holonomy_angle_rad": holonomy_angle,
        "holonomy_angle_deg": float(np.degrees(holonomy_angle)),
        "spherical_area_oriented_rad": area,
        "spherical_area_principal_rad": area_angle,
        "area_holonomy_error_mod_sign_rad": float(area_error),
        "gauge_conjugacy_residual": gauge_residual,
        "gauge_angle_residual_rad": float(gauge_angle_residual),
        "max_normal_transport_residual": max_map,
        "max_SO2_residual": max_so2,
        "normal_dot_min": float(min(normals[i] @ normals[(i + 1) % 6] for i in range(6))),
        "normal_dot_max": float(max(normals[i] @ normals[(i + 1) % 6] for i in range(6))),
    }


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    records = [
        panel_tangent_connection(field["rotations"][k], field["labels"])
        for k in range(len(field["rotations"]))
    ]
    max_map = max(x["max_normal_transport_residual"] for x in records)
    max_so2 = max(x["max_SO2_residual"] for x in records)
    max_area = max(x["area_holonomy_error_mod_sign_rad"] for x in records)
    max_gauge = max(x["gauge_conjugacy_residual"] for x in records)
    max_gauge_angle = max(x["gauge_angle_residual_rad"] for x in records)
    initial = records[0]
    expected = 2.0 * np.pi / 3.0
    initial_angle_error = abs(abs(initial["holonomy_angle_rad"]) - expected)
    accepted = (
        max_map < 1e-10
        and max_so2 < 1e-9
        and max_area < 1e-8
        and max_gauge < 1e-9
        and max_gauge_angle < 1e-9
        and initial_angle_error < 1e-8
    )
    angles = np.asarray([x["holonomy_angle_rad"] for x in records])
    return {
        "status": "PASS" if accepted else "FAIL",
        "classification": {
            "bundle": "RANK_TWO_TANGENT_BUNDLE_OVER_THE_VESICA_C6_PANEL_CYCLE",
            "connection": "INDUCED_LEVI_CIVITA_CONNECTION_FROM_GEODESIC_TRANSPORT_OF_PANEL_NORMALS",
            "holonomy": "GAUSS_MAP_SPHERICAL_AREA; NONTRIVIAL_AND_LOCAL_FRAME_GAUGE_COVARIANT",
            "relation_to_issue_400_phi": "STIEFEL_3x2_PANEL_COFRAME_CANDIDATE_ONLY; NOT_THE_CONTINUOUS_FIBRE_COFRAME_phi(y)",
            "physical_hinge_law": "NOT_IDENTIFIED",
            "cartan_torsion": "NOT_COMPUTED; A RANK-TWO CONNECTION/HOLONOMY DOES NOT BY ITSELF DEFINE T=dE+omega^E",
        },
        "parameters": {"ds": ds, "path_samples": len(records)},
        "initial_configuration": {
            "holonomy_angle_rad": initial["holonomy_angle_rad"],
            "holonomy_angle_deg": initial["holonomy_angle_deg"],
            "expected_abs_angle_rad": expected,
            "absolute_angle_error_rad": float(initial_angle_error),
            "spherical_area_oriented_rad": initial["spherical_area_oriented_rad"],
        },
        "along_gray_path": {
            "holonomy_angle_rad_min": float(angles.min()),
            "holonomy_angle_rad_max": float(angles.max()),
            "holonomy_angle_rad_final": float(angles[-1]),
            "max_step_change_rad": float(np.max(np.abs(np.diff(angles)))) if len(angles) > 1 else 0.0,
        },
        "residuals": {
            "max_normal_transport": max_map,
            "max_SO2": max_so2,
            "max_area_holonomy": max_area,
            "max_gauge_conjugacy": max_gauge,
            "max_gauge_angle": max_gauge_angle,
        },
        "initial_links": initial["links"],
        "epistemic_limits": [
            "The 3x2 Stiefel frame Q_a is the oriented tangent frame of a rigid panel; it is not an invertible 2x2 coframe on a common fibre chart.",
            "The shortest-arc normal transport is the Levi-Civita connection of the unit normal sphere, a canonical geometric choice rather than a mechanically selected HEUREKA hinge law.",
            "The loop holonomy is a global C6 quantity and is not a local Cartan torsion component.",
            "The Gray parameter is pseudo-arclength, not physical time.",
            "The Case-3 local-frame/Hessian obstruction in PR #756 is a separate static-lift result and does not change this bundle construction.",
        ],
        "reproduction": [
            "python scripts/audit_vesica_panel_tangent_bundle.py --ds 0.02",
            "python -m unittest tests.test_vesica_panel_tangent_bundle -v",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("Vesica panel tangent-bundle audit failed")


if __name__ == "__main__":
    main()
