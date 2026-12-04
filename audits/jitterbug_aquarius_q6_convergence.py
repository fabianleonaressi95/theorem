"""Convergence audit for the Jitterbug -> Q6 coupled RL benchmark.

Separates (a) geometry/source discretization sensitivity from (b) time
integrator refinement on one fixed, piecewise-constant EMF history. All
results remain conditional on the prescribed source, kinematics, and
synthetic circuit parameters used by the parent audit.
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

from audits.aquarius_q6_em_bridge import D0, D1
from audits.jitterbug_aquarius_q6_coupling import (
    run_coupled_audit, solve_q6_time_domain_rl,
)


def _network():
    n_edges = D0.shape[0]
    faces = np.arange(8)
    C = D1[faces, :].T.astype(float)
    resistance = 1.0 + 1e-3*np.arange(n_edges)
    profile = C[:, 0] + 0.5*C[:, 1]
    inductance = 0.02*np.eye(n_edges) + 0.005*np.outer(profile, profile)
    return resistance, inductance, faces


def _subdivide_history(times, motion, source, factor):
    """Subdivide every interval while holding its interval-average EMF fixed."""
    if int(factor) != factor or factor < 1:
        raise ValueError("factor must be a positive integer")
    times = np.asarray(times, dtype=float)
    pieces = []
    for left, right in zip(times[:-1], times[1:]):
        pieces.append(np.linspace(left, right, int(factor)+1)[:-1])
    refined_times = np.concatenate(pieces + [times[-1:]])
    return (refined_times,
            np.repeat(np.asarray(motion, dtype=float), int(factor), axis=0),
            np.repeat(np.asarray(source, dtype=float), int(factor), axis=0))


def temporal_refinement_report(geometry, factors=(1, 2, 4, 8, 16, 32, 64)):
    """Refine the trapezoidal time step with the exact same interval forcing."""
    resistance, inductance, faces = _network()
    solutions = {}
    diagnostics = {}
    for factor in factors:
        t, em, es = _subdivide_history(
            geometry["times_s"], geometry["panel_emf_motion_V"],
            geometry["panel_emf_source_V"], factor)
        out = solve_q6_time_domain_rl(
            t, em, es, resistance, inductance, faces,
            panel_to_loop=np.eye(8))
        solutions[int(factor)] = np.asarray(
            out["total"]["loop_currents_A"][-1], dtype=float)
        diagnostics[int(factor)] = {
            "time_steps": int(len(t)-1),
            "max_dt_s": float(np.diff(t).max()),
            "energy_balance_abs_error_J": float(
                out["total"]["energy_balance_abs_error_J"]),
            "joule_dissipation_J": float(out["total"]["joule_dissipation_J"]),
            "magnetic_energy_change_J": float(
                out["total"]["magnetic_energy_change_J"]),
        }
    reference_factor = max(int(x) for x in factors)
    reference = solutions[reference_factor]
    for factor in factors:
        key = int(factor)
        diagnostics[key]["final_current_error_vs_finest_A"] = float(
            np.linalg.norm(solutions[key]-reference))
    return {
        "forcing": "fixed interval-average EMFs from one geometry run; repeated piecewise-constant on subintervals",
        "factors": [int(x) for x in factors],
        "reference_factor": reference_factor,
        "levels": diagnostics,
        "interpretation": (
            "time-integrator sensitivity only; this does not refine the "
            "geometry path, source polygon, or surface quadrature"
        ),
    }


def _run(ds, segments, quadrature_order=7):
    return run_coupled_audit(ds=float(ds), source_segments=int(segments),
                             quadrature_order=int(quadrature_order))


def _common_time_current_error(coarse, fine, samples=401):
    tc = np.asarray(coarse["times_s"], dtype=float)
    tf = np.asarray(fine["times_s"], dtype=float)
    Ic = np.asarray(coarse["total"]["loop_currents_A"], dtype=float)
    If = np.asarray(fine["total"]["loop_currents_A"], dtype=float)
    end = min(float(tc[-1]), float(tf[-1]))
    grid = np.linspace(0.0, end, int(samples))
    Cc = np.column_stack([np.interp(grid, tc, Ic[:, j])
                          for j in range(Ic.shape[1])])
    Cf = np.column_stack([np.interp(grid, tf, If[:, j])
                          for j in range(If.shape[1])])
    delta = Cc-Cf
    scale = max(float(np.linalg.norm(Cf)), 1e-30)
    return {
        "common_duration_s": end,
        "common_grid_samples": int(samples),
        "relative_l2_current_difference": float(np.linalg.norm(delta)/scale),
        "max_abs_current_difference_A": float(np.max(np.abs(delta))),
        "coarse_frames": int(len(tc)),
        "fine_frames": int(len(tf)),
        "coarse_duration_s": float(tc[-1]),
        "fine_duration_s": float(tf[-1]),
    }


def geometry_source_refinement_report():
    """Vary path step, source polygon, and triangle quadrature independently."""
    cache = {}

    def get(ds, segments, quadrature_order=7):
        key = (float(ds), int(segments), int(quadrature_order))
        if key not in cache:
            cache[key] = _run(*key)
        return cache[key]

    # Path continuation step: source polygon and quadrature are fixed.
    path_levels = [(0.16, 256, 7), (0.08, 256, 7),
                   (0.04, 256, 7), (0.02, 256, 7),
                   (0.01, 256, 7), (0.005, 256, 7),\n                   (0.0025, 256, 7)]
    path_runs = [get(*x) for x in path_levels]
    path_comparison = []
    for i in range(len(path_runs)-1):
        path_comparison.append({
            "coarse_ds": path_levels[i][0],
            "fine_ds": path_levels[i+1][0],
            **_common_time_current_error(path_runs[i], path_runs[i+1]),
        })

    # Polygonal source refinement: path step and quadrature are fixed.
    source_levels = [(0.08, 128, 7), (0.08, 256, 7), (0.08, 512, 7)]
    source_runs = [get(*x) for x in source_levels]
    source_comparison = []
    for i in range(len(source_runs)-1):
        source_comparison.append({
            "coarse_source_segments": source_levels[i][1],
            "fine_source_segments": source_levels[i+1][1],
            **_common_time_current_error(source_runs[i], source_runs[i+1]),
        })

    # Triangle quadrature refinement: path and source polygon are fixed.
    quadrature_levels = [(0.08, 256, 3), (0.08, 256, 7)]
    quadrature_runs = [get(*x) for x in quadrature_levels]
    quadrature_comparison = _common_time_current_error(
        quadrature_runs[0], quadrature_runs[1])

    def metadata(levels, runs, axis):
        def axis_value(level):
            return {"ds": level[0], "source_segments": level[1],
                    "quadrature_order": level[2]}[axis]
        return [{
            axis: axis_value(level),
            "ds": level[0],
            "source_segments": level[1],
            "quadrature_order": level[2],
            "frames": int(run["geometry_source"]["frames"]),
            "duration_s": float(run["geometry_source"]["duration_s"]),
            "peak_current_A": float(np.max(np.abs(
                np.asarray(run["total"]["loop_currents_A"])))),
            "peak_total_emf_V": float(run["geometry_source"]["max_total_emf_V"]),
        } for level, run in zip(levels, runs)]

    return {
        "path_step_refinement": {
            "fixed_source_segments": 256,
            "fixed_quadrature_order": 7,
            "levels": metadata(path_levels, path_runs, "ds"),
            "adjacent_common_physical_time_comparisons": path_comparison,
        },
        "source_polygon_refinement": {
            "fixed_ds": 0.08,
            "fixed_quadrature_order": 7,
            "levels": metadata(source_levels, source_runs, "source_segments"),
            "adjacent_common_physical_time_comparisons": source_comparison,
        },
        "triangle_quadrature_refinement": {
            "fixed_ds": 0.08,
            "fixed_source_segments": 256,
            "levels": metadata(quadrature_levels, quadrature_runs, "quadrature_order"),
            "common_physical_time_comparison": quadrature_comparison,
        },
        "comparison_method": (
            "linearly interpolate each loop-current history onto a common "
            "absolute-time grid ending at the shorter run duration"
        ),
        "limitations": (
            "These are sensitivity comparisons, not a proof of convergence. "
            "The path parameter is converted to time using the same prescribed "
            "constant arclength speed; source and circuit parameters remain synthetic."
        ),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--skip-geometry-refinement", action="store_true")
    args = parser.parse_args()

    # Fixed reference input for isolated time-integrator refinement.
    temporal_geometry = _run(0.08, 256)
    report = {
        "model": "conditional Jitterbug finite-source EMF -> Q6 RL network",
        "temporal_refinement": temporal_refinement_report(temporal_geometry),
    }
    if not args.skip_geometry_refinement:
        report["geometry_source_refinement"] = geometry_source_refinement_report()

    def jsonable(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, (np.floating, np.integer)):
            return value.item()
        if isinstance(value, dict):
            return {key: jsonable(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [jsonable(item) for item in value]
        return value

    rendered = json.dumps(jsonable(report), indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
