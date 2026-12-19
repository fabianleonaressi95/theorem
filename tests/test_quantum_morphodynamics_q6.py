"""Regression tests for the finite Q6 quantum/edge-feedback pilot."""
import numpy as np

from scripts.audits.audit_quantum_morphodynamics_q6 import (
    count_q6_squares,
    q6_complex,
    simulate,
)


def test_q6_incidence_and_hodge_laplacian_invariants():
    edges, d0, laplacian = q6_complex()
    assert len(edges) == 192
    assert d0.shape == (192, 64)
    assert np.linalg.matrix_rank(laplacian) == 63
    assert count_q6_squares() == 240
    expected = np.repeat(2.0 * np.arange(7), [1, 6, 15, 20, 15, 6, 1])
    assert np.allclose(np.linalg.eigvalsh(laplacian), expected, atol=1e-10)


def test_static_and_coupled_density_matrices_remain_physical():
    for eta in (0.0, 0.5):
        result = simulate(eta=eta, steps=30)
        assert result["trace_error"] < 1e-10
        assert result["hermiticity_residual"] < 1e-10
        assert result["minimum_density_eigenvalue"] > -1e-10
        assert result["minimum_edge_weight"] > 0.0


def test_feedback_is_inactive_at_zero_coupling_and_changes_edge_geometry():
    static = simulate(eta=0.0)
    zero_feedback = simulate(eta=0.0)
    coupled = simulate(eta=0.5)
    assert static["edge_weight_relative_spread"] == 0.0
    assert zero_feedback["edge_weight_relative_spread"] == 0.0
    assert coupled["edge_weight_relative_spread"] > 1e-14
