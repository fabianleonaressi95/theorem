"""Quadrature refinement audit for the finite-pitch nine-loop Jitterbug model."""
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

# Paired and one-factor refinements distinguish source and receiver quadrature.
DEFAULT_LEVELS = (
    (64, 3), (96, 3), (128, 3),
    (64, 4), (64, 6),
    (96, 4), (128, 6),
    (192, 6), (256, 6),
    (128, 8), (128, 10),
)

def run_quadrature_audit(levels=DEFAULT_LEVELS, *, ds=0.24,
                         source_turns=20, receiver_turns=5,
                         source_pitch_m=1e-4, receiver_pitch_m=1e-4,
                         core_radius_m=2e-4):
    levels = tuple((int(ns), int(nt)) for ns, nt in levels)
    if len(levels) < 2 or len(set(levels)) != len(levels):
        raise ValueError("at least two unique quadrature levels are required")
    if any(ns < 32 or nt < 1 for ns, nt in levels):
        raise ValueError("source segments must be >=32 and triangle subdivisions >=1")
    reports = []
    matrices = []
    for source_segments, triangle_subdivisions in levels:
        report = build_nine_loop_run(
            ds=ds, source_segments=source_segments,
            subdivisions_per_triangle_edge=triangle_subdivisions,
            source_turns=source_turns, receiver_turns=receiver_turns,
            source_turn_pitch_m=source_pitch_m,
            receiver_turn_pitch_m=receiver_pitch_m,
            core_radius_m=core_radius_m,
            include_inductance_matrices=True,
        )
        matrix_seq = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
        reports.append(report)
        matrices.append(matrix_seq)

    reference = matrices[-1]
    reference_norm = float(np.linalg.norm(reference.ravel()))
    block_slices = {
        "source_self": (slice(None), slice(0, 1), slice(0, 1)),
        "source_receiver": (slice(None), slice(0, 1), slice(1, None)),
        "receiver_receiver": (slice(None), slice(1, None), slice(1, None)),
    }
    reference_block_norms = {
        name: float(np.linalg.norm(reference[sl].ravel()))
        for name, sl in block_slices.items()
    }
    records = []
    for (ns, nt), report, matrix_seq in zip(levels, reports, matrices):
        if matrix_seq.shape != reference.shape:
            raise RuntimeError("quadrature levels produced incompatible frame/matrix shapes")
        delta = matrix_seq - reference
        relative_frobenius = float(np.linalg.norm(delta.ravel()) /
                                   max(reference_norm, 1e-30))
        block_errors = {
            "relative_" + name + "_frobenius_error_vs_finest": float(
                np.linalg.norm(delta[sl].ravel()) /
                max(reference_block_norms[name], 1e-30)
            )
            for name, sl in block_slices.items()
        }
        source_self = matrix_seq[:, 0, 0]
        receiver_self = np.diagonal(matrix_seq[:, 1:, 1:], axis1=1, axis2=2)
        records.append({
            **block_errors,
            "source_self_inductance_min_H": float(np.min(source_self)),
            "source_self_inductance_max_H": float(np.max(source_self)),
            "receiver_self_inductance_min_H": float(np.min(receiver_self)),
            "receiver_self_inductance_max_H": float(np.max(receiver_self)),
            "source_segments": ns,
            "triangle_edge_subdivisions": nt,
            "frames": int(matrix_seq.shape[0]),
            "matrix_dimension": int(matrix_seq.shape[1]),
            "relative_matrix_sequence_frobenius_error_vs_finest": relative_frobenius,
            "maximum_absolute_matrix_entry_error_H": float(np.max(np.abs(delta))),
            "minimum_eigenvalue_over_frames_H": report["matrix"]["minimum_eigenvalue_H"],
            "max_reciprocity_residual_H": report["matrix"]["max_reciprocity_residual_H"],
            "max_abs_primary_current_A": report["currents"]["max_abs_primary_current_A"],
            "max_abs_receiver_current_A": report["currents"]["max_abs_receiver_current_A"],
            "source_electrical_work_J": report["energy"]["source_electrical_work_J"],
            "joule_heat_J": report["energy"]["receiver_and_source_joule_heat_J"],
            "magnetic_energy_change_J": report["energy"]["magnetic_energy_change_J"],
            "mechanical_port_work_J": report["energy"]["mechanical_work_to_geometry_J"],
            "relative_energy_balance_residual": report["energy"]["relative_balance_residual"],
        })
    return {
        "title": "Jitterbug finite-pitch inductance quadrature convergence audit",
        "status": "NUMERICAL REFINEMENT STUDY; finest tested level is a reference, not exact truth",
        "method": {
            "levels_source_segments_triangle_subdivisions": [list(x) for x in levels],
            "reference_level": list(levels[-1]),
            "ds": float(ds),
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "source_pitch_m": float(source_pitch_m),
            "receiver_pitch_m": float(receiver_pitch_m),
            "core_radius_m": float(core_radius_m),
            "geometry_drive_resistances_and_path": "held fixed across levels",
            "comparison": "relative Frobenius norm of the complete frame-by-frame 9x9 inductance matrix sequence and its source-self, source-receiver and receiver-receiver blocks against the finest tested level",
            "limitations": (
                "20 source turns and 5 receiver turns per panel; fixed regularization; "
                "midpoint polygonal Neumann quadrature; finite conductor cross-section, "
                "leads, crossovers, wire-derived resistance, actuator dynamics and "
                "experimental validation are not represented. This is not the full "
                "200/40-turn baseline or a continuum-convergence proof."
            ),
        },
        "records": records,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.24)
    args = parser.parse_args()
    result = run_quadrature_audit(ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
