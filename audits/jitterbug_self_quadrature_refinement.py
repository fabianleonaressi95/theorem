"""Paired baseline/corrected refinement audit for Jitterbug self quadrature."""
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

DEFAULT_LEVELS = (64, 128, 192, 256)


def _run_one(ns, *, accurate, ds, triangle_subdivisions, source_turns,
             receiver_turns, source_pitch_m, receiver_pitch_m, core_radius_m):
    start = perf_counter()
    report = build_nine_loop_run(
        ds=ds, source_segments=ns,
        subdivisions_per_triangle_edge=triangle_subdivisions,
        source_turns=source_turns, receiver_turns=receiver_turns,
        source_turn_pitch_m=source_pitch_m,
        receiver_turn_pitch_m=receiver_pitch_m,
        core_radius_m=core_radius_m,
        include_inductance_matrices=True,
        accurate_self_quadrature=accurate,
    )
    elapsed = perf_counter() - start
    matrices = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
    return report, matrices, elapsed


def run_self_quadrature_audit(levels=DEFAULT_LEVELS, *, ds=0.24,
                              triangle_subdivisions=3, source_turns=20,
                              receiver_turns=5, source_pitch_m=1e-4,
                              receiver_pitch_m=1e-4, core_radius_m=2e-4):
    levels = tuple(int(x) for x in levels)
    if len(levels) < 2 or len(set(levels)) != len(levels):
        raise ValueError("at least two unique source-segment levels are required")
    if any(x < 32 for x in levels):
        raise ValueError("source segment counts must be >=32")

    runs = {"midpoint_baseline": [], "near_diagonal_corrected": []}
    for ns in levels:
        for mode, accurate in (("midpoint_baseline", False),
                               ("near_diagonal_corrected", True)):
            report, matrices, elapsed = _run_one(
                ns, accurate=accurate, ds=ds,
                triangle_subdivisions=triangle_subdivisions,
                source_turns=source_turns, receiver_turns=receiver_turns,
                source_pitch_m=source_pitch_m,
                receiver_pitch_m=receiver_pitch_m,
                core_radius_m=core_radius_m)
            runs[mode].append({
                "source_segments": ns, "report": report,
                "matrices": matrices, "wall_time_s": elapsed,
            })

    references = {
        mode: entries[-1]["matrices"] for mode, entries in runs.items()
    }
    output = []
    for idx, ns in enumerate(levels):
        base = runs["midpoint_baseline"][idx]
        corr = runs["near_diagonal_corrected"][idx]
        bmat, cmat = base["matrices"], corr["matrices"]
        if bmat.shape != cmat.shape:
            raise RuntimeError("baseline/corrected matrix sequence shapes differ")
        rec = {
            "source_segments": ns,
            "triangle_edge_subdivisions": int(triangle_subdivisions),
            "frames": int(bmat.shape[0]),
            "matrix_dimension": int(bmat.shape[1]),
            "baseline_wall_time_s": float(base["wall_time_s"]),
            "corrected_wall_time_s": float(corr["wall_time_s"]),
            "corrected_to_baseline_runtime_ratio": float(
                corr["wall_time_s"] / max(base["wall_time_s"], 1e-30)),
        }
        for mode, entry, matrix in (
            ("baseline", base, bmat), ("corrected", corr, cmat)):
            ref = references[
                "midpoint_baseline" if mode == "baseline"
                else "near_diagonal_corrected"]
            delta_ref = matrix - ref
            rec.update({
                f"{mode}_source_self_min_H": float(matrix[:, 0, 0].min()),
                f"{mode}_source_self_max_H": float(matrix[:, 0, 0].max()),
                f"{mode}_receiver_self_min_H": float(
                    np.diagonal(matrix[:, 1:, 1:], axis1=1, axis2=2).min()),
                f"{mode}_receiver_self_max_H": float(
                    np.diagonal(matrix[:, 1:, 1:], axis1=1, axis2=2).max()),
                f"{mode}_minimum_eigenvalue_over_frames_H": float(
                    entry["report"]["matrix"]["minimum_eigenvalue_H"]),
                f"{mode}_max_abs_primary_current_A": float(
                    entry["report"]["currents"]["max_abs_primary_current_A"]),
                f"{mode}_max_abs_receiver_current_A": float(
                    entry["report"]["currents"]["max_abs_receiver_current_A"]),
                f"{mode}_source_work_J": float(
                    entry["report"]["energy"]["source_electrical_work_J"]),
                f"{mode}_joule_heat_J": float(
                    entry["report"]["energy"]["receiver_and_source_joule_heat_J"]),
                f"{mode}_magnetic_energy_change_J": float(
                    entry["report"]["energy"]["magnetic_energy_change_J"]),
                f"{mode}_mechanical_work_J": float(
                    entry["report"]["energy"]["mechanical_work_to_geometry_J"]),
                f"{mode}_relative_energy_balance_residual": float(
                    entry["report"]["energy"]["relative_balance_residual"]),
                f"{mode}_matrix_sequence_error_vs_256_H": float(
                    np.linalg.norm(delta_ref.ravel()) /
                    max(np.linalg.norm(ref.ravel()), 1e-30)),
            })
        diff = cmat - bmat
        rec.update({
            "corrected_minus_baseline_source_self_min_H": float(
                (cmat[:, 0, 0] - bmat[:, 0, 0]).min()),
            "corrected_minus_baseline_source_self_max_H": float(
                (cmat[:, 0, 0] - bmat[:, 0, 0]).max()),
            "corrected_minus_baseline_receiver_self_min_H": float(
                (np.diagonal(cmat[:, 1:, 1:], axis1=1, axis2=2) -
                 np.diagonal(bmat[:, 1:, 1:], axis1=1, axis2=2)).min()),
            "corrected_minus_baseline_receiver_self_max_H": float(
                (np.diagonal(cmat[:, 1:, 1:], axis1=1, axis2=2) -
                 np.diagonal(bmat[:, 1:, 1:], axis1=1, axis2=2)).max()),
            "relative_full_matrix_change_corrected_vs_baseline": float(
                np.linalg.norm(diff.ravel()) /
                max(np.linalg.norm(bmat.ravel()), 1e-30)),
        })
        output.append(rec)

    return {
        "title": "Paired Jitterbug midpoint versus near-diagonal self-quadrature audit",
        "status": ("NUMERICAL REFINEMENT STUDY; 256 segments is a comparison "
                   "reference, not exact truth or a continuum limit"),
        "method": {
            "source_segments": list(levels),
            "triangle_edge_subdivisions": int(triangle_subdivisions),
            "ds": float(ds), "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "source_pitch_m": float(source_pitch_m),
            "receiver_pitch_m": float(receiver_pitch_m),
            "core_radius_m": float(core_radius_m),
            "paired_design": ("same geometry, drive, winding parameters and "
                              "quadrature level for baseline and corrected runs"),
            "correction_scope": ("analytic coincident segment terms and adaptive "
                                 "cyclic-neighbour pairs in each filament self "
                                 "block only; all other interactions remain midpoint"),
            "limitations": ("reduced 20/5-turn study; fixed receiver subdivision; "
                            "adaptive successive-grid stopping is a-posteriori, "
                            "not a rigorous error bound; 256 segments is not exact; "
                            "no continuum convergence, physical conductor or "
                            "experimental validation is claimed"),
        },
        "records": output,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--levels", type=int, nargs="+", default=list(DEFAULT_LEVELS))
    parser.add_argument("--ds", type=float, default=0.24)
    args = parser.parse_args()
    result = run_self_quadrature_audit(args.levels, ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
