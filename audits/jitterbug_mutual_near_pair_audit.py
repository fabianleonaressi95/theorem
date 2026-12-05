"""Paired midpoint/adaptive mutual near-pair audit for the Jitterbug nine-loop model."""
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


def run_mutual_near_pair_audit(*, source_segments=64, subdivisions=3,
                               source_turns=20, receiver_turns=5,
                               core_radius_m=2e-4, ds=0.24):
    results = {}
    for mode, enabled in (("midpoint", False), ("adaptive_mutual_near_pairs", True)):
        start = perf_counter()
        report = build_nine_loop_run(
            ds=ds, source_segments=source_segments,
            subdivisions_per_triangle_edge=subdivisions,
            source_turns=source_turns, receiver_turns=receiver_turns,
            source_turn_pitch_m=1e-4, receiver_turn_pitch_m=1e-4,
            core_radius_m=core_radius_m,
            include_inductance_matrices=True,
            accurate_self_quadrature=False,
            accurate_near_mutual_quadrature=enabled,
        )
        elapsed = perf_counter() - start
        matrix = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
        results[mode] = {"report": report, "matrix": matrix,
                         "wall_time_s": elapsed}

    base, corr = results["midpoint"], results["adaptive_mutual_near_pairs"]
    B, C = base["matrix"], corr["matrix"]
    mutual_base, mutual_corr = B[:, 0, 1:], C[:, 0, 1:]
    rr_base, rr_corr = B[:, 1:, 1:], C[:, 1:, 1:]
    self_base = np.diagonal(B, axis1=1, axis2=2)
    self_corr = np.diagonal(C, axis1=1, axis2=2)
    return {
        "title": "Jitterbug adaptive geometric near-pair mutual-inductance audit",
        "status": ("REDUCED FINITE-LEVEL PAIRED COMPARISON; not a full matrix "
                   "convergence or continuum result"),
        "method": {
            "source_segments": int(source_segments),
            "receiver_subdivisions_per_edge": int(subdivisions),
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "core_radius_m": float(core_radius_m),
            "ds": float(ds),
            "correction_scope": ("inter-winding mutual blocks only; self blocks "
                                 "remain midpoint in both runs"),
            "near_pair_rule": ("segment centreline distance <= max(1.5 times "
                               "the longer segment length, 2 times core radius)"),
            "candidate_filter": ("midpoint-distance upper bound followed by exact "
                                 "segment-to-segment distance"),
            "adaptive_rule": "Gauss order 12; rtol 1e-5; atol 1e-14; max_panels 32 for separated near pairs",
            "very_near_rule": ("closest-point Duffy map for centreline distance <= 4 core radii; "
                               "near-parallel pairs with sin(angle) < 0.05 remain midpoint"),
            "limitations": ("reduced 20/5-turn study; a-posteriori adaptive criterion; "
                            "not a rigorous error bound; near-parallel very-near pairs "
                            "remain midpoint; no finite conductor or experimental validation"),
        },
        "measurements": {
            "baseline_wall_time_s": float(base["wall_time_s"]),
            "corrected_wall_time_s": float(corr["wall_time_s"]),
            "runtime_ratio": float(corr["wall_time_s"] / max(base["wall_time_s"], 1e-30)),
            "relative_full_matrix_change": float(
                np.linalg.norm((C-B).ravel()) / max(np.linalg.norm(B.ravel()), 1e-30)),
            "relative_source_receiver_mutual_change": float(
                np.linalg.norm((mutual_corr-mutual_base).ravel()) /
                max(np.linalg.norm(mutual_base.ravel()), 1e-30)),
            "relative_receiver_receiver_mutual_change": float(
                np.linalg.norm((rr_corr-rr_base).ravel()) /
                max(np.linalg.norm(rr_base.ravel()), 1e-30)),
            "max_abs_source_receiver_mutual_change_H": float(
                np.max(np.abs(mutual_corr-mutual_base))),
            "max_abs_self_diagonal_change_H": float(
                np.max(np.abs(self_corr-self_base))),
            "baseline_minimum_eigenvalue_H": float(
                base["report"]["matrix"]["minimum_eigenvalue_H"]),
            "corrected_minimum_eigenvalue_H": float(
                corr["report"]["matrix"]["minimum_eigenvalue_H"]),
            "baseline_max_abs_primary_current_A": float(
                base["report"]["currents"]["max_abs_primary_current_A"]),
            "corrected_max_abs_primary_current_A": float(
                corr["report"]["currents"]["max_abs_primary_current_A"]),
            "baseline_max_abs_receiver_current_A": float(
                base["report"]["currents"]["max_abs_receiver_current_A"]),
            "corrected_max_abs_receiver_current_A": float(
                corr["report"]["currents"]["max_abs_receiver_current_A"]),
            "baseline_relative_energy_balance_residual": float(
                base["report"]["energy"]["relative_balance_residual"]),
            "corrected_relative_energy_balance_residual": float(
                corr["report"]["energy"]["relative_balance_residual"]),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--source-segments", type=int, default=64)
    parser.add_argument("--subdivisions", type=int, default=3)
    args = parser.parse_args()
    result = run_mutual_near_pair_audit(
        source_segments=args.source_segments, subdivisions=args.subdivisions)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
