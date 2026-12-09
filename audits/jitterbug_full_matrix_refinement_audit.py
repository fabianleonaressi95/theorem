"""Whole nine-loop inductance-matrix refinement audit.

Separates source-circle and receiver-triangle geometric refinement while
holding the Jitterbug frame sequence fixed. The matrix is assembled with the
opt-in self and near-mutual quadrature corrections. This is a finite-level
numerical convergence study, not a proof of continuum convergence/passivity.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from time import perf_counter

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_nine_loop_mutual_inductance import build_nine_loop_run


def entrywise_matrix_diagnostics(reference, candidate, *, top_k=12):
    """Locate the largest matrix-entry changes, separating self and mutual terms.

    Symmetric pairs are reported once (i <= j). Relative changes use a
    global scale floor so entries close to zero do not dominate by division
    noise. Frame maxima retain the frame index of the largest absolute pair
    change; indices are zero-based because physical loop labels are not
    encoded in the assembled matrix.
    """
    a = np.asarray(reference, dtype=float)
    b = np.asarray(candidate, dtype=float)
    if a.shape != b.shape or a.ndim != 3 or a.shape[1] != a.shape[2]:
        raise ValueError("matrix sequences must have matching (frame,n,n) shapes")
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError("matrix sequences must be finite")
    if not isinstance(top_k, int) or top_k < 1:
        raise ValueError("top_k must be a positive integer")

    delta = b - a
    n = a.shape[1]
    scale = max(float(np.max(np.abs(a))), float(np.max(np.abs(b))), np.finfo(float).tiny)
    floor = scale * 1e-12
    entries = []
    for i in range(n):
        for j in range(i, n):
            abs_by_frame = np.abs(delta[:, i, j])
            frame_idx = int(np.argmax(abs_by_frame))
            max_abs = float(abs_by_frame[frame_idx])
            denom = np.maximum(np.maximum(np.abs(a[:, i, j]), np.abs(b[:, i, j])), floor)
            rel_by_frame = abs_by_frame / denom
            entries.append({
                "i": i, "j": j,
                "kind": "self_diagonal" if i == j else "mutual_off_diagonal",
                "maximum_absolute_change_H": max_abs,
                "maximum_relative_change_with_global_floor": float(np.max(rel_by_frame)),
                "frame_of_maximum_absolute_change": frame_idx,
                "reference_value_at_maximum_H": float(a[frame_idx, i, j]),
                "candidate_value_at_maximum_H": float(b[frame_idx, i, j]),
            })
    entries.sort(key=lambda item: item["maximum_absolute_change_H"], reverse=True)
    diagonal = [item for item in entries if item["kind"] == "self_diagonal"]
    mutual = [item for item in entries if item["kind"] == "mutual_off_diagonal"]

    frame_maxima = []
    for frame_idx in range(a.shape[0]):
        frame_delta = np.abs(delta[frame_idx])
        upper = np.triu(frame_delta)
        flat_idx = int(np.argmax(upper))
        i, j = np.unravel_index(flat_idx, upper.shape)
        frame_maxima.append({
            "frame": frame_idx, "i": int(i), "j": int(j),
            "kind": "self_diagonal" if i == j else "mutual_off_diagonal",
            "maximum_absolute_change_H": float(upper[i, j]),
        })

    def group_summary(items):
        if not items:
            return {"entry_count": 0, "maximum_absolute_change_H": 0.0,
                    "maximum_relative_change_with_global_floor": 0.0}
        return {
            "entry_count": len(items),
            "maximum_absolute_change_H": max(x["maximum_absolute_change_H"] for x in items),
            "maximum_relative_change_with_global_floor": max(x["maximum_relative_change_with_global_floor"] for x in items),
        }

    return {
        "symmetric_pairs_counted_once": True,
        "index_convention": "zero-based matrix loop indices; physical loop labels not supplied by assembler",
        "relative_change_denominator_floor_H": float(floor),
        "diagonal_self_terms": group_summary(diagonal),
        "off_diagonal_mutual_terms": group_summary(mutual),
        "top_changed_entries": entries[:top_k],
        "per_frame_maximum_changed_entry": frame_maxima,
    }


def matrix_difference(reference, candidate):
    """Return scale-aware full-matrix and spectral comparison metrics."""
    a = np.asarray(reference, dtype=float)
    b = np.asarray(candidate, dtype=float)
    if a.shape != b.shape or a.ndim != 3 or a.shape[1] != a.shape[2]:
        raise ValueError("matrix sequences must have matching (frame,n,n) shapes")
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError("matrix sequences must be finite")
    delta = b - a
    scale = max(float(np.linalg.norm(a.ravel())), np.finfo(float).tiny)
    entry_scale = np.maximum(np.abs(a), np.finfo(float).tiny)
    rel_entry = np.abs(delta) / entry_scale
    eig_a = np.linalg.eigvalsh(a)
    eig_b = np.linalg.eigvalsh(b)
    eig_scale = np.maximum(np.abs(eig_a), np.finfo(float).tiny)
    return {
        "relative_frobenius_change": float(np.linalg.norm(delta.ravel()) / scale),
        "maximum_absolute_entry_change_H": float(np.max(np.abs(delta))),
        "maximum_entrywise_relative_change": float(np.max(rel_entry)),
        "minimum_eigenvalue_reference_H": float(np.min(eig_a)),
        "minimum_eigenvalue_candidate_H": float(np.min(eig_b)),
        "maximum_relative_eigenvalue_change": float(np.max(np.abs(eig_b-eig_a) / eig_scale)),
        "reference_positive_semidefinite_at_sampled_frames": bool(np.min(eig_a) >= -1e-12 * max(np.max(np.abs(eig_a)), 1e-30)),
        "candidate_positive_semidefinite_at_sampled_frames": bool(np.min(eig_b) >= -1e-12 * max(np.max(np.abs(eig_b)), 1e-30)),
        "entrywise_diagnostics": entrywise_matrix_diagnostics(a, b),
    }


def run_full_matrix_refinement_audit(
    *, ds=0.48, source_segments=(64, 128),
    receiver_subdivisions=(2, 4), core_radius_m=2e-4,
    source_turns=1, receiver_turns=1,
    accurate_self_quadrature=True,
    accurate_near_mutual_quadrature=True,
):
    """Run a 2x2 refinement grid and compare every entry at every frame."""
    source_levels = tuple(int(x) for x in source_segments)
    receiver_levels = tuple(int(x) for x in receiver_subdivisions)
    if len(source_levels) != 2 or not (32 <= source_levels[0] < source_levels[1]):
        raise ValueError("source_segments must be two increasing values >= 32")
    if len(receiver_levels) != 2 or not (1 <= receiver_levels[0] < receiver_levels[1]):
        raise ValueError("receiver_subdivisions must be two increasing positive values")
    if not np.isfinite(ds) or ds <= 0 or not np.isfinite(core_radius_m) or core_radius_m <= 0:
        raise ValueError("ds and core_radius_m must be finite and positive")

    runs = {}
    for ns in source_levels:
        for nr in receiver_levels:
            key = f"source_{ns}_receiver_{nr}"
            started = perf_counter()
            report = build_nine_loop_run(
                ds=float(ds), source_segments=ns,
                subdivisions_per_triangle_edge=nr,
                source_turns=int(source_turns), receiver_turns=int(receiver_turns),
                core_radius_m=float(core_radius_m),
                include_inductance_matrices=True,
                accurate_self_quadrature=bool(accurate_self_quadrature),
                accurate_near_mutual_quadrature=bool(accurate_near_mutual_quadrature),
            )
            elapsed = perf_counter() - started
            matrices = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
            runs[key] = {
                "source_segments": ns,
                "receiver_subdivisions_per_edge": nr,
                "wall_time_s": float(elapsed),
                "matrices_H": matrices,
                "report": report,
            }

    coarse = runs[f"source_{source_levels[0]}_receiver_{receiver_levels[0]}"]
    source_refined = runs[f"source_{source_levels[1]}_receiver_{receiver_levels[0]}"]
    receiver_refined = runs[f"source_{source_levels[0]}_receiver_{receiver_levels[1]}"]
    joint_refined = runs[f"source_{source_levels[1]}_receiver_{receiver_levels[1]}"]

    comparisons = {
        "source_refinement_only": matrix_difference(coarse["matrices_H"], source_refined["matrices_H"]),
        "receiver_refinement_only": matrix_difference(coarse["matrices_H"], receiver_refined["matrices_H"]),
        "joint_refinement": matrix_difference(coarse["matrices_H"], joint_refined["matrices_H"]),
        "source_refinement_after_receiver_refinement": matrix_difference(receiver_refined["matrices_H"], joint_refined["matrices_H"]),
        "receiver_refinement_after_source_refinement": matrix_difference(source_refined["matrices_H"], joint_refined["matrices_H"]),
    }

    compact_runs = {}
    for key, item in runs.items():
        compact_runs[key] = {
            "source_segments": item["source_segments"],
            "receiver_subdivisions_per_edge": item["receiver_subdivisions_per_edge"],
            "wall_time_s": item["wall_time_s"],
            "frames": int(item["matrices_H"].shape[0]),
            "matrix_dimension": int(item["matrices_H"].shape[1]),
            "minimum_eigenvalue_over_frames_H": float(np.min(np.linalg.eigvalsh(item["matrices_H"]))),
            "maximum_energy_balance_residual": float(item["report"]["energy"]["relative_balance_residual"]),
        }

    return {
        "title": "Jitterbug full nine-loop inductance-matrix refinement audit",
        "status": "FINITE-LEVEL NUMERICAL REFINEMENT STUDY; not a continuum theorem",
        "method": {
            "ds": float(ds),
            "core_radius_m": float(core_radius_m),
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "self_quadrature_enabled": bool(accurate_self_quadrature),
            "near_mutual_quadrature_enabled": bool(accurate_near_mutual_quadrature),
            "comparison_scope": "all 81 entries of the symmetric 9x9 inductance matrix at every common Jitterbug frame",
            "frame_alignment": "identical ds and kinematic path; no interpolation between frames",
            "limitations": [
                "finite two-level refinement grid only",
                "adaptive order-to-order convergence is not a rigorous quadrature error bound",
                "finite-core regularized filament model; conductor cross-section, leads and crossovers omitted",
                "sampled nonnegative eigenvalues do not prove continuum passivity",
                "one- and low-turn settings are geometric audit settings, not apparatus predictions",
            ],
        },
        "runs": compact_runs,
        "comparisons": comparisons,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.48)
    parser.add_argument("--source-segments", type=int, nargs=2, default=(64, 128))
    parser.add_argument("--receiver-subdivisions", type=int, nargs=2, default=(2, 4))
    parser.add_argument("--core-radius-m", type=float, default=2e-4)
    parser.add_argument("--disable-accurate-self-quadrature", action="store_true", help="Keep self terms on the baseline quadrature while auditing mutual-pair refinement")
    args = parser.parse_args()
    result = run_full_matrix_refinement_audit(
        ds=args.ds, source_segments=tuple(args.source_segments),
        receiver_subdivisions=tuple(args.receiver_subdivisions),
        core_radius_m=args.core_radius_m,
        accurate_self_quadrature=not args.disable_accurate_self_quadrature,
    )
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
