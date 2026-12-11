import numpy as np

from scripts.audit_q6_urrt_recursion import (
    hamiltonian,
    phase_coherence,
    q6_incidence_matrices,
    q6_graph_laplacian,
    run_experiment,
    u1_charge,
)


def test_q6_incidence_chain_identity_exact():
    d0, d1, edges, faces = q6_incidence_matrices()
    assert d0.shape == (192, 64)
    assert d1.shape == (240, 192)
    assert len(edges) == 192
    assert len(faces) == 240
    assert np.array_equal(d1 @ d0, np.zeros((240, 64), dtype=np.int64))


def test_q6_graph_laplacian_is_symmetric_positive_semidefinite():
    laplacian = q6_graph_laplacian()
    assert laplacian.shape == (64, 64)
    assert np.allclose(laplacian, laplacian.T, atol=0.0, rtol=0.0)
    assert np.allclose(laplacian @ np.ones(64), 0.0, atol=0.0, rtol=0.0)
    assert np.linalg.eigvalsh(laplacian).min() >= -1.0e-12


def test_deterministic_recursion_controls_energy_and_u1_charge():
    result = run_experiment()
    assert result["relative_energy_drift"] < 5.0e-5
    assert result["absolute_charge_drift"] < 1.0e-12
    assert abs(
        result["phase_coherence_final"] - result["phase_coherence_initial"]
    ) > 1.0e-3


def test_u1_charge_and_hamiltonian_are_real_scalars():
    psi = np.ones(64, dtype=np.complex128) * (1.0 + 0.2j)
    velocity = np.ones(64, dtype=np.complex128) * (0.03 - 0.01j)
    laplacian = q6_graph_laplacian()
    assert isinstance(u1_charge(psi, velocity), float)
    assert isinstance(
        hamiltonian(psi, velocity, laplacian, 0.2, 1.0, 0.2, 0.02),
        float,
    )
    assert 0.0 <= phase_coherence(psi) <= 1.0


def test_gauge_covariant_laplacian_transforms_by_vertex_conjugation():
    from scripts.audit_q6_urrt_recursion import (
        gauge_covariant_laplacian,
        gauge_transform_link_phases,
    )
    rng = np.random.default_rng(77)
    links = rng.normal(size=192)
    chi = rng.normal(size=64)
    transformed = gauge_transform_link_phases(links, chi)
    lu = gauge_covariant_laplacian(links)
    lu_prime = gauge_covariant_laplacian(transformed)
    g = np.exp(1j * chi)
    expected = g[:, None] * lu * np.conj(g[None, :])
    assert np.allclose(lu_prime, expected, atol=5e-14, rtol=5e-14)


def test_gauge_covariant_laplacian_is_hermitian_positive_semidefinite():
    from scripts.audit_q6_urrt_recursion import gauge_covariant_laplacian
    rng = np.random.default_rng(78)
    laplacian = gauge_covariant_laplacian(rng.normal(size=192))
    assert np.allclose(laplacian, laplacian.conj().T, atol=1e-14)
    assert np.linalg.eigvalsh(laplacian).min() >= -1e-12


def test_gauge_invariant_edge_current_satisfies_discrete_continuity():
    from scripts.audit_q6_urrt_recursion import (
        gauge_covariant_laplacian,
        gauge_invariant_edge_current,
        q6_current_divergence,
    )
    rng = np.random.default_rng(79)
    psi = rng.normal(size=64) + 1j * rng.normal(size=64)
    links = rng.normal(size=192)
    kappa = 0.37
    current = gauge_invariant_edge_current(psi, links, kappa)
    laplacian = gauge_covariant_laplacian(links)
    local_charge_rate = -kappa * np.imag(np.conj(psi) * (laplacian @ psi))
    assert np.allclose(
        local_charge_rate + q6_current_divergence(current),
        0.0, atol=2e-13, rtol=2e-13
    )


def test_two_sector_recursion_commutes_with_exchange_involution():
    from scripts.audit_q6_urrt_recursion import (
        q6_graph_laplacian,
        two_sector_verlet_step,
    )
    rng = np.random.default_rng(80)
    state = tuple(
        rng.normal(size=64) + 1j * rng.normal(size=64) for _ in range(4)
    )
    swapped = (state[1], state[0], state[3], state[2])
    laplacian = q6_graph_laplacian()
    direct = two_sector_verlet_step(state, laplacian)
    after_swap = two_sector_verlet_step(swapped, laplacian)
    swap_after = (direct[1], direct[0], direct[3], direct[2])
    assert all(np.allclose(x, y, atol=2e-13, rtol=2e-13)
               for x, y in zip(after_swap, swap_after))


def test_two_sector_total_u1_charge_is_preserved_by_verlet_to_roundoff():
    from scripts.audit_q6_urrt_recursion import run_two_sector_exchange_experiment
    result = run_two_sector_exchange_experiment()
    assert result["absolute_total_charge_drift"] < 1e-12
