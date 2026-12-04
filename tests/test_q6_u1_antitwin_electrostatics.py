import numpy as np
import pytest

from src.q6_u1_antitwin_electrostatics import (
    audit_q6_u1_antitwin,
    q6_antitwin_link,
    q6_poisson_matrix,
    q6_u1_gauge_transform,
    q6_u1_plaquette_angles,
    q6_u1_wilson_action,
    solve_q6_poisson,
)


def test_q6_u1_gauge_invariance_and_antitwin_audit():
    report = audit_q6_u1_antitwin()
    assert report["all_checks_passed"], report["checks"]


def test_q6_wilson_action_invariant_under_arbitrary_vertex_gauge():
    rng = np.random.default_rng(42)
    theta = rng.uniform(-np.pi, np.pi, 192)
    alpha = rng.uniform(-np.pi, np.pi, 64)
    transformed = q6_u1_gauge_transform(theta, alpha)
    assert np.allclose(
        np.exp(1j * q6_u1_plaquette_angles(theta)),
        np.exp(1j * q6_u1_plaquette_angles(transformed)),
        atol=1e-11,
    )
    assert q6_u1_wilson_action(theta) == pytest.approx(
        q6_u1_wilson_action(transformed), abs=1e-10
    )


def test_poisson_compatibility_and_zero_mean_solution():
    rho = np.zeros(64)
    rho[0], rho[1] = 1.0, -1.0
    result = solve_q6_poisson(rho)
    assert result["residual"] < 1e-10
    assert abs(result["mean_potential"]) < 1e-12
    assert result["energy"] >= 0.0
    with pytest.raises(ValueError, match="sum"):
        solve_q6_poisson(np.ones(64))


def test_antitwin_sheet_exchange_inverts_link():
    theta = np.linspace(-1.0, 1.0, 192)
    U = q6_antitwin_link(theta)
    tau1 = np.array([[0, 1], [1, 0]], dtype=complex)
    for link in U:
        assert np.allclose(tau1 @ link @ tau1, np.linalg.inv(link), atol=1e-12)


def test_poisson_matrix_is_symmetric_positive_semidefinite():
    L = q6_poisson_matrix()
    assert np.allclose(L, L.T, atol=1e-12)
    assert np.linalg.eigvalsh(L)[0] >= -1e-10
    assert np.linalg.matrix_rank(L, tol=1e-9) == 63
