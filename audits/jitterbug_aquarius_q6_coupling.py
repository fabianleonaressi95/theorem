"""Couple Jitterbug panel Faraday histories to a Q6 RL loop network.

The panel-to-loop map is an explicit modelling input. The default identity map
is an algebraic one-panel/one-loop benchmark, not a physical winding layout.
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
from audits.jitterbug_nonuniform_triangular_flux import build_nonuniform_panel_flux_run


def solve_q6_time_domain_rl(
    times_s,
    panel_emf_motion_V,
    panel_emf_source_V,
    resistance_edges,
    inductance_edges,
    face_indices,
    panel_to_loop=None,
    initial_loop_currents_A=None,
):
    """Trapezoidally solve M dI/dt + A I = E for selected Q6 loops.

    M=C.T L C [H], A=C.T R C [ohm], C=D1[faces,:].T.
    Panel EMFs are mapped to loop coordinates by panel_to_loop. Its rows
    correspond to the eight Jitterbug panels and columns to selected loops.
    """
    t = np.asarray(times_s, dtype=float)
    e_motion = np.asarray(panel_emf_motion_V, dtype=float)
    e_source = np.asarray(panel_emf_source_V, dtype=float)
    faces = np.asarray(face_indices, dtype=int)
    r = np.asarray(resistance_edges, dtype=float)
    L = np.asarray(inductance_edges, dtype=float)

    if t.ndim != 1 or len(t) < 2 or not np.all(np.isfinite(t)) or np.any(np.diff(t) <= 0):
        raise ValueError("times_s must be finite and strictly increasing")
    if faces.ndim != 1 or len(faces) == 0 or len(set(faces.tolist())) != len(faces):
        raise ValueError("face_indices must be a non-empty unique vector")
    if np.any(faces < 0) or np.any(faces >= D1.shape[0]):
        raise ValueError("face index outside Q6")
    n_edges = D0.shape[0]
    if r.shape != (n_edges,) or not np.all(np.isfinite(r)) or np.any(r <= 0):
        raise ValueError("resistance_edges must be finite and strictly positive")
    if L.shape != (n_edges, n_edges) or not np.all(np.isfinite(L)):
        raise ValueError("inductance_edges must be a finite square edge matrix")
    if not np.allclose(L, L.T, atol=1e-12, rtol=0.0):
        raise ValueError("inductance_edges must be symmetric")
    if np.linalg.eigvalsh(L).min() < -1e-10:
        raise ValueError("inductance_edges must be positive semidefinite")

    C = D1[faces, :].T.astype(float)
    if np.linalg.matrix_rank(C) != len(faces):
        raise ValueError("selected Q6 face boundaries are linearly dependent")
    n_loops = len(faces)
    if e_motion.ndim != 2 or e_source.shape != e_motion.shape:
        raise ValueError("panel EMF arrays must have matching (interval,panel) shape")
    if e_motion.shape[0] != len(t)-1 or not np.all(np.isfinite(e_motion)) or not np.all(np.isfinite(e_source)):
        raise ValueError("panel EMF histories must be finite and have len(times)-1 rows")
    n_panels = e_motion.shape[1]
    if panel_to_loop is None:
        if n_panels != n_loops:
            raise ValueError("identity panel map requires equal panel and loop counts")
        P = np.eye(n_panels)
    else:
        P = np.asarray(panel_to_loop, dtype=float)
    if P.shape != (n_panels, n_loops) or not np.all(np.isfinite(P)):
        raise ValueError("panel_to_loop must have shape (n_panels,n_loops)")

    R = np.diag(r)
    M = C.T @ L @ C
    A = C.T @ R @ C
    if np.linalg.eigvalsh(M).min() <= 0:
        raise ValueError("reduced loop inductance must be positive definite")
    I0 = np.zeros(n_loops) if initial_loop_currents_A is None else np.asarray(initial_loop_currents_A, dtype=float)
    if I0.shape != (n_loops,) or not np.all(np.isfinite(I0)):
        raise ValueError("initial_loop_currents_A has wrong shape or non-finite values")

    def integrate(panel_emf):
        loop_emf = panel_emf @ P
        currents = np.zeros((len(t), n_loops), dtype=float)
        currents[0] = I0
        for k, dt in enumerate(np.diff(t)):
            lhs = M/dt + 0.5*A
            rhs = (M/dt - 0.5*A) @ currents[k] + loop_emf[k]
            currents[k+1] = np.linalg.solve(lhs, rhs)
        mid = 0.5*(currents[:-1] + currents[1:])
        dtv = np.diff(t)
        source_work = float(np.sum(dtv * np.einsum("ij,ij->i", mid, loop_emf)))
        joule = float(np.sum(dtv * np.einsum("ij,jk,ik->i", mid, A, mid)))
        energy_change = float(0.5*(currents[-1] @ M @ currents[-1] - currents[0] @ M @ currents[0]))
        kcl = np.max(np.abs((D0.T @ C) @ currents.T))
        return {
            "loop_emf_V": loop_emf,
            "loop_currents_A": currents,
            "edge_currents_A": (C @ currents.T).T,
            "source_work_J": source_work,
            "joule_dissipation_J": joule,
            "magnetic_energy_change_J": energy_change,
            "energy_balance_abs_error_J": abs(source_work-joule-energy_change),
            "kcl_max_residual_A": float(kcl),
        }

    total = integrate(e_motion + e_source)
    motion = integrate(e_motion)
    source = integrate(e_source)
    superposition = float(np.max(np.abs(
        total["loop_currents_A"] - motion["loop_currents_A"] - source["loop_currents_A"])))
    return {
        "loop_count": n_loops,
        "panel_count": n_panels,
        "face_indices": faces.tolist(),
        "panel_to_loop_map": P.tolist(),
        "loop_inductance_H": M.tolist(),
        "loop_resistance_ohm": A.tolist(),
        "total": total,
        "panel_motion_contribution": motion,
        "source_time_variation_contribution": source,
        "current_superposition_max_residual_A": superposition,
        "interpretation": "conditional time-domain RL network driven by prescribed panel EMFs; panel-to-loop map and R/L are model inputs",
    }


def run_coupled_audit(ds=0.16, source_segments=128, quadrature_order=7):
    geom = build_nonuniform_panel_flux_run(
        ds=ds, edge_length_m=0.1, speed_m_s=0.01, turns=100,
        source_radius_m=0.20, source_segments=source_segments,
        source_dc_current_A=1.0, source_ac_amplitude_A=0.25,
        source_frequency_hz=2.0, quadrature_order=quadrature_order)
    n_edges = D0.shape[0]
    resistance = 1.0 + 1e-3*np.arange(n_edges)
    C = D1[np.arange(8), :].T.astype(float)
    profile = C[:, 0] + 0.5*C[:, 1]
    inductance = 0.02*np.eye(n_edges) + 0.005*np.outer(profile, profile)
    dt = np.diff(np.asarray(geom["times_s"], dtype=float))
    result = solve_q6_time_domain_rl(
        geom["times_s"], geom["emf_panel_motion_V"],
        geom["emf_source_time_variation_V"], resistance, inductance,
        face_indices=np.arange(8), panel_to_loop=np.eye(8))
    result["geometry_source"] = {
        "frames": geom["counts"]["frames"],
        "panels": geom["counts"]["panels"],
        "duration_s": geom["kinematic_clock"]["duration_s"],
        "max_panel_motion_emf_V": geom["max_abs_emf_from_panel_motion_through_gradient_V"],
        "max_source_time_emf_V": geom["max_abs_emf_from_source_time_variation_V"],
        "max_total_emf_V": geom["max_abs_emf_total_V"],
        "max_emf_split_residual_V": geom["max_emf_split_residual_V"],
        "source_segments": source_segments,\n        "quadrature_order": quadrature_order,
        "path_step_ds": ds,\n        "quadrature_order": quadrature_order,
    }
    result["times_s"] = geom["times_s"]
    result["panel_emf_motion_V"] = geom["emf_panel_motion_V"]
    result["panel_emf_source_V"] = geom["emf_source_time_variation_V"]
    result["model_inputs"] = {
        "edge_resistance_ohm": "1.0 + 1e-3*edge_index",
        "edge_inductance_H": "0.02*I + 0.005*w*w.T, w=C[:,0]+0.5*C[:,1]",
        "panel_to_loop": "8x8 identity benchmark; not a physical winding map",
        "initial_loop_currents_A": "zero",
        "time_integrator": "implicit trapezoidal rule",
        "max_time_step_s": float(dt.max()),
    }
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

    return jsonable(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.16)
    parser.add_argument("--source-segments", type=int, default=128)\n    parser.add_argument("--quadrature-order", type=int, choices=(3, 7), default=7)
    args = parser.parse_args()
    rendered = json.dumps(run_coupled_audit(args.ds, args.source_segments, args.quadrature_order), indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
