"""Independent source-pitch / receiver-pitch / core-radius sensitivity grid."""
from __future__ import annotations
import argparse, json
from itertools import product
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_nine_loop_mutual_inductance import build_nine_loop_run

DEFAULT_SOURCE_PITCHES_M = (5e-5, 1e-4, 2e-4)
DEFAULT_RECEIVER_PITCHES_M = (5e-5, 1e-4, 2e-4)
DEFAULT_CORE_RADII_M = (5e-5, 1e-4, 2e-4, 4e-4)

def run_sensitivity_grid(source_pitches_m=DEFAULT_SOURCE_PITCHES_M,
                         receiver_pitches_m=DEFAULT_RECEIVER_PITCHES_M,
                         core_radii_m=DEFAULT_CORE_RADII_M, *,
                         ds=0.24, source_segments=64, source_turns=20,
                         receiver_turns=5, triangle_edge_subdivisions=3):
    axes = {
        "source_pitch_m": tuple(float(x) for x in source_pitches_m),
        "receiver_pitch_m": tuple(float(x) for x in receiver_pitches_m),
        "core_radius_m": tuple(float(x) for x in core_radii_m),
    }
    for name, values in axes.items():
        if not values or any(not np.isfinite(x) or x < 0 for x in values):
            raise ValueError(f"{name} must contain finite nonnegative values")
        if len(set(values)) != len(values):
            raise ValueError(f"{name} values must be unique")
    if any(x <= 0 for x in axes["core_radius_m"]):
        raise ValueError("core radii must be strictly positive")

    records = []
    for sp, rp, core in product(axes["source_pitch_m"],
                                axes["receiver_pitch_m"],
                                axes["core_radius_m"]):
        report = build_nine_loop_run(
            ds=ds, source_segments=source_segments,
            subdivisions_per_triangle_edge=triangle_edge_subdivisions,
            source_turns=source_turns, receiver_turns=receiver_turns,
            source_turn_pitch_m=sp, receiver_turn_pitch_m=rp,
            core_radius_m=core)
        records.append({
            "source_pitch_m": sp, "receiver_pitch_m": rp, "core_radius_m": core,
            "source_pack_axial_span_m": report["winding_definition"]["source_pack_axial_span_m"],
            "receiver_pack_normal_span_m": report["winding_definition"]["receiver_pack_normal_span_m"],
            "minimum_eigenvalue_H": report["matrix"]["minimum_eigenvalue_H"],
            "source_to_receiver_mutual_H_min": report["matrix"]["source_to_receiver_mutual_H_min"],
            "source_to_receiver_mutual_H_max": report["matrix"]["source_to_receiver_mutual_H_max"],
            "max_abs_primary_current_A": report["currents"]["max_abs_primary_current_A"],
            "max_abs_receiver_current_A": report["currents"]["max_abs_receiver_current_A"],
            "source_electrical_work_J": report["energy"]["source_electrical_work_J"],
            "joule_heat_J": report["energy"]["receiver_and_source_joule_heat_J"],
            "magnetic_energy_change_J": report["energy"]["magnetic_energy_change_J"],
            "mechanical_port_work_J": report["energy"]["mechanical_work_to_geometry_J"],
            "relative_energy_balance_residual": report["energy"]["relative_balance_residual"],
            "passivity_numeric_check": (
                "positive_minimum_eigenvalue" if report["matrix"]["minimum_eigenvalue_H"] > 0
                else "nonpositive_minimum_eigenvalue"),
        })
    baseline_key = (1e-4, 1e-4, 2e-4)
    baseline = next((r for r in records if (
        r["source_pitch_m"], r["receiver_pitch_m"], r["core_radius_m"]
    ) == baseline_key), None)
    if baseline:
        for record in records:
            for field in ("minimum_eigenvalue_H", "max_abs_primary_current_A",
                          "max_abs_receiver_current_A", "source_electrical_work_J",
                          "joule_heat_J", "magnetic_energy_change_J",
                          "mechanical_port_work_J"):
                denom = abs(baseline[field])
                record[field + "_relative_delta_vs_baseline"] = (
                    (record[field] - baseline[field]) / denom if denom > 1e-30 else None)
    return {
        "title": "Jitterbug nine-loop independent pitch/core sensitivity grid",
        "status": "NUMERICAL SENSITIVITY AUDIT; reduced quadrature; no experimental calibration",
        "method": {
            "factorial_grid_cases": len(records),
            "source_pitch_values_m": list(axes["source_pitch_m"]),
            "receiver_pitch_values_m": list(axes["receiver_pitch_m"]),
            "core_radius_values_m": list(axes["core_radius_m"]),
            "source_turns": int(source_turns), "receiver_turns_per_panel": int(receiver_turns),
            "source_segments": int(source_segments),
            "triangle_edge_subdivisions": int(triangle_edge_subdivisions),
            "continuation_ds": float(ds),
            "baseline": {"source_pitch_m": 1e-4, "receiver_pitch_m": 1e-4, "core_radius_m": 2e-4},
            "controlled_variables": "turn counts, nominal geometry, drive, resistance, continuation step and quadrature fixed",
            "interpretation": (
                "source and receiver pitches varied independently; with turn counts fixed, "
                "each pitch variation also changes its pack span. Core radius is numerical "
                "regularization, not a physical wire radius."),
            "limitations": (
                "coarse diagnostic discretization; polygonal midpoint Neumann quadrature; "
                "no finite conductor cross-section, insulation, leads, crossovers, wire-derived "
                "resistance, actuator dynamics or experimental validation"),
        },
        "records": records,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.24)
    parser.add_argument("--source-segments", type=int, default=64)
    args = parser.parse_args()
    result = run_sensitivity_grid(ds=args.ds, source_segments=args.source_segments)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
