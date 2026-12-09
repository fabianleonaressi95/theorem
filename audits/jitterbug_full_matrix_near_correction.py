"""Paired full-matrix audit of the opt-in near-pair quadrature correction.

This compares the complete moving 9x9 inductance matrix sequence with the
existing midpoint mutual kernel and with the opt-in near-pair correction.
The finest tested discretization is only a numerical reference, not exact
truth. The audit does not establish a continuum limit or a passivity theorem.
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

from audits.jitterbug_nine_loop_mutual_inductance import build_nine_loop_run

DEFAULT_LEVELS = ((64, 3), (96, 4), (128, 6))


def _matrix_blocks(matrix):
    return {
        "source_self": (slice(None), slice(0, 1), slice(0, 1)),
        "source_receiver": (slice(None), slice(0, 1), slice(1, None)),
        "receiver_receiver": (slice(None), slice(1, None), slice(1, None)),
    }


def _relative_norm(delta, reference):
    return float(np.linalg.norm(np.asarray(delta).ravel()) /
                 max(float(np.linalg.norm(np.asarray(reference).ravel())), 1e-30))


def _minimum_eigenvalue(matrix_sequence):
    return float(min(np.linalg.eigvalsh(frame).min()
                     for frame in np.asarray(matrix_sequence, dtype=float)))


def run_full_matrix_near_correction_audit(
    levels=DEFAULT_LEVELS, *, ds=0.24, source_turns=8, receiver_turns=3,
    source_pitch_m=1e-4, receiver_pitch_m=1e-4, core_radius_m=2e-4,
):
    levels = tuple((int(ns), int(nt)) for ns, nt in levels)
    if len(levels) < 2 or len(set(levels)) != len(levels):
        raise ValueError("at least two unique joint refinement levels are required")
    if any(ns < 32 or nt < 1 for ns, nt in levels):
        raise ValueError("source segments must be >=32 and triangle subdivisions >=1")

    paired = {"midpoint": [], "near_corrected": []}
    run_reports = {"midpoint": [], "near_corrected": []}
    for ns, nt in levels:
        for label, enabled in (("midpoint", False), ("near_corrected", True)):
            report = build_nine_loop_run(
                ds=ds, source_segments=ns,
                subdivisions_per_triangle_edge=nt,
                source_turns=source_turns, receiver_turns=receiver_turns,
                source_turn_pitch_m=source_pitch_m,
                receiver_turn_pitch_m=receiver_pitch_m,
                core_radius_m=core_radius_m,
                accurate_near_mutual_quadrature=enabled,
                include_inductance_matrices=True,
            )
            matrix = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
            if matrix.ndim != 3 or matrix.shape[1:] != (9, 9):
                raise RuntimeError(f"unexpected inductance matrix shape {matrix.shape}")
            if not np.all(np.isfinite(matrix)):
                raise RuntimeError(f"non-finite matrix at level {(ns, nt)} ({label})")
            paired[label].append(matrix)
            run_reports[label].append(report)

    shapes = {x.shape for values in paired.values() for x in values}
    if len(shapes) != 1:
        raise RuntimeError("joint refinement levels did not produce aligned frame/matrix shapes")

    # The finest corrected result is a declared comparison reference, not an
    # exact solution. Also report the paired correction at every resolution.
    corrected_reference = paired["near_corrected"][-1]
    midpoint_reference = paired["midpoint"][-1]
    records = []
    for k, (ns, nt) in enumerate(levels):
        base = paired["midpoint"][k]
        corrected = paired["near_corrected"][k]
        correction = corrected - base
        delta_corrected = corrected - corrected_reference
        delta_midpoint = base - midpoint_reference
        block_data = {}
        for name, sl in _matrix_blocks(corrected).items():
            block_data[f"near_correction_relative_{name}_norm"] = _relative_norm(
                correction[sl], base[sl])
            block_data[f"corrected_relative_{name}_error_vs_finest"] = _relative_norm(
                delta_corrected[sl], corrected_reference[sl])
            block_data[f"midpoint_relative_{name}_error_vs_finest"] = _relative_norm(
                delta_midpoint[sl], midpoint_reference[sl])
        report_base = run_reports["midpoint"][k]
        report_corr = run_reports["near_corrected"][k]
        records.append({
            "source_segments": ns,
            "triangle_edge_subdivisions": nt,
            "frames": int(base.shape[0]),
            "matrix_dimension": 9,
            "relative_full_sequence_near_correction": _relative_norm(correction, base),
            "relative_corrected_full_sequence_error_vs_finest": _relative_norm(
                delta_corrected, corrected_reference),
            "relative_midpoint_full_sequence_error_vs_finest": _relative_norm(
                delta_midpoint, midpoint_reference),
            "maximum_absolute_near_correction_H": float(np.max(np.abs(correction))),
            "minimum_eigenvalue_midpoint_over_frames_H": _minimum_eigenvalue(base),
            "minimum_eigenvalue_corrected_over_frames_H": _minimum_eigenvalue(corrected),
            "midpoint_energy_balance_residual": report_base["energy"]["relative_balance_residual"],
            "corrected_energy_balance_residual": report_corr["energy"]["relative_balance_residual"],
            "midpoint_max_reciprocity_residual_H": report_base["matrix"]["max_reciprocity_residual_H"],
            "corrected_max_reciprocity_residual_H": report_corr["matrix"]["max_reciprocity_residual_H"],
            **block_data,
        })

    return {
        "title": "Jitterbug paired full inductance-matrix near-pair correction audit",
        "status": "NUMERICALLY_VERIFIED finite-resolution comparison; not a continuum-convergence or passivity theorem",
        "method": {
            "joint_refinement_levels_source_segments_triangle_subdivisions": [
                list(x) for x in levels
            ],
            "reference_level": list(levels[-1]),
            "reference_definition": "finest tested level within each quadrature mode; not exact truth",
            "comparison_modes": {
                "midpoint": "existing regularized midpoint mutual-pair quadrature",
                "near_corrected": "same model with opt-in adaptive/Duffy/analytic-reduced near mutual-pair correction",
            },
            "fixed_parameters": {
                "ds": float(ds),
                "source_turns": int(source_turns),
                "receiver_turns_per_panel": int(receiver_turns),
                "source_pitch_m": float(source_pitch_m),
                "receiver_pitch_m": float(receiver_pitch_m),
                "core_radius_m": float(core_radius_m),
            },
            "matrix_observables": [
                "complete frame-by-frame 9x9 matrix Frobenius differences",
                "source-self, source-receiver and receiver-receiver block differences",
                "minimum eigenvalue over all frames in each mode",
                "reciprocity residual and circuit energy-balance residual",
            ],
            "limitations": (
                "The near-pair option corrects eligible mutual segment pairs only; "
                "self-quadrature remains at its configured baseline. The finest "
                "tested level is not an exact reference. Adaptive order-to-order "
                "agreement is not a rigorous error bound. A nonnegative sampled "
                "minimum eigenvalue is not a general passivity proof. Finite wire "
                "cross-section, leads, crossovers, material resistance, actuator "
                "dynamics and experimental validation remain outside this model."
            ),
        },
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.24)
    args = parser.parse_args()
    result = run_full_matrix_near_correction_audit(ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
