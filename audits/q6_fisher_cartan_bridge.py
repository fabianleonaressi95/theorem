"""Fisher-information response on the existing T163/T169 Lorentzian Q6 carrier.

This module does not reconstruct the Lorentzian signature. It imports the
existing T163 cut-project coordinates and T169 SL(2,C) Cartan links, then
builds a finite exponential-family Fisher tensor and its response to
gauge-invariant face Cartan diagnostics.

The outputs are finite-carrier observables, not continuum curvature scalars
or a Schwarzschild/Kruskal solution.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

try:
    from scripts.audit_q6_lorentzian_sl2c_cartan import (
        ETA,
        build_lorentzian_links,
        q6_square_faces,
        random_sl2c_gauges,
        lorentz_vector_representation,
    )
except ModuleNotFoundError:  # pragma: no cover - direct script execution
    from audit_q6_lorentzian_sl2c_cartan import (
        ETA,
        build_lorentzian_links,
        q6_square_faces,
        random_sl2c_gauges,
        lorentz_vector_representation,
    )


DEFAULT_THETA = np.asarray([0.20, -0.13, 0.17, 0.09], dtype=float)
FISHER_BASELINE = 0.25 * np.eye(4)


def exponential_family(coordinates: np.ndarray, theta: np.ndarray):
    """Return p_v ∝ exp(theta·X_v), score_v and Fisher information.

    theta is a dimensionless natural parameter. Its four components are
    dual to the four T163 projected coordinates; the Fisher matrix is
    positive semidefinite by construction and is NOT the Lorentzian metric.
    """
    x = np.asarray(coordinates, dtype=float)
    t = np.asarray(theta, dtype=float)
    if x.shape != (64, 4) or t.shape != (4,):
        raise ValueError("expected coordinates (64,4) and theta (4,)")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(t)):
        raise ValueError("coordinates and theta must be finite")
    logits = x @ t
    logits -= np.max(logits)
    weights = np.exp(logits)
    probabilities = weights / np.sum(weights)
    mean = probabilities @ x
    scores = x - mean
    fisher = (scores * probabilities[:, None]).T @ scores
    return probabilities, scores, fisher


def _face_cartan_invariants(data):
    """Compute conjugacy-invariant holonomy and Lorentz-invariant torsion.

    Holonomy trace is invariant under Lorentz conjugation. The torsion
    diagnostic is tau^T ETA tau, with tau transported to the face base.
    Neither quantity is asserted to be a continuum Riemann/Kretschmann scalar.
    """
    holonomy_trace_defect = np.empty(240, dtype=float)
    torsion_minkowski_square = np.empty(240, dtype=float)
    face_vertices = np.empty((240, 4), dtype=np.int64)
    links, coframes = data["links"], data["coframes"]
    for k, (base, vi, vij, vj) in enumerate(q6_square_faces()):
        loop = (base, vi, vij, vj, base)
        transport = np.eye(4)
        torsion = np.zeros(4)
        for u, v in zip(loop[:-1], loop[1:]):
            torsion += np.linalg.solve(transport, coframes[(u, v)])
            transport = links[(u, v)] @ transport
        holonomy_trace_defect[k] = float(np.trace(transport) - 4.0)
        torsion_minkowski_square[k] = float(torsion @ ETA @ torsion)
        face_vertices[k] = (base, vi, vij, vj)

    vertex_observables = np.zeros((64, 2), dtype=float)
    counts = np.zeros(64, dtype=int)
    face_values = np.column_stack(
        (holonomy_trace_defect, torsion_minkowski_square)
    )
    for k, vertices in enumerate(face_vertices):
        vertex_observables[vertices] += face_values[k]
        counts[vertices] += 1
    if np.any(counts == 0):
        raise RuntimeError("some Q6 vertices have no incident square faces")
    vertex_observables /= counts[:, None]
    return {
        "face_holonomy_trace_defect": holonomy_trace_defect,
        "face_torsion_minkowski_square": torsion_minkowski_square,
        "face_vertices": face_vertices,
        "vertex_observables": vertex_observables,
        "vertex_face_counts": counts,
    }


def _weighted_expectation(probabilities, values):
    return np.asarray(probabilities) @ np.asarray(values)


def _finite_difference_response(coordinates, theta, values, step=1e-6):
    """Central finite-difference derivative of E_theta[values]."""
    d = len(theta)
    out = np.empty((d, values.shape[1]), dtype=float)
    for j in range(d):
        delta = np.zeros(d)
        delta[j] = step
        p_plus, _, _ = exponential_family(coordinates, theta + delta)
        p_minus, _, _ = exponential_family(coordinates, theta - delta)
        out[j] = (
            _weighted_expectation(p_plus, values)
            - _weighted_expectation(p_minus, values)
        ) / (2.0 * step)
    return out


def fisher_cartan_bridge_audit(theta=DEFAULT_THETA):
    """Build the Fisher tensor on T163 coordinates and couple to T169 Cartan data."""
    theta = np.asarray(theta, dtype=float)
    geometry = build_lorentzian_links()
    coordinates = np.asarray(geometry["coordinates"], dtype=float)
    probabilities, scores, fisher = exponential_family(coordinates, theta)
    cartan = _face_cartan_invariants(geometry)
    observables = cartan["vertex_observables"]
    means = _weighted_expectation(probabilities, observables)
    centred_observables = observables - means
    # For an exponential family, d E[O_A] / d theta_i = Cov(O_A, X_i).
    response = (scores * probabilities[:, None]).T @ centred_observables
    response_fd = _finite_difference_response(coordinates, theta, observables)
    response_residual = float(np.max(np.abs(response - response_fd)))

    p0, _, fisher0 = exponential_family(coordinates, np.zeros(4))
    eigenvalues = np.linalg.eigvalsh(fisher)
    baseline_residual = float(np.linalg.norm(fisher0 - FISHER_BASELINE))
    report = {
        "status": "FINITE_Q6_FISHER_RESPONSE_COUPLED_TO_T163_T169_CARTAN_DIAGNOSTICS",
        "epistemic_status": "NUMERICALLY_VERIFIED_FINITE_CARRIER_AUDIT",
        "carrier": {
            "vertices": 64,
            "edges": 192,
            "square_faces": 240,
            "coordinate_4_cells": 60,
            "coordinate_3_cubes": 160,
            "freudenthal_4_simplices": 1440,
            "geometry_source": "existing T163 cut-project coordinates and T169 SL(2,C) links",
            "raw_4_complex_is_branched": True,
        },
        "statistical_model": {
            "family": "p_v(theta) = exp(theta dot X_v) / Z(theta)",
            "natural_parameter": theta.tolist(),
            "parameter_dimension": 4,
            "probability_sum": float(probabilities.sum()),
            "minimum_probability": float(probabilities.min()),
            "maximum_probability": float(probabilities.max()),
            "fisher_matrix": fisher.tolist(),
            "fisher_eigenvalues": eigenvalues.tolist(),
            "fisher_rank": int(np.linalg.matrix_rank(fisher, tol=1e-11)),
            "fisher_is_positive_definite": bool(np.min(eigenvalues) > 0.0),
            "uniform_theta_zero_fisher": fisher0.tolist(),
            "uniform_baseline_expected": FISHER_BASELINE.tolist(),
            "uniform_baseline_residual": baseline_residual,
            "note": "Fisher is a positive information metric on natural-parameter space, not the Lorentzian spacetime metric.",
        },
        "cartan_observables": {
            "face_holonomy_trace_defect_min_mean_max": [
                float(cartan["face_holonomy_trace_defect"].min()),
                float(cartan["face_holonomy_trace_defect"].mean()),
                float(cartan["face_holonomy_trace_defect"].max()),
            ],
            "face_torsion_minkowski_square_min_mean_max": [
                float(cartan["face_torsion_minkowski_square"].min()),
                float(cartan["face_torsion_minkowski_square"].mean()),
                float(cartan["face_torsion_minkowski_square"].max()),
            ],
            "vertex_face_incidence_min_max": [
                int(cartan["vertex_face_counts"].min()),
                int(cartan["vertex_face_counts"].max()),
            ],
            "probability_weighted_vertex_observable_means": means.tolist(),
            "gauge_invariant_observable_definitions": {
                "curvature_proxy": "trace(H_face)-4; invariant under Lorentz conjugation",
                "torsion_proxy": "tau_face^T ETA tau_face; invariant under Lorentz transformation at face base",
            },
            "warning": "These are finite-lattice Cartan diagnostics, not continuum Ricci or Kretschmann scalars.",
        },
        "fisher_cartan_coupling": {
            "response_definition": "d E_theta[O_A] / d theta_i = Cov_theta(X_i,O_A)",
            "response_matrix_axes": ["four T163 natural parameters", "holonomy-trace and torsion-Minkowski observables"],
            "response_matrix": response.tolist(),
            "finite_difference_response_matrix": response_fd.tolist(),
            "maximum_analytic_vs_finite_difference_residual": response_residual,
        },
        "limits": [
            "no identification of positive Fisher with the Lorentzian metric",
            "no derived lapse or Schwarzschild mass parameter",
            "no radial areal coordinate or Schwarzschild exterior matching",
            "no Kruskal extension or horizon regularity claim",
            "no continuum curvature scalar or smooth 4-manifold claim",
            "the T163 branched-complex obstruction remains",
        ],
    }
    checks = {
        "probabilities_normalized": abs(report["statistical_model"]["probability_sum"] - 1.0) < 1e-12,
        "fisher_symmetric": np.allclose(fisher, fisher.T, atol=1e-13),
        "fisher_positive_definite": bool(np.min(eigenvalues) > 1e-12),
        "fisher_rank_four": int(np.linalg.matrix_rank(fisher, tol=1e-11)) == 4,
        "uniform_fisher_baseline": baseline_residual < 1e-11,
        "cartan_face_count": len(cartan["face_holonomy_trace_defect"]) == 240,
        "vertex_incidence_uniform": bool(np.all(cartan["vertex_face_counts"] == 15)),
        "response_matches_finite_difference": response_residual < 2e-8,
    }
    report["checks"] = checks
    report["all_checks_pass"] = bool(all(checks.values()))
    if not report["all_checks_pass"]:
        raise AssertionError(f"Fisher–Cartan bridge audit failed: {checks}")
    return report


def main():
    report = fisher_cartan_bridge_audit()
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    main()
