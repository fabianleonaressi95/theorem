"""Refinement study for nonuniform finite-source Jitterbug triangle flux."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import numpy as np
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_nonuniform_triangular_flux import build_nonuniform_panel_flux_run


CASES = [
    {"name": "ds_0p16_q7_seg256", "ds": 0.16, "quadrature_order": 7, "source_segments": 256},
    {"name": "ds_0p08_q7_seg256", "ds": 0.08, "quadrature_order": 7, "source_segments": 256},
    {"name": "ds_0p04_q7_seg256", "ds": 0.04, "quadrature_order": 7, "source_segments": 256},
    {"name": "ds_0p08_q3_seg256", "ds": 0.08, "quadrature_order": 3, "source_segments": 256},
    {"name": "ds_0p08_q7_seg128", "ds": 0.08, "quadrature_order": 7, "source_segments": 128},
    {"name": "ds_0p08_q7_seg512", "ds": 0.08, "quadrature_order": 7, "source_segments": 512},
    {"name": "reference_ds0p04_q7_seg512", "ds": 0.04, "quadrature_order": 7, "source_segments": 512},
]


def _resample(history, times, grid):
    values = np.asarray(history, dtype=float)
    t = np.asarray(times, dtype=float)
    x = t / t[-1]
    out = np.empty((len(grid), values.shape[1]))
    for j in range(values.shape[1]):
        out[:, j] = np.interp(grid, x, values[:, j])
    return out


def run_refinement_study():
    reports = {}
    for case in CASES:
        reports[case["name"]] = build_nonuniform_panel_flux_run(
            ds=case["ds"],
            quadrature_order=case["quadrature_order"],
            source_segments=case["source_segments"],
        )
    ref_name = "reference_ds0p04_q7_seg512"
    ref = reports[ref_name]
    grid = np.linspace(0.0, 1.0, 201)
    ref_flux = _resample(ref["flux_linkage_Wb_turn"], ref["times_s"], grid)
    ref_times = np.asarray(ref["times_s"], float)
    ref_emf_times = 0.5*(ref_times[1:]+ref_times[:-1])
    ref_emf = _resample(ref["emf_total_V"], ref_emf_times, grid[1:-1])
    rows = []
    for case in CASES:
        name = case["name"]
        rep = reports[name]
        flux = _resample(rep["flux_linkage_Wb_turn"], rep["times_s"], grid)
        ts = np.asarray(rep["times_s"], float)
        emf_times = 0.5*(ts[1:]+ts[:-1])
        emf = _resample(rep["emf_total_V"], emf_times, grid[1:-1])
        flux_abs = float(np.max(np.abs(flux-ref_flux)))
        emf_abs = float(np.max(np.abs(emf-ref_emf)))
        flux_scale = max(float(np.max(np.abs(ref_flux))), 1e-30)
        emf_scale = max(float(np.max(np.abs(ref_emf))), 1e-30)
        rows.append({
            **case,
            "frames": rep["counts"]["frames"],
            "duration_s": rep["kinematic_clock"]["duration_s"],
            "max_abs_flux_Wb_turn": rep["max_abs_flux_linkage_Wb_turn"],
            "max_abs_emf_V": rep["max_abs_emf_total_V"],
            "flux_Linf_error_vs_reference_Wb_turn": flux_abs,
            "flux_relative_Linf_error": flux_abs/flux_scale,
            "emf_Linf_error_vs_reference_V": emf_abs,
            "emf_relative_Linf_error": emf_abs/emf_scale,
            "split_residual_Wb_turn": rep["max_flux_increment_split_residual_Wb_turn"],
        })
    return {
        "model": "refinement study for finite-source flux on actual Gray/Jitterbug triangular panels",
        "status": "numerical comparison against finest sampled reference; not a proof of convergence",
        "reference": ref_name,
        "comparison": "histories linearly resampled to 201 common normalized-time points; emf compared at interval midpoints",
        "cases": rows,
        "interpretation": "Relative errors quantify sensitivity to the declared path step, triangle quadrature rule, and polygonal source segmentation. The finest case is a reference, not an exact solution.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    rendered = json.dumps(run_refinement_study(), indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
