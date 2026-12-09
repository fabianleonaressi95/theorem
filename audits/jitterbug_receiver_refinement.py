"""Independent receiver-polygon refinement audit for Jitterbug self quadrature."""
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

DEFAULT_LEVELS = (3, 4, 6, 8, 10)


def run_receiver_refinement_audit(levels=DEFAULT_LEVELS, *, source_segments=64,
                                  ds=0.24, source_turns=20, receiver_turns=5,
                                  core_radius_m=2e-4):
    levels = tuple(int(x) for x in levels)
    if len(levels) < 2 or len(set(levels)) != len(levels):
        raise ValueError("at least two unique receiver subdivision levels required")
    if any(x < 1 for x in levels):
        raise ValueError("receiver subdivisions must be positive")

    runs = {"baseline": [], "corrected": []}
    for subdivisions in levels:
        for mode, accurate in (("baseline", False), ("corrected", True)):
            start = perf_counter()
            report = build_nine_loop_run(
                ds=ds, source_segments=source_segments,
                subdivisions_per_triangle_edge=subdivisions,
                source_turns=source_turns, receiver_turns=receiver_turns,
                source_turn_pitch_m=1e-4, receiver_turn_pitch_m=1e-4,
                core_radius_m=core_radius_m,
                include_inductance_matrices=True,
                accurate_self_quadrature=accurate)
            elapsed = perf_counter() - start
            matrix = np.asarray(report.pop("inductance_matrices_H"), dtype=float)
            runs[mode].append({"report": report, "matrix": matrix,
                               "wall_time_s": elapsed,
                               "subdivisions": subdivisions})

    refs = {mode: entries[-1]["matrix"] for mode, entries in runs.items()}
    records = []
    for k, subdivisions in enumerate(levels):
        base, corr = runs["baseline"][k], runs["corrected"][k]
        row = {
            "receiver_edge_subdivisions": subdivisions,
            "receiver_segments_per_loop": 3 * subdivisions,
            "source_segments": int(source_segments),
            "baseline_wall_time_s": float(base["wall_time_s"]),
            "corrected_wall_time_s": float(corr["wall_time_s"]),
            "corrected_to_baseline_runtime_ratio": float(
                corr["wall_time_s"] / max(base["wall_time_s"], 1e-30)),
        }
        for mode, item in (("baseline", base), ("corrected", corr)):
            mat, report = item["matrix"], item["report"]
            diag = np.diagonal(mat[:, 1:, 1:], axis1=1, axis2=2)
            ref = refs[mode]
            row.update({
                f"{mode}_receiver_self_min_H": float(diag.min()),
                f"{mode}_receiver_self_max_H": float(diag.max()),
                f"{mode}_minimum_eigenvalue_H": float(
                    report["matrix"]["minimum_eigenvalue_H"]),
                f"{mode}_max_abs_primary_current_A": float(
                    report["currents"]["max_abs_primary_current_A"]),
                f"{mode}_max_abs_receiver_current_A": float(
                    report["currents"]["max_abs_receiver_current_A"]),
                f"{mode}_relative_energy_balance_residual": float(
                    report["energy"]["relative_balance_residual"]),
                f"{mode}_matrix_error_vs_finest": float(
                    np.linalg.norm((mat-ref).ravel()) /
                    max(np.linalg.norm(ref.ravel()), 1e-30)),
            })
        row["relative_matrix_change_corrected_vs_baseline"] = float(
            np.linalg.norm((corr["matrix"]-base["matrix"]).ravel()) /
            max(np.linalg.norm(base["matrix"].ravel()), 1e-30))
        records.append(row)

    return {
        "title": "Jitterbug receiver-polygon independent refinement audit",
        "status": ("NUMERICAL REFINEMENT STUDY; finest receiver subdivision "
                   "is a comparison reference, not exact truth"),
        "method": {
            "receiver_subdivisions_per_triangle_edge": list(levels),
            "source_segments_fixed": int(source_segments),
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "ds": float(ds), "core_radius_m": float(core_radius_m),
            "paired_modes": "midpoint baseline versus analytic diagonal plus adaptive cyclic-neighbour self terms",
            "held_fixed": "source polygon, source/receiver pitches, geometry path, drive, resistances and regularization radius",
            "limitations": ("reduced winding counts; source discretization fixed; "
                            "only coincident and cyclic-neighbour self terms corrected; "
                            "finest level is not exact; no continuum or physical-wire "
                            "validation; adaptive criterion is a-posteriori"),
        },
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--levels", type=int, nargs="+", default=list(DEFAULT_LEVELS))
    parser.add_argument("--source-segments", type=int, default=64)
    args = parser.parse_args()
    result = run_receiver_refinement_audit(
        args.levels, source_segments=args.source_segments)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
