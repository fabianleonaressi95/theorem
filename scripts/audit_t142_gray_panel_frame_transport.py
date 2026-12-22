#!/usr/bin/env python3
"""Transport the T142 Vesica C6 panel labels along the full Gray Jitterbug path.

The discrete T101/T142 label correspondence is exact.  The panel frames along
the Gray pseudo-arclength path are numerical.  Measured opposite-circle phases
are deliberately not converted into Gray parameter or physical time.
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

from audits.jitterbug_panel_frames import (
    build_panel_frame_field,
    panel_incidence,
)
from audits.jitterbug_gray_kinematics import measure_gamma, reference_angles
from scripts.audit_t101_trigram_to_jitterbug_panel_frames import (
    T142_TRIGRAM_LABELS,
    panel_label_from_trigram,
)

TOL = 1e-8


def _rotation_angle(R: np.ndarray) -> float:
    value = np.clip((float(np.trace(R)) - 1.0) / 2.0, -1.0, 1.0)
    return float(np.arccos(value))


def audit(ds: float = 0.05) -> dict:
    """Audit the six-state C6 restriction and all eight frames along Gray's path."""
    if not (0.0 < ds <= 0.05):
        raise ValueError("ds must lie in (0, 0.05]")

    incidence = panel_incidence()
    field = build_panel_frame_field(ds=ds)
    W = field["vertices"]
    rotations = field["rotations"]
    centroids = field["centroids"]
    labels = [tuple(x) for x in field["labels"]]
    triangles = field["triangles"]

    trigram_to_panel = {
        t: panel_label_from_trigram(t) for t in range(8)
    }
    if set(trigram_to_panel.values()) != set(labels):
        raise ArithmeticError("T101 trigram labels do not biject onto the eight panel frames")

    cycle = list(T142_TRIGRAM_LABELS)
    cycle_panels = [trigram_to_panel[t] for t in cycle]
    selected = set(cycle_panels)
    omitted = sorted(set(labels) - selected)

    # Reconstruct the panel-contact graph from shared Jitterbug vertices.
    panel_vertices = {
        tuple(k): set(v) for k, v in incidence["panel_vertices"].items()
    }
    adjacency = {
        a: {b for b in labels if b != a and panel_vertices[a] & panel_vertices[b]}
        for a in labels
    }
    cycle_edges = [
        (cycle_panels[i], cycle_panels[(i + 1) % 6]) for i in range(6)
    ]
    cycle_edge_ok = all(
        b in adjacency[a] and a in adjacency[b] for a, b in cycle_edges
    )
    induced_edges = [
        (a, b) for a in cycle_panels for b in adjacency[a]
        if b in selected and labels.index(a) < labels.index(b)
    ]
    induced_is_c6 = cycle_edge_ok and len(induced_edges) == 6 and all(
        len(adjacency[a] & selected) == 2 for a in cycle_panels
    )

    orth_errors, det_errors, rigidity_errors = [], [], []
    for k in range(len(W)):
        for j, eps in enumerate(labels):
            R = rotations[k, j]
            orth_errors.append(float(np.linalg.norm(R.T @ R - np.eye(3), ord="fro")))
            det_errors.append(abs(float(np.linalg.det(R)) - 1.0))
            P = W[k, list(triangles[eps])]
            side_lengths = [
                np.linalg.norm(P[(i + 1) % 3] - P[i]) for i in range(3)
            ]
            rigidity_errors.extend(abs(float(x) - 1.0) for x in side_lengths)

    # Relative rotations are temporal increments for each rigid panel, not
    # hinge-connection holonomies between different panels.
    temporal_angles = []
    centroid_steps = []
    for k in range(len(W) - 1):
        centroid_steps.extend(
            np.linalg.norm(centroids[k + 1, j] - centroids[k, j])
            for j in range(8)
        )
        for j in range(8):
            delta = rotations[k + 1, j] @ rotations[k, j].T
            temporal_angles.append(_rotation_angle(delta))

    refs = reference_angles(W[0], triangles)
    gamma_samples = [
        measure_gamma(W[k], triangles, refs) for k in range(len(W))
    ]
    gamma_plus = [float(x[1]) for x in gamma_samples]
    gamma_minus = [float(x[-1]) for x in gamma_samples]

    sample_indices = sorted(set((0, len(W) // 2, len(W) - 1)))
    frame_checkpoints = []
    for t in range(8):
        eps = trigram_to_panel[t]
        j = labels.index(eps)
        frame_checkpoints.append({
            "trigram": t,
            "panel_sign_triple": list(eps),
            "checkpoints": [
                {
                    "path_index": int(k),
                    "centroid": centroids[k, j].tolist(),
                    "rotation_SO3": rotations[k, j].tolist(),
                }
                for k in sample_indices
            ],
        })

    max_orth = max(orth_errors)
    max_det = max(det_errors)
    max_rigidity = max(rigidity_errors)
    passed = (
        induced_is_c6
        and len(omitted) == 2
        and max_orth < TOL
        and max_det < TOL
        and max_rigidity < TOL
        and len(W) >= 2
    )

    return {
        "audit": "T142_T101_TO_GRAY_EIGHT_PANEL_FRAME_TRANSPORT",
        "status": "PASS" if passed else "FAIL",
        "classification": {
            "T101_trigram_to_panel_labels": "EXACT_BIJECTION",
            "T142_six_state_restriction": "EXACT_INDUCED_C6",
            "panel_frames_along_Gray_path": "NUMERICALLY_CONTINUED",
            "Gray_parameter": "PSEUDO_ARCLENGTH_NOT_PHYSICAL_TIME",
            "T101_measured_circle_phases_to_Gray_parameter": "OPEN_NOT_INFERRED",
            "cross_panel_hinge_connection_holonomy": "NOT_CLAIMED",
        },
        "counts": {
            "trigrams": 8,
            "panels": len(labels),
            "T142_selected_panels": len(selected),
            "omitted_antipodal_panels": len(omitted),
            "Gray_path_samples": int(len(W)),
            "panel_frame_samples": int(len(W) * 8),
            "panel_contact_edges_in_induced_C6": len(induced_edges),
        },
        "T142_cycle": {
            "trigram_order": cycle,
            "panel_order": [list(x) for x in cycle_panels],
            "omitted_panel_pair": [list(x) for x in omitted],
            "induced_subgraph_is_C6": induced_is_c6,
            "antipode_XOR7_matches_panel_negation": all(
                trigram_to_panel[t ^ 7] == tuple(-x for x in trigram_to_panel[t])
                for t in range(8)
            ),
        },
        "Gray_path": {
            "parameter": "pseudo-arclength",
            "max_centroid_step": float(max(centroid_steps, default=0.0)),
            "max_panel_rotation_step_rad": float(max(temporal_angles, default=0.0)),
            "gamma_plus_range_rad": [min(gamma_plus), max(gamma_plus)],
            "gamma_minus_range_rad": [min(gamma_minus), max(gamma_minus)],
            "endpoint_vertex_min_separation": float(
                np.min(np.linalg.norm(
                    W[-1][:, None, :] - W[-1][None, :, :], axis=-1)
                + np.eye(W.shape[1]) * 1e9)
            ),
        },
        "residuals": {
            "max_SO3_orthogonality_frobenius": max_orth,
            "max_SO3_determinant_error": max_det,
            "max_rigid_panel_edge_error": max_rigidity,
        },
        "eight_panel_frame_checkpoints": frame_checkpoints,
        "interpretation": (
            "The exact T142 C6 is followed as a six-panel subgraph inside the "
            "eight-panel contact cube. All eight right-handed panel frames are "
            "continued numerically along the existing Gray constraint path. "
            "The two omitted panels remain present and are tracked as well. "
            "This is a discrete-label-to-numerical-frame bridge, not a derivation "
            "of a continuous map from the two measured T101 circle phases to "
            "Gray pseudo-arclength, Jitterbug theta/gamma, or physical time."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.05)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if report["status"] != "PASS":
        raise SystemExit("T142-to-Gray panel frame transport audit failed")


if __name__ == "__main__":
    main()
