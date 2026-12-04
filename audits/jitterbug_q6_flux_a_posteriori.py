"""A-posteriori flux-curvature indicators for the Jitterbug -> Q6 RL benchmark.

The indicator is computed from adjacent interval-average flux slopes on the
actual sampled panel histories. It is a mesh-refinement diagnostic, NOT a
rigorous error bound: it assumes local smoothness and does not certify the
continuous path or magnetic field between sampled configurations.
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

from audits.jitterbug_nonuniform_triangular_flux import build_nonuniform_panel_flux_run
from audits.jitterbug_aquarius_q6_coupling import solve_q6_time_domain_rl
from audits.aquarius_q6_em_bridge import D0, D1


def flux_curvature_indicator(times_s, flux_linkage_Wb_turn):
    """Estimate per-interval flux interpolation error from secant-slope jumps.

    For interval k of width h_k, use eta_k = h_k^2/8 * max(|curvature|),
    where curvature is estimated from adjacent secant slopes divided by the
    mean adjacent interval width. For a quadratic flux history this recovers
    the exact maximum linear-interpolation error on each interval. For general
    data it remains an empirical smoothness indicator, not a certified bound.
    """
    t = np.asarray(times_s, dtype=float)
    flux = np.asarray(flux_linkage_Wb_turn, dtype=float)
    if t.ndim != 1 or len(t) < 3 or not np.all(np.isfinite(t)):
        raise ValueError("times_s must be finite, 1D, and contain at least 3 frames")
    if np.any(np.diff(t) <= 0):
        raise ValueError("times_s must be strictly increasing")
    if flux.ndim != 2 or flux.shape[0] != len(t) or flux.shape[1] == 0:
        raise ValueError("flux must have shape (frames, panels)")
    if not np.all(np.isfinite(flux)):
        raise ValueError("flux history must be finite")

    h = np.diff(t)
    secant = np.diff(flux, axis=0) / h[:, None]
    n_intervals, n_panels = secant.shape
    curvature = np.zeros((n_intervals, n_panels), dtype=float)
    if n_intervals >= 2:
        jumps = np.diff(secant, axis=0)
        widths = 0.5*(h[:-1] + h[1:])
        estimates = np.abs(jumps) / widths[:, None]
        curvature[0] = estimates[0]
        curvature[-1] = estimates[-1]
        if n_intervals > 2:
            curvature[1:-1] = np.maximum(estimates[:-1], estimates[1:])

    # Suppress only roundoff-level secant jumps (e.g. an exactly linear flux
    # represented in binary floating point). The scale is per panel.
    slope_scale = np.max(np.abs(secant), axis=0)
    curvature_floor = (64.0*np.finfo(float).eps*slope_scale
                       / max(float(np.min(h)), np.finfo(float).tiny))
    curvature = np.where(curvature <= curvature_floor[None, :], 0.0, curvature)
    eta_flux = (h[:, None]**2/8.0)*curvature
    eta_emf = eta_flux/h[:, None]
    local_scale = np.maximum(
        np.max(np.abs(flux), axis=0),
        np.max(np.abs(np.diff(flux, axis=0)), axis=0))
    local_scale = np.maximum(local_scale, 1e-30)
    relative_eta = eta_flux / local_scale[None, :]
    interval_score = np.max(relative_eta, axis=1)
    return {
        "interval_width_s": h,
        "interval_average_flux_slope_Wb_turn_per_s": secant,
        "estimated_flux_curvature_Wb_turn_per_s2": curvature,
        "estimated_flux_interpolation_error_Wb_turn": eta_flux,
        "estimated_emf_interpolation_error_V": eta_emf,
        "relative_flux_indicator_by_panel": relative_eta,
        "interval_refinement_score": interval_score,
        "max_flux_indicator_Wb_turn": float(np.max(eta_flux)),
        "max_emf_indicator_V": float(np.max(eta_emf)),
        "max_relative_flux_indicator": float(np.max(relative_eta)),
        "classification": "HEURISTIC A-POSTERIORI INDICATOR; NOT A CERTIFIED ERROR BOUND",
    }


def run_flux_a_posteriori_audit(
    ds=0.005, source_segments=256, quadrature_order=7,
    relative_indicator_tolerance=1e-3,
):
    if not np.isfinite(relative_indicator_tolerance) or relative_indicator_tolerance <= 0:
        raise ValueError("relative_indicator_tolerance must be finite and positive")
    geom = build_nonuniform_panel_flux_run(
        ds=ds, edge_length_m=0.1, speed_m_s=0.01, turns=100,
        source_radius_m=0.20, source_segments=source_segments,
        source_dc_current_A=1.0, source_ac_amplitude_A=0.25,
        source_frequency_hz=2.0, quadrature_order=quadrature_order)
    indicator = flux_curvature_indicator(
        geom["times_s"], geom["flux_linkage_Wb_turn"])

    n_edges = D0.shape[0]
    resistance = 1.0 + 1e-3*np.arange(n_edges)
    C = D1[np.arange(8), :].T.astype(float)
    profile = C[:, 0] + 0.5*C[:, 1]
    inductance = 0.02*np.eye(n_edges) + 0.005*np.outer(profile, profile)
    circuit = solve_q6_time_domain_rl(
        geom["times_s"], geom["emf_panel_motion_V"],
        geom["emf_source_time_variation_V"], resistance, inductance,
        face_indices=np.arange(8), panel_to_loop=np.eye(8))

    scores = np.asarray(indicator["interval_refinement_score"], dtype=float)
    marked = np.flatnonzero(scores > relative_indicator_tolerance)
    ranking = np.argsort(scores)[::-1]
    return {
        "model": "sampled Jitterbug flux-curvature indicator coupled to conditional Q6 RL benchmark",
        "status": "NUMERICALLY COMPUTED HEURISTIC; NOT A CERTIFIED CONTINUUM ERROR ESTIMATE",
        "parameters": {
            "ds": float(ds),
            "source_segments": int(source_segments),
            "quadrature_order": int(quadrature_order),
            "relative_indicator_tolerance": float(relative_indicator_tolerance),
            "frames": int(geom["counts"]["frames"]),
            "panels": int(geom["counts"]["panels"]),
            "duration_s": float(geom["kinematic_clock"]["duration_s"]),
        },
        "indicator": {
            key: (value.tolist() if isinstance(value, np.ndarray) else value)
            for key, value in indicator.items()
        },
        "refinement_selection": {
            "marked_interval_indices": marked.tolist(),
            "marked_interval_count": int(len(marked)),
            "total_interval_count": int(len(scores)),
            "marked_fraction": float(len(marked)/len(scores)),
            "top_10_interval_indices": ranking[:min(10, len(ranking))].tolist(),
            "top_10_scores": scores[ranking[:min(10, len(ranking))]].tolist(),
            "rule": "mark intervals whose maximum panel-relative flux indicator exceeds the supplied tolerance",
        },
        "circuit_diagnostics": {
            "kcl_max_residual_A": circuit["total"]["kcl_max_residual_A"],
            "energy_balance_abs_error_J": circuit["total"]["energy_balance_abs_error_J"],
            "max_loop_current_A": float(np.max(np.abs(circuit["total"]["loop_currents_A"]))),
        },
        "limitations": [
            "The indicator uses adjacent sampled secant slopes and assumes local smoothness.",
            "It cannot detect an unsampled event or oscillation between path frames.",
            "It does not bound the continuous Biot-Savart field or triangle quadrature error.",
            "R/L and panel-to-loop mapping remain synthetic benchmark inputs.",
            "A rigorous bound requires validated derivative bounds or interval enclosures over each path segment and source-field evaluation.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.005)
    parser.add_argument("--source-segments", type=int, default=256)
    parser.add_argument("--quadrature-order", type=int, choices=(3, 7), default=7)
    parser.add_argument("--relative-indicator-tolerance", type=float, default=1e-3)
    args = parser.parse_args()
    report = run_flux_a_posteriori_audit(
        ds=args.ds, source_segments=args.source_segments,
        quadrature_order=args.quadrature_order,
        relative_indicator_tolerance=args.relative_indicator_tolerance)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()


def certified_flux_interpolation_bound(times_s, curvature_bound_Wb_turn_per_s2):
    """Return conditional rigorous bounds from supplied curvature enclosures.

    Contract: each entry M[k,j] must be an independently validated upper
    bound for sup_{t in [t_k,t_{k+1}]} |d²Phi_j/dt²|. Under that premise, the
    classical linear-interpolation remainder theorem gives
        sup |Phi_j - I_k Phi_j| <= (t[k+1]-t[k])² M[k,j] / 8.
    This function validates shape, finiteness, and nonnegativity; it does NOT
    establish that the caller-provided curvature enclosures are valid.

    Arithmetic is rounded outward by one representable float after each
    positive operation. This protects the final multiplication chain against
    ordinary round-to-nearest underestimation, conditional on the input times
    and curvature bounds already being outward-valid floating-point enclosures.
    """
    t = np.asarray(times_s, dtype=float)
    bound = np.asarray(curvature_bound_Wb_turn_per_s2, dtype=float)
    if t.ndim != 1 or len(t) < 2 or not np.all(np.isfinite(t)):
        raise ValueError("times_s must be finite, 1D, and contain at least 2 frames")
    dt = np.diff(t)
    if np.any(dt <= 0):
        raise ValueError("times_s must be strictly increasing")
    if bound.ndim != 2 or bound.shape != (len(dt), 0) and (
            bound.shape[0] != len(dt) or bound.shape[1] == 0):
        raise ValueError("curvature bounds must have shape (intervals, panels)")
    if not np.all(np.isfinite(bound)) or np.any(bound < 0):
        raise ValueError("curvature bounds must be finite and nonnegative")

    # Enlarge each positive factor before multiplication, then round each
    # positive intermediate toward +infinity with nextafter.
    h_up = np.nextafter(dt, np.inf)
    h2_up = np.nextafter(h_up * h_up, np.inf)
    product = h2_up[:, None] * bound
    product_up = np.where(product > 0, np.nextafter(product, np.inf), 0.0)
    upper = product_up / 8.0
    upper = np.where(upper > 0, np.nextafter(upper, np.inf), 0.0)
    return {
        "interval_width_s": dt,
        "validated_curvature_upper_bound_Wb_turn_per_s2": bound,
        "flux_interpolation_error_upper_bound_Wb_turn": upper,
        "max_flux_interpolation_error_upper_bound_Wb_turn": float(np.max(upper)),
        "certificate_status": "CONDITIONAL: RIGOROUS IF EACH INPUT CURVATURE ENCLOSURE IS VALID",
        "scope": (
            "Bounds only the linear-interpolation error of the supplied panel flux "
            "histories on the stated intervals; does not bound field quadrature, "
            "source polygonization, path geometry, or circuit-model error."
        ),
    }
