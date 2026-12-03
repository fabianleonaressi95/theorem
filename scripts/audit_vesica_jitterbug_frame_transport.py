"""Numerical 3D frame/contact audit for the Vesica C6 panel cycle.

This audit uses the actual Gray-continuation panel frames. Since adjacent
Jitterbug panels share a point joint (not a common edge), it does not invent
a hinge axis or a physical hinge connection. It reports relative frame
rotations and explicitly labels the ordered cycle product as a telescoping
frame-gauge identity, not physical curvature.
"""
from __future__ import annotations

import json
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np

from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE, OMITTED_ANTIPODAL_PAIR


def rotation_angle(R: np.ndarray) -> float:
    c = np.clip((float(np.trace(R)) - 1.0) / 2.0, -1.0, 1.0)
    return float(np.arccos(c))


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    incidence = panel_incidence()
    labels = [tuple(x) for x in field["labels"]]
    label_index = {label: i for i, label in enumerate(labels)}
    panel_vertices = {tuple(k): tuple(v) for k, v in incidence["panel_vertices"].items()}
    vertices = field["vertices"]
    rotations = field["rotations"]
    centroids = field["centroids"]

    edge_records = []
    max_joint_position_residual = 0.0
    max_relative_rotation_orthogonality = 0.0
    max_relative_rotation_determinant_error = 0.0
    cycle_product_residuals = []
    relative_frame_angles = []
    temporal_relative_angles = []

    for i, a in enumerate(VESICA_CYCLE):
        b = VESICA_CYCLE[(i + 1) % len(VESICA_CYCLE)]
        ia, ib = label_index[tuple(a)], label_index[tuple(b)]
        shared = sorted(set(panel_vertices[tuple(a)]) & set(panel_vertices[tuple(b)]))
        if len(shared) != 1:
            raise AssertionError(f"Expected one shared point joint for {a}, {b}; got {shared}")
        joint = int(shared[0])

        pair_angles = []
        pair_temporal_angles = []
        pair_joint_residuals = []
        # Reconstruct the common joint independently from each panel rigid frame.
        local_a = rotations[0, ia].T @ (vertices[0, joint] - centroids[0, ia])
        local_b = rotations[0, ib].T @ (vertices[0, joint] - centroids[0, ib])

        for k in range(len(vertices)):
            Ra, Rb = rotations[k, ia], rotations[k, ib]
            Uab = Ra.T @ Rb
            pair_angles.append(rotation_angle(Uab))
            max_relative_rotation_orthogonality = max(
                max_relative_rotation_orthogonality,
                float(np.linalg.norm(Uab.T @ Uab - np.eye(3))),
            )
            max_relative_rotation_determinant_error = max(
                max_relative_rotation_determinant_error,
                abs(float(np.linalg.det(Uab)) - 1.0),
            )
            # Compare two independent rigid-frame reconstructions of the shared joint.
            pa = centroids[k, ia] + rotations[k, ia] @ local_a
            pb = centroids[k, ib] + rotations[k, ib] @ local_b
            residual = float(np.linalg.norm(pa - pb))
            pair_joint_residuals.append(residual)
            max_joint_position_residual = max(max_joint_position_residual, residual)
            if k + 1 < len(vertices):
                Ua_next = rotations[k + 1, ia].T @ rotations[k + 1, ib]
                pair_temporal_angles.append(rotation_angle(Ua_next @ Uab.T))

        edge_records.append({
            "from_panel": list(a),
            "to_panel": list(b),
            "shared_joint_id": joint,
            "shared_joint_count": len(shared),
            "relative_frame_angle_rad_range": [
                float(min(pair_angles)), float(max(pair_angles))
            ],
            "max_temporal_change_of_relative_frame_rad": (
                float(max(pair_temporal_angles)) if pair_temporal_angles else 0.0
            ),
            "max_shared_joint_position_residual": float(max(pair_joint_residuals)),
        })
        relative_frame_angles.extend(pair_angles)
        temporal_relative_angles.extend(pair_temporal_angles)

    # Product of U_ab = R_a^T R_b around the ordered cycle telescopes exactly.
    for k in range(len(vertices)):
        product_matrix = np.eye(3)
        for i, a in enumerate(VESICA_CYCLE):
            b = VESICA_CYCLE[(i + 1) % len(VESICA_CYCLE)]
            ia, ib = label_index[tuple(a)], label_index[tuple(b)]
            product_matrix = product_matrix @ (rotations[k, ia].T @ rotations[k, ib])
        cycle_product_residuals.append(float(np.linalg.norm(product_matrix - np.eye(3))))

    omitted = [tuple(x) for x in OMITTED_ANTIPODAL_PAIR]
    omitted_contact_counts = []
    for omitted_label in omitted:
        omitted_contact_counts.append(sum(
            len(set(panel_vertices[omitted_label]) & set(panel_vertices[tuple(selected)])) == 1
            for selected in VESICA_CYCLE
        ))

    accepted = (
        max_joint_position_residual < 1e-8
        and max_relative_rotation_orthogonality < 1e-8
        and max_relative_rotation_determinant_error < 1e-8
        and max(cycle_product_residuals, default=0.0) < 1e-8
        and len(edge_records) == 6
        and omitted_contact_counts == [3, 3]
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "classification": {
            "panel_frames": "numerically reconstructed from actual Gray constraint path",
            "shared_joint_geometry": "exact incidence; common global vertex coordinates",
            "relative_frame_rotations": "numerical and dependent on the documented ordered-triangle frame convention",
            "cycle_product": "FRAME_GAUGE_TELESCOPING_IDENTITY_NOT_PHYSICAL_HOLONOMY",
            "physical_hinge_transport": "NOT_DEFINED: adjacent panels share a point joint, not a common edge",
            "path_parameter": "pseudo-arclength; not physical time",
        },
        "parameters": {"ds": ds, "path_samples": int(len(vertices))},
        "selected_cycle": [list(x) for x in VESICA_CYCLE],
        "selected_contact_edges": edge_records,
        "omitted_antipodal_panels": [
            {"panel": list(p), "contacts_to_selected_cycle": int(n)}
            for p, n in zip(omitted, omitted_contact_counts)
        ],
        "residuals": {
            "max_shared_joint_position": max_joint_position_residual,
            "max_relative_rotation_orthogonality": max_relative_rotation_orthogonality,
            "max_relative_rotation_determinant_error": max_relative_rotation_determinant_error,
            "max_cycle_product_minus_identity": max(cycle_product_residuals, default=0.0),
        },
        "statistics": {
            "relative_frame_angle_rad_min": float(min(relative_frame_angles)),
            "relative_frame_angle_rad_max": float(max(relative_frame_angles)),
            "relative_frame_angle_rad_mean": float(np.mean(relative_frame_angles)),
            "max_step_change_relative_frame_rad": (
                float(max(temporal_relative_angles)) if temporal_relative_angles else 0.0
            ),
        },
        "interpretation": [
            "The six graph contacts are realized as six shared point joints in the reconstructed 3D mechanism.",
            "A point joint does not define a unique hinge axis; no hinge transport is inferred.",
            "The ordered product of frame-to-frame relative rotations is the identity by telescoping and is not evidence of zero physical curvature.",
            "A nontrivial physical connection/holonomy requires an independently specified transport law or connection on the joint data.",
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
        raise SystemExit("Vesica/Jitterbug 3D frame audit failed")


if __name__ == "__main__":
    main()
