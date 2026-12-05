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


def test_green_kubo_integral_matches_spectral_sum():
    from src.q6_u1_antitwin_electrostatics import q6_green_kubo_response

    A = np.diag([1.0, 2.0])
    Sigma = np.diag([2.0, 3.0])
    B = np.eye(2)
    result = q6_green_kubo_response(A, Sigma, B, kBT=2.0, volume=5.0)
    assert result["converges"]
    assert result["stationary_ou_compatible"]
    assert np.allclose(result["integral"], np.diag([2.0, 1.5]))
    assert np.allclose(result["normalized_response"], np.diag([0.2, 0.15]))
    assert np.allclose(A @ Sigma + Sigma @ A, np.diag([4.0, 12.0]))


def test_green_kubo_zero_mode_observable_controls_convergence():
    from src.q6_u1_antitwin_electrostatics import q6_green_kubo_response

    A = np.diag([0.0, 2.0])
    Sigma = np.eye(2)
    divergent = q6_green_kubo_response(A, Sigma, np.array([1.0, 0.0]))
    assert not divergent["converges"]
    assert divergent["integral"] is None
    convergent = q6_green_kubo_response(A, Sigma, np.array([0.0, 1.0]))
    assert convergent["converges"]
    assert np.allclose(convergent["integral"], [[0.5]])
    assert convergent["stationary_ou_compatible"]


def test_green_kubo_rejects_non_psd_relaxation():
    from src.q6_u1_antitwin_electrostatics import q6_green_kubo_response

    with pytest.raises(ValueError, match="positive semidefinite"):
        q6_green_kubo_response(np.diag([1.0, -0.1]), np.eye(2), np.ones(2))
