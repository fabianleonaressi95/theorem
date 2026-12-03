"""Candidate geometric transport on Jitterbug point-joint contacts.

For each panel contact at joint x, use the unit ray from x to each panel
centroid. The unique shortest-arc SO(3) rotation carrying the source ray to
the target ray defines an ambient-space link transporter. This is a declared
geometric convention, not a measured hinge law or a derived physical
constitutive connection.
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

from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE


def shortest_arc_rotation(source: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Return the shortest-arc proper rotation mapping unit source to target."""
    a = np.asarray(source, dtype=float)
    b = np.asarray(target, dtype=float)
    a = a / np.linalg.norm(a)
    b = b / np.linalg.norm(b)
    v = np.cross(a, b)
    c = float(np.clip(a @ b, -1.0, 1.0))
    s = float(np.linalg.norm(v))
    if c < -1.0 + 1e-10:
        raise ValueError("shortest-arc transporter is ambiguous for antipodal rays")
    if s < 1e-14:
        return np.eye(3)
    K = np.array([[0.0, -v[2], v[1]],
                  [v[2], 0.0, -v[0]],
                  [-v[1], v[0], 0.0]])
    return np.eye(3) + K + (K @ K) / (1.0 + c)


def rotation_angle(R: np.ndarray) -> float:
    return float(np.arccos(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0)))


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    incidence = panel_incidence()
    labels = [tuple(x) for x in field["labels"]]
    label_index = {label: i for i, label in enumerate(labels)}
    panel_vertices = {tuple(k): tuple(v) for k, v in incidence["panel_vertices"].items()}
    vertices = field["vertices"]
    centroids = field["centroids"]

    records = []
    products = []
    max_mapping_residual = 0.0
    max_orthogonality = 0.0
    max_determinant_error = 0.0
    min_ray_dot = 1.0

    for k, config in enumerate(vertices):
        product_matrix = np.eye(3)
        for i, a in enumerate(VESICA_CYCLE):
            b = VESICA_CYCLE[(i + 1) % len(VESICA_CYCLE)]
            ia, ib = label_index[tuple(a)], label_index[tuple(b)]
            shared = sorted(set(panel_vertices[tuple(a)]) & set(panel_vertices[tuple(b)]))
            if len(shared) != 1:
                raise AssertionError(f"Expected one point joint for {a}, {b}; got {shared}")
            x = config[int(shared[0])]
            ra = centroids[k, ia] - x
            rb = centroids[k, ib] - x
            na, nb = ra / np.linalg.norm(ra), rb / np.linalg.norm(rb)
            dot = float(na @ nb)
            min_ray_dot = min(min_ray_dot, dot)
            U = shortest_arc_rotation(na, nb)
            max_mapping_residual = max(max_mapping_residual, float(np.linalg.norm(U @ na - nb)))
            max_orthogonality = max(max_orthogonality, float(np.linalg.norm(U.T @ U - np.eye(3))))
            max_determinant_error = max(max_determinant_error, abs(float(np.linalg.det(U)) - 1.0))
            # Column-vector convention: apply U_ab first, then the next link;
            # therefore compose by left multiplication along the path.
            product_matrix = U @ product_matrix
            if k == 0:
                records.append({
                    "from_panel": list(a),
                    "to_panel": list(b),
                    "shared_joint_id": int(shared[0]),
                    "ray_dot": dot,
                    "link_rotation_angle_rad": rotation_angle(U),
                })
        products.append(product_matrix)

    # Comparator: use one deterministic panel-edge ray at each joint.
    # This is intentionally a different, label-dependent local choice and
    # demonstrates that point-joint incidence alone does not select a ray.
    edge_products = []
    edge_mapping_residual = 0.0
    edge_min_dot = 1.0
    for k, config in enumerate(vertices):
        edge_product = np.eye(3)
        for i, a in enumerate(VESICA_CYCLE):
            b = VESICA_CYCLE[(i + 1) % len(VESICA_CYCLE)]
            ia, ib = label_index[tuple(a)], label_index[tuple(b)]
            joint = int(next(iter(set(panel_vertices[tuple(a)]) & set(panel_vertices[tuple(b)]))))
            xa = min(v for v in panel_vertices[tuple(a)] if v != joint)
            xb = min(v for v in panel_vertices[tuple(b)] if v != joint)
            ea = config[xa] - config[joint]
            eb = config[xb] - config[joint]
            na, nb = ea / np.linalg.norm(ea), eb / np.linalg.norm(eb)
            edge_min_dot = min(edge_min_dot, float(na @ nb))
            Uedge = shortest_arc_rotation(na, nb)
            edge_mapping_residual = max(edge_mapping_residual,
                                         float(np.linalg.norm(Uedge @ na - nb)))
            edge_product = Uedge @ edge_product
        edge_products.append(edge_product)

    edge_angles = np.array([rotation_angle(P) for P in edge_products])
    angles = np.array([rotation_angle(P) for P in products])
    axes = []
    for P in products:
        angle = rotation_angle(P)
        if angle < 1e-10:
            axes.append([0.0, 0.0, 0.0])
        else:
            axis = np.array([P[2, 1] - P[1, 2],
                             P[0, 2] - P[2, 0],
                             P[1, 0] - P[0, 1]]) / (2.0 * np.sin(angle))
            axes.append((axis / np.linalg.norm(axis)).tolist())

    accepted = (
        max_mapping_residual < 1e-8
        and max_orthogonality < 1e-8
        and max_determinant_error < 1e-8
        and min_ray_dot > -1.0 + 1e-10
        and len(products) == len(vertices)
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "connection_candidate": "SHORTEST_ARC_CENTROID_RAY_TRANSPORT",
        "definition": "At each shared point joint x, U_ab is the shortest-arc SO(3) rotation mapping normalize(c_a-x) to normalize(c_b-x), where c_a,c_b are the two incident panel centroids.",
        "epistemic_status": "GEOMETRIC_CONVENTION_CANDIDATE_NOT_A_DERIVED_PHYSICAL_HINGE_LAW",
        "parameters": {"ds": ds, "path_samples": int(len(vertices))},
        "link_records_at_initial_configuration": records,
        "residuals": {
            "max_ray_mapping": max_mapping_residual,
            "max_rotation_orthogonality": max_orthogonality,
            "max_rotation_determinant_error": max_determinant_error,
            "minimum_source_target_ray_dot": min_ray_dot,
        },
        "alternative_edge_ray_comparator": {
            "definition": "At each contact, choose the lowest-index non-joint vertex in each incident panel and map the two resulting joint-to-vertex edge rays by the shortest-arc rotation. This is label-dependent and is included only as a noncanonical comparator.",
            "angle_rad_initial": float(edge_angles[0]),
            "angle_rad_max": float(edge_angles.max()),
            "angle_rad_final": float(edge_angles[-1]),
            "max_difference_from_centroid_ray_angle_rad": float(np.max(np.abs(edge_angles - angles))),
            "minimum_source_target_ray_dot": edge_min_dot,
            "max_ray_mapping_residual": edge_mapping_residual,
        },
        "cycle_holonomy_candidate": {
            "angle_rad_min": float(angles.min()),
            "angle_rad_max": float(angles.max()),
            "angle_rad_initial": float(angles[0]),
            "angle_rad_final": float(angles[-1]),
            "max_step_angle_change_rad": float(np.max(np.abs(np.diff(angles)))) if len(angles) > 1 else 0.0,
            "axis_initial": axes[0],
            "axis_final": axes[-1],
            "not_a_telescoping_identity": True,
        },
        "interpretation": [
            "The link rotations are defined from joint-centroid rays, independently of panel-frame gauge rotations.",
            "Their cycle product is a candidate geometric holonomy and need not telescope.",
            "This construction is not selected by the point-joint mechanics alone; it is a reproducible candidate transport convention.",
            "A physical Cartan connection requires an independently justified kinematic, variational, or constitutive principle."
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit(ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if result["status"] != "PASS":
        raise SystemExit("candidate joint transport audit failed")


if __name__ == "__main__":
    main()
