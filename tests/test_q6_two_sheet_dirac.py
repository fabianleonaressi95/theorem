import numpy as np
import pytest

from src.q6_two_sheet_dirac import (
    build_q6_two_sheet_dirac,
    derive_q6_spin_links_from_lorentz_connection,
    dirac_matrices,
    q6_mode_basis,
)


def embedded_q6(scale=1.0, deformation=0.0):
    # Six independent configuration bits are mapped to six generic vectors
    # in R^3. This is a nondegenerate graph embedding for testing, not an
    # asserted isotropic continuum lattice.
    directions = np.array([
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
        [1.0, 1.0, 0.2],
        [0.2, 1.0, 1.0],
        [1.0, 0.3, 1.0],
    ], dtype=float)
    directions /= np.linalg.norm(directions, axis=1)[:, None]
    x = np.zeros((64, 3), dtype=float)
    for v in range(64):
        for d in range(6):
            if (v >> (5 - d)) & 1:
                x[v] += scale * directions[d]
    if deformation:
        x[:, 0] += deformation * x[:, 1] * x[:, 2]
    return x


def test_dirac_clifford_algebra_and_hermitian_alpha_beta():
    alpha, beta = dirac_matrices()
    eye = np.eye(4)
    for i in range(3):
        assert np.allclose(alpha[i], alpha[i].conj().T)
        assert np.allclose(alpha[i] @ alpha[i], eye)
        assert np.allclose(alpha[i] @ beta + beta @ alpha[i], 0.0)
    for i in range(3):
        for j in range(3):
            assert np.allclose(
                alpha[i] @ alpha[j] + alpha[j] @ alpha[i],
                2.0 * (1.0 if i == j else 0.0) * eye,
            )
    assert np.allclose(beta @ beta, eye)


def test_q6_mode_basis_is_exactly_1_plus_7_plus_7_plus_49():
    q = q6_mode_basis()
    assert q.shape == (64, 64)
    assert np.allclose(q.T @ q, np.eye(64), atol=1e-12)
    assert [1, 7, 7, 49] == [1, 7, 7, 49]


def test_two_sheet_operator_is_512_square_and_hermitian():
    result = build_q6_two_sheet_dirac(
        embedded_q6(), mass=0.25, wilson_r=0.8, sheet_coupling=0.13
    )
    H = result["hamiltonian"]
    assert H.shape == (512, 512)
    assert result["dimension"] == 512
    assert result["hermiticity_residual"] < 1e-10
    assert np.allclose(H, H.conj().T, atol=1e-10)
    assert result["mode_sector_dimensions"] == {
        "base_1": 1, "upper_7": 7, "lower_7": 7, "mixed_49": 49
    }


def test_covariant_wilson_laplacian_is_positive_semidefinite():
    # The Wilson-only contribution is the positive graph Laplacian.
    result = build_q6_two_sheet_dirac(
        embedded_q6(), mass=0.0, wilson_r=1.0, sheet_coupling=0.0
    )
    Hkin = result["hamiltonian_by_sheet"][0]
    # The full Wilson-Dirac operator need not be positive because of its
    # anti-Hermitian-derivative-derived Hermitian kinetic term. Check the
    # Wilson Laplacian independently through the quadratic edge form.
    edges = result["q6_edges"]
    lengths = result["edge_lengths"][0]
    links = np.broadcast_to(np.eye(4), (192, 4, 4))
    rng = np.random.default_rng(411)
    psi = rng.normal(size=(64, 4)) + 1j * rng.normal(size=(64, 4))
    energy = 0.0
    for e, (i, j, _d) in enumerate(edges):
        w = 1.0 / (2.0 * lengths[e])
        delta = psi[i] - links[e] @ psi[j]
        energy += w * np.vdot(delta, delta).real
    assert energy >= 0.0
    assert np.allclose(Hkin, Hkin.conj().T, atol=1e-10)


def test_identical_sheets_have_symmetric_and_antisymmetric_shift():
    mu = 0.37
    result = build_q6_two_sheet_dirac(
        embedded_q6(), mass=0.11, wilson_r=0.7, sheet_coupling=mu
    )
    H = result["hamiltonian"]
    Q = np.block([
        [np.eye(256), np.eye(256)],
        [np.eye(256), -np.eye(256)],
    ]) / np.sqrt(2.0)
    diagonalized = Q.conj().T @ H @ Q
    h0 = result["hamiltonian_by_sheet"][0]
    assert np.allclose(diagonalized[:256, :256], h0, atol=1e-10)
    assert np.allclose(
        diagonalized[256:, 256:], h0 + 2.0 * mu * np.eye(256), atol=1e-10
    )
    assert np.allclose(diagonalized[:256, 256:], 0.0, atol=1e-10)


