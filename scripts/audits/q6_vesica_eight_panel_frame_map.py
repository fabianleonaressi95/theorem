#!/usr/bin/env python3
"""Issue #398: explicit eight-panel frames and a typed phase-label crosswalk.

The geometry is reconstructed by the repository's Stachel HEUREKA M_O model.
The eight trigram labels are matched to sign-triple panel labels by a declared
bit convention. This is a combinatorial candidate correspondence, NOT a
derived physical phase transport and NOT a six-sector-to-eight-panel bijection.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct

TOL = 1e-9


def panel_label(trigram: int) -> tuple[int, int, int]:
    """Encode t in {0,...,7} as eps_i=(-1)^bit_i, with bit 0 mapped to +1."""
    if not 0 <= trigram < 8:
        raise ValueError("trigram label must be in {0,...,7}")
    return tuple(1 if not (trigram & (1 << i)) else -1 for i in range(3))


def panel_index(label: tuple[int, int, int]) -> int:
    if len(label) != 3 or any(x not in (-1, 1) for x in label):
        raise ValueError("panel label must be a sign triple")
    return sum((0 if x == 1 else 1) << i for i, x in enumerate(label))


def _frame(vertices: np.ndarray) -> np.ndarray:
    """Right-handed homogeneous panel frame: centroid, first edge, normal."""
    p0, p1, p2 = vertices
    e1 = p1 - p0
    e1 = e1 / np.linalg.norm(e1)
    n = np.cross(p1 - p0, p2 - p0)
    n = n / np.linalg.norm(n)
    e2 = np.cross(n, e1)
    e2 = e2 / np.linalg.norm(e2)
    R = np.column_stack((e1, e2, n))
    F = np.eye(4)
    F[:3, :3] = R
    F[:3, 3] = vertices.mean(axis=0)
    return F


def audit(t: float = 0.5, trigram_phases: list[float] | None = None) -> dict:
    if not 0.0 < t < 1.0:
        raise ValueError("t must lie strictly between 0 and 1")
    if trigram_phases is not None:
        if len(trigram_phases) != 8 or not all(math.isfinite(float(x)) for x in trigram_phases):
            raise ValueError("trigram_phases must contain eight finite radians")

    source = reconstruct(float(t))
    if source["status"] != "PASS":
        raise AssertionError("underlying Stachel reconstruction did not pass")

    geometry = source["face_geometry"]
    labels = sorted((tuple(ast.literal_eval(k)) for k in geometry), key=panel_index)
    frames = {label: _frame(np.asarray(geometry[str(list(label))]["vertices"], dtype=float))
              for label in labels}

    side_errors = []
    frame_errors = []
    for label in labels:
        vertices = np.asarray(geometry[str(list(label))]["vertices"], dtype=float)
        side_errors.extend(abs(float(np.linalg.norm(vertices[(i + 1) % 3] - vertices[i])) - 1.0)
                           for i in range(3))
        F = frames[label]
        R = F[:3, :3]
        frame_errors.extend([
            float(np.max(np.abs(R.T @ R - np.eye(3)))),
            abs(float(np.linalg.det(R)) - 1.0),
        ])

    hinges = []
    for j, joint in enumerate(source["joints"]):
        a, b = (tuple(x) for x in joint["incident_faces"])
        Fa, Fb = frames[a], frames[b]
        hinges.append({
            "hinge_id": j,
            "octahedron_edge": joint["octahedron_edge"],
            "panel_labels": [list(a), list(b)],
            "shared_joint_point": joint["point"],
            "relative_frame_b_in_a": (np.linalg.inv(Fa) @ Fb).tolist(),
            "normal_angle_rad": joint["axis_angle_rad"],
        })

    phase_rows = []
    for trigram in range(8):
        label = panel_label(trigram)
        row = {
            "trigram_label": trigram,
            "panel_sign_triple": list(label),
            "inverse_label": panel_index(label),
            "correspondence_type": "CANDIDATE_COMBINATORIAL_LABEL_BIJECTION",
        }
        if trigram_phases is not None:
            row["phase_rad"] = float(trigram_phases[trigram])
        phase_rows.append(row)

    pairs = [tuple(sorted(tuple(x) for x in h["panel_labels"])) for h in hinges]
    unique_pairs = len(set(pairs))
    max_side_error = max(side_errors)
    max_frame_error = max(frame_errors)
    passed = (
        len(labels) == 8 and len(hinges) == 12 and unique_pairs == 12
        and sorted(panel_index(x) for x in labels) == list(range(8))
        and max_side_error < TOL and max_frame_error < TOL
    )

    return {
        "status": "PASS_EXACT_INCIDENCE_NUMERIC_FRAMES_PHASE_TRANSPORT_OPEN" if passed else "FAIL",
        "model": "Stachel HEUREKA M_O octahedral reconstruction",
        "parameter": {"t": float(t), "normalization": "unit panel edge"},
        "counts": {
            "panels": len(labels),
            "panel_vertices": 3,
            "hinge_vertices": 12,
            "binary_DAP_hinges": len(hinges),
            "panel_hinge_incidence_count": 2 * len(hinges),
            "distinct_panel_pairs": unique_pairs,
        },
        "panel_frames": [
            {"panel_label": list(label), "trigram_label": panel_index(label),
             "vertices": geometry[str(list(label))]["vertices"],
             "frame_world": frames[label].tolist()}
            for label in labels
        ],
        "hinge_incidence": hinges,
        "phase_label_crosswalk": phase_rows,
        "six_sector_boundary": {
            "status": "OPEN",
            "statement": "The six planar Vesica/hexagram sectors are not identified bijectively with the eight 3D panels.",
            "required_next_step": "derive a geometric incidence/covering relation from the T098/T101 phase domain and the panel hinge graph; do not infer it from cardinalities."
        },
        "residuals": {
            "max_panel_side_length_error": max_side_error,
            "max_frame_orthogonality_error": max_frame_error,
        },
        "epistemic_status": {
            "panel_and_hinge_incidence": "EXACT_COMBINATORIAL_FROM_SIGN_TRIPLE_MODEL",
            "panel_frames": "NUMERICALLY_RECONSTRUCTED_FROM_STACHEL_ANALYTIC_MODEL",
            "eight_trigram_label_bijection": "CANDIDATE_COMBINATORIAL_CONVENTION",
            "physical_phase_transport": "OPEN",
            "Gray_path_frame_continuation": "OPEN",
            "six_sector_to_eight_panel_map": "OPEN",
        },
        "source_audit_status": source["status"],
        "warnings": [
            "The bit-to-sign map is a declared label convention, not a theorem identifying measured trigram phase with mechanical panel rotation.",
            "The Stachel M_O frame family is not by itself a proof of global Gray-path continuation or physical linkage realization.",
            "No Vesica phase, gradient-polar angle, pentagonal alpha, Jitterbug theta, or Jitterbug gamma variables are equated."
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=0.5)
    parser.add_argument("--phases", type=Path, help="optional JSON array of eight trigram phases in radians")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    phases = json.loads(args.phases.read_text(encoding="utf-8")) if args.phases else None
    result = audit(args.t, phases)
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
