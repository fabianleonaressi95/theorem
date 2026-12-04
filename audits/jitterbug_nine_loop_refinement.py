"""Refinement/sensitivity audit for the nine-loop Jitterbug inductance model."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_nine_loop_mutual_inductance import (
    MU0, build_inductance_matrix, triangle_winding,
    receiver_triangles_at_frames,
)
from audits.jitterbug_actual_field_dn import circular_source_segments


def _loops_at_frame(frame, tris, labels, source_radius, source_height,
                    source_segments, triangle_subdivisions):
    points, dl = circular_source_segments(
        source_radius, np.array([0.0, 0.0, source_height]),
        np.array([0.0, 0.0, 1.0]), int(source_segments))
    loops = [(points, dl)]
    for label in labels:
        loops.append(triangle_winding(
            frame[tris[label]], triangle_subdivisions))
    return loops


def _matrix_for(loops, core_radius, source_turns=200, receiver_turns=40):
    return build_inductance_matrix(
        loops, [source_turns] + [receiver_turns] * (len(loops) - 1),
        core_radius)


def relative_frobenius(a, b):
    return float(np.linalg.norm(a - b) / max(np.linalg.norm(b), 1e-30))


def run_refinement_audit(
    edge_length_m=0.1, speed_m_s=0.02, source_radius_m=0.20,
    source_height_m=0.25, core_radius_m=0.005,
):
    """Compare nested quadratures, core radii and Gray-path step sizes.

    Quadrature comparisons use the same initial physical configuration so
    only polygonal integration resolution changes. Core-radius comparisons
    are reported separately because the core is a model regularization
    parameter, not a quadrature resolution. Path-step comparisons report
    arclength/time discretization and frame counts; they do not claim a
    matched-time convergence order.
    """
    base_cfg, tris, labels, _ = receiver_triangles_at_frames(edge_length_m, 0.24)
    frame0 = base_cfg[0]

    quadrature = []
    matrices = []
    for source_n, tri_n in [(64, 3), (128, 6), (256, 12)]:
    for source_n, tri_n in [(128, 6), (256, 12), (512, 24)]:
        loops = _loops_at_frame(
            frame0, tris, labels, source_radius_m, source_height_m,
            source_n, tri_n)
        L = _matrix_for(loops, core_radius_m)
        matrices.append(L)
        quadrature.append({
            "source_segments": source_n,
            "triangle_subdivisions_per_edge": tri_n,
            "minimum_eigenvalue_H": float(np.linalg.eigvalsh(L).min()),
            "max_abs_entry_H": float(np.max(np.abs(L))),
        })
    for i, entry in enumerate(quadrature):
        entry["relative_matrix_difference_to_finest"] = (
            relative_frobenius(matrices[i], matrices[-1]))

    core_sensitivity = []
    for core in [2.0 * core_radius_m, core_radius_m, 0.5 * core_radius_m]:
        L = _matrix_for(
            _loops_at_frame(frame0, tris, labels, source_radius_m,
                            source_height_m, 128, 6), core)
        core_sensitivity.append({
            "core_radius_m": float(core),
            "minimum_eigenvalue_H": float(np.linalg.eigvalsh(L).min()),
            "relative_matrix_difference_to_nominal": None,
            "max_abs_entry_H": float(np.max(np.abs(L))),
        })
    nominal = core_sensitivity[1]
    Lnom = _matrix_for(
        _loops_at_frame(frame0, tris, labels, source_radius_m,
                        source_height_m, 128, 6), core_radius_m)
    for entry, core in zip(core_sensitivity,
                           [2.0 * core_radius_m, core_radius_m,
                            0.5 * core_radius_m]):
        L = _matrix_for(
            _loops_at_frame(frame0, tris, labels, source_radius_m,
                            source_height_m, 128, 6), core)
        entry["relative_matrix_difference_to_nominal"] = (
            relative_frobenius(L, Lnom))

    path_sensitivity = []
    for ds in [0.24, 0.12, 0.06]:
    for ds in [0.06, 0.03, 0.015]:
        _, _, _, arc = receiver_triangles_at_frames(edge_length_m, ds)
        path_sensitivity.append({
            "ds": float(ds),
            "frames": int(len(arc)),
            "path_length_m": float(arc[-1]),
            "duration_at_declared_speed_s": float(arc[-1] / speed_m_s),
        })
    finest_length = path_sensitivity[-1]["path_length_m"]
    for entry in path_sensitivity:
        entry["relative_path_length_difference_to_finest"] = (
            abs(entry["path_length_m"] - finest_length)
            / max(abs(finest_length), 1e-30))

    return {
        "status": "numerical sensitivity audit; not an asymptotic proof",
        "fixed_geometry": {
            "configuration": "initial Gray/Jitterbug frame",
            "edge_length_m": float(edge_length_m),
            "source_radius_m": float(source_radius_m),
            "source_height_m": float(source_height_m),
            "nominal_core_radius_m": float(core_radius_m),
        },
        "quadrature_refinement": quadrature,
        "core_radius_model_sensitivity": core_sensitivity,
        "path_step_sensitivity": path_sensitivity,
        "interpretation": {
            "quadrature": "relative matrix differences compare polygonal Neumann quadrature against the finest sampled resolution",
            "core_radius": "variation is model sensitivity to regularization length, not discretization error",
            "path_step": "path length and duration are compared; no matched-time L(t) convergence claim is made",
            "passivity": "minimum eigenvalues are reported at each quadrature/core setting and must be inspected; not assumed from symmetry",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--core-radius-m", type=float, default=0.005)
    args = parser.parse_args()
    report = run_refinement_audit(core_radius_m=args.core_radius_m)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
