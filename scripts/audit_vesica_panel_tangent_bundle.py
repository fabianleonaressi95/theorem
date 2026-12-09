"""Induced SO(2) connection on the tangent planes of the Vesica C6 panel cycle.

Panel normals are oriented outward using the panel-centroid radial direction.
Each C6 link uses shortest-geodesic parallel transport on the unit normal
sphere, then restricts it to the two tangent planes.

The selected six normals occur in antipodal pairs. Consequently the second
half of the C6 repeats the first half's three SO(3) link rotations, while the
first-half transport maps n_0 to -n_0 and squares to identity. The resulting
full SO(2) holonomy is trivial. This is a geometric bundle result, not a
physical hinge law, not the continuous fibre coframe phi(y) of issue #400,
and not a Cartan torsion calculation.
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
        raise ValueError("antipodal adjacent normals do not define a unique shortest arc")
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


def oriented_panel_frames(rotations: np.ndarray, centroids: np.ndarray,
                          labels: list[tuple[int, ...]]) -> tuple[np.ndarray, np.ndarray]:
    """Return outward-oriented Stiefel frames Q_a and their unit normals."""
    index = {tuple(label): i for i, label in enumerate(labels)}
    frames, normals = [], []
    for label in VESICA_CYCLE:
        j = index[tuple(label)]
        R = np.asarray(rotations[j], dtype=float).copy()
        Q = R[:, :2].copy()
        n = unit(R[:, 2])
        # Flip one tangent vector together with n to preserve det(R)=+1.
        if float(n @ centroids[j]) < 0.0:
            Q[:, 1] *= -1.0
            n = -n
        frames.append(Q)
        normals.append(n)
    return np.asarray(frames), np.asarray(normals)


def panel_tangent_connection(rotations: np.ndarray, centroids: np.ndarray,
                             labels: list[tuple[int, ...]]) -> dict:
    """Build the C6 SO(2) connection, its holonomy and antipodal cancellation."""
    Q, normals = oriented_panel_frames(rotations, centroids, labels)
    links, rotations_3d, transports_2d = [], [], []
    max_map = 0.0
    max_so2 = 0.0

    for i, a in enumerate(VESICA_CYCLE):
        j = (i + 1) % 6
        b = VESICA_CYCLE[j]
        # T_i maps the ambient tangent plane at n_i to the plane at n_(i+1).
        T = shortest_rotation(normals[i], normals[j])
        U = Q[j].T @ T @ Q[i]
        rotations_3d.append(T)
        transports_2d.append(U)
        max_map = max(max_map, float(np.linalg.norm(T @ normals[i] - normals[j])))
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

    # Column-vector convention: first U_01, then U_12, ..., then U_50.
    H = np.eye(2)
    for U in transports_2d:
        H = U @ H
    holonomy_angle = wrap_angle(so2_angle(H))

    # Antipodal symmetry: n_(i+3)=-n_i and T_(i+3)=T_i for i=0,1,2.
    antipodal_residual = max(
        float(np.linalg.norm(normals[i + 3] + normals[i])) for i in range(3)
    )
    paired_link_residual = max(
        float(np.linalg.norm(rotations_3d[i + 3] - rotations_3d[i])) for i in range(3)
    )
    half_transport = np.eye(3)
    for T in rotations_3d[:3]:
        half_transport = T @ half_transport
    half_map_residual = float(np.linalg.norm(
        half_transport @ normals[0] - normals[3]
    ))
    half_square_residual = float(np.linalg.norm(
        half_transport @ half_transport - np.eye(3)
    ))
    full_ambient = np.eye(3)
    for T in rotations_3d:
        full_ambient = T @ full_ambient
    full_ambient_residual = float(np.linalg.norm(full_ambient - np.eye(3)))

    # Under Q_i -> Q_i G_i, U_i -> G_(i+1)^T U_i G_i and
    # H -> G_0^T H G_0. The holonomy angle is invariant.
    gauges = [rot2(0.137 * (i + 1)) for i in range(6)]
    H_gauge = np.eye(2)
    for i, U in enumerate(transports_2d):
        j = (i + 1) % 6
        H_gauge = (gauges[j].T @ U @ gauges[i]) @ H_gauge
    gauge_residual = float(np.linalg.norm(H_gauge - gauges[0].T @ H @ gauges[0]))
    gauge_angle_residual = abs(wrap_angle(so2_angle(H_gauge) - holonomy_angle))

    return {
        "links": links,
        "holonomy_matrix": H.tolist(),
        "holonomy_angle_rad": holonomy_angle,
        "holonomy_angle_deg": float(np.degrees(holonomy_angle)),
        "full_ambient_holonomy_residual": full_ambient_residual,
        "antipodal_normal_residual": antipodal_residual,
        "paired_link_rotation_residual": paired_link_residual,
        "half_transport_maps_to_antipode_residual": half_map_residual,
        "half_transport_squared_identity_residual": half_square_residual,
        "max_normal_transport_residual": max_map,
        "max_SO2_residual": max_so2,
        "gauge_conjugacy_residual": gauge_residual,
        "gauge_angle_residual_rad": float(gauge_angle_residual),
        "normal_dot_min": float(min(normals[i] @ normals[(i + 1) % 6] for i in range(6))),
        "normal_dot_max": float(max(normals[i] @ normals[(i + 1) % 6] for i in range(6))),
    }


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    records = [
        panel_tangent_connection(
            field["rotations"][k], field["centroids"][k], field["labels"]
        )
        for k in range(len(field["rotations"]))
    ]
    keys = (
        "max_normal_transport_residual", "max_SO2_residual",
        "antipodal_normal_residual", "paired_link_rotation_residual",
        "half_transport_maps_to_antipode_residual",
        "half_transport_squared_identity_residual",
        "full_ambient_holonomy_residual", "gauge_conjugacy_residual",
        "gauge_angle_residual_rad",
    )
    maxima = {key: max(float(x[key]) for x in records) for key in keys}
    angles = np.asarray([x["holonomy_angle_rad"] for x in records])
    accepted = (
        maxima["max_normal_transport_residual"] < 1e-10
        and maxima["max_SO2_residual"] < 1e-9
        and maxima["antipodal_normal_residual"] < 1e-10
        and maxima["paired_link_rotation_residual"] < 1e-10
        and maxima["half_transport_maps_to_antipode_residual"] < 1e-10
        and maxima["half_transport_squared_identity_residual"] < 1e-9
        and maxima["full_ambient_holonomy_residual"] < 1e-9
        and maxima["gauge_conjugacy_residual"] < 1e-9
        and maxima["gauge_angle_residual_rad"] < 1e-9
        and float(np.max(np.abs(angles))) < 1e-9
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "classification": {
            "bundle": "RANK_TWO_TANGENT_BUNDLE_OVER_THE_VESICA_C6_PANEL_CYCLE",
            "connection": "INDUCED_LEVI_CIVITA_CONNECTION_FROM_SHORTEST_GEODESICS_OF_OUTWARD_PANEL_NORMALS",
            "holonomy": "TRIVIAL_BY_ANTIPODAL_C6_CANCELLATION",
            "relation_to_issue_400_phi": "STIEFEL_3x2_PANEL_COFRAME_CANDIDATE_ONLY; NOT_THE_CONTINUOUS_FIBRE_COFRAME_phi(y)",
            "physical_hinge_law": "NOT_IDENTIFIED",
            "cartan_torsion": "NOT_COMPUTED",
        },
        "parameters": {"ds": ds, "path_samples": len(records)},
        "initial_configuration": {
            "holonomy_angle_rad": records[0]["holonomy_angle_rad"],
            "holonomy_angle_deg": records[0]["holonomy_angle_deg"],
            "antipodal_normal_residual": records[0]["antipodal_normal_residual"],
            "paired_link_rotation_residual": records[0]["paired_link_rotation_residual"],
            "half_transport_squared_identity_residual": records[0]["half_transport_squared_identity_residual"],
        },
        "along_gray_path": {
            "holonomy_angle_rad_min": float(angles.min()),
            "holonomy_angle_rad_max": float(angles.max()),
            "holonomy_angle_rad_final": float(angles[-1]),
            "max_abs_holonomy_angle_rad": float(np.max(np.abs(angles))),
        },
        "residuals": maxima,
        "initial_links": records[0]["links"],
        "epistemic_limits": [
            "The 3x2 Stiefel frame Q_a is the oriented tangent frame of a rigid panel; it is not an invertible 2x2 coframe on a common fibre chart.",
            "The shortest-geodesic normal transport is a canonical Levi-Civita connection on the unit normal sphere, not a mechanically selected HEUREKA hinge law.",
            "The three antipodal panel pairs force the first-half ambient transport to square to identity; the resulting C6 holonomy is trivial.",
            "A trivial loop holonomy does not prove that every local connection coefficient vanishes in every frame.",
            "The Gray parameter is pseudo-arclength, not physical time.",
            "This rank-two bundle construction does not define a Cartan torsion component T^i_jk.",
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