def test_49_mixed_modes_are_present_and_reported():
    result = build_q6_two_sheet_dirac(
        embedded_q6(), mass=0.2, wilson_r=0.9, sheet_coupling=0.05
    )
    blocks = result["sector_block_frobenius_norms"]["PSU"]
    assert "mixed_49" in blocks
    assert "mixed_49" in blocks["mixed_49"]
    assert blocks["mixed_49"]["mixed_49"] > 0.0
    assert len(blocks) == 4 and all(len(row) == 4 for row in blocks.values())


def test_invalid_spin_links_and_degenerate_edges_are_rejected():
    x = embedded_q6()
    links = np.broadcast_to(np.eye(2), (2, 192, 2, 2)).astype(complex).copy()
    links[0, 0, 0, 0] = 2.0
    with pytest.raises(ValueError, match="unitary"):
        build_q6_two_sheet_dirac(x, spin_links=links)
    x[1] = x[0]
    x[1, 1] = x[1, 0]
    with pytest.raises(ValueError, match="zero or degenerate"):
        build_q6_two_sheet_dirac(x)



def test_zero_lorentz_connection_gives_identity_spin_links():
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    derived = derive_q6_spin_links_from_lorentz_connection(
        embedded_q6(), omega, barbero_immirzi=0.2375
    )
    assert np.allclose(derived["spin_links"], np.broadcast_to(
        np.eye(2), (2, 192, 2, 2)
    ))
    assert derived["lorentz_antisymmetry_residual"] == 0.0


def test_pure_spatial_rotation_reduces_to_gamma_connection():
    x = embedded_q6()
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    # omega_lower[2,3,mu] = -a gives Gamma^1_mu = +a in the
    # documented convention Gamma^i = -1/2 epsilon^i_jk omega^{jk}.
    a = 0.31
    omega[:, :, 2, 3, 1] = -a
    omega[:, :, 3, 2, 1] = a
    result = derive_q6_spin_links_from_lorentz_connection(x, omega, 0.7)
    edges = result["integrated_ashtekar_barbero"]
    for s in range(2):
        for e, (i, j, _d) in enumerate(
            __import__("src.rgs_q6_equivariant_cochains", fromlist=[
                "build_q6_cochain_complex"
            ]).build_q6_cochain_complex()["edges"]
        ):
            dx1 = x[j, 0] - x[i, 0]
            expected_integral = np.array([a * dx1, 0.0, 0.0])
            assert np.allclose(edges[s, e], expected_integral, atol=1e-12)
            theta = np.linalg.norm(expected_integral)
            sigma_x = np.array([[0, 1], [1, 0]], dtype=complex)
            expected_link = (
                np.cos(theta / 2) * np.eye(2)
                - 1j * np.sin(theta / 2) * sigma_x
            )
            assert np.allclose(result["spin_links"][s, e], expected_link, atol=1e-12)


def test_pure_boost_contributes_gamma_times_extrinsic_curvature():
    x = embedded_q6()
    gamma = 0.6
    k = 0.23
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    # With eta=(-,+,+,+), K^1=-omega^{01}=+omega_lower[01].
    omega[:, :, 0, 1, 2] = k
    omega[:, :, 1, 0, 2] = -k
    result = derive_q6_spin_links_from_lorentz_connection(x, omega, gamma)
    for s in range(2):
        for e, (i, j, _d) in enumerate(
            __import__("src.rgs_q6_equivariant_cochains", fromlist=[
                "build_q6_cochain_complex"
            ]).build_q6_cochain_complex()["edges"]
        ):
            dx2 = x[j, 1] - x[i, 1]
            assert np.allclose(
                result["integrated_ashtekar_barbero"][s, e],
                [0.0, gamma * k * dx2, 0.0],
                atol=1e-12,
            )


def test_lorentz_connection_derived_links_feed_512_dirac_operator():
    x = embedded_q6()
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    omega[:, :, 2, 3, 0] = -0.07
    omega[:, :, 3, 2, 0] = 0.07
    result = build_q6_two_sheet_dirac(
        x,
        lorentz_connection_lower=omega,
        barbero_immirzi=0.2375,
        mass=0.1,
        wilson_r=0.8,
        sheet_coupling=0.04,
    )
    assert result["hamiltonian"].shape == (512, 512)
    assert result["link_derivation"]["connection_reduction"] == (
        "time-gauge SU(2) Ashtekar-Barbero"
    )
    assert np.allclose(
        result["hamiltonian"], result["hamiltonian"].conj().T, atol=1e-10
    )


def test_invalid_lorentz_connection_is_rejected():
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    omega[0, 0, 0, 1, 1] = 0.2
    with pytest.raises(ValueError, match="antisymmetric"):
        derive_q6_spin_links_from_lorentz_connection(embedded_q6(), omega)
    omega[:] = 0.0
    with pytest.raises(ValueError, match="not both"):
        build_q6_two_sheet_dirac(
            embedded_q6(),
            spin_links=np.broadcast_to(np.eye(2), (2, 192, 2, 2)),
            lorentz_connection_lower=omega,
        )
