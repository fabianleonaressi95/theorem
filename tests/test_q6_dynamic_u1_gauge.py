import numpy as np

from scripts.q6_dynamic_u1_gauge import (
    q6_cube_incidence,
    plaquette_angles,
    wilson_plaquettes,
    wilson_action,
    wilson_link_gradient,
    q6_matter_link_current,
    q6_covariant_laplacian,
    two_sector_gauge_accelerations,
    two_sector_gauge_energy,
)
from scripts.audit_q6_urrt_recursion import q6_incidence_matrices


def test_exact_cubical_bianchi_boundary_squared_zero():
    _, d1, _, _ = q6_incidence_matrices()
    d2, cubes = q6_cube_incidence()
    assert d2.shape == (160, 240)
    assert len(cubes) == 160
    assert np.array_equal(d2 @ d1, np.zeros((160, 192), dtype=np.int64))


def test_plaquette_holonomy_is_invariant_under_vertex_gauge_transform():
    from scripts.audit_q6_urrt_recursion import gauge_transform_link_phases
    rng = np.random.default_rng(501)
    a = rng.normal(size=192)
    chi = rng.normal(size=64)
    a_prime = gauge_transform_link_phases(a, chi)
    assert np.allclose(wilson_plaquettes(a_prime), wilson_plaquettes(a),
                       atol=2e-13, rtol=2e-13)
    assert np.allclose(plaquette_angles(a_prime), plaquette_angles(a),
                       atol=2e-13, rtol=2e-13)


def test_wilson_action_gradient_matches_finite_difference():
    rng = np.random.default_rng(502)
    a = rng.normal(scale=0.2, size=192)
    beta_g, eps = 0.73, 1e-6
    analytic = wilson_link_gradient(a, beta_g)
    numerical = np.empty(192)
    for e in range(192):
        direction = np.zeros(192)
        direction[e] = eps
        numerical[e] = (wilson_action(a + direction, beta_g)
                        - wilson_action(a - direction, beta_g)) / (2 * eps)
    assert np.allclose(analytic, numerical, atol=2e-8, rtol=2e-8)


def test_matter_link_gradient_matches_finite_difference():
    rng = np.random.default_rng(503)
    psi = rng.normal(size=64) + 1j * rng.normal(size=64)
    a = rng.normal(scale=0.2, size=192)
    kappa, eps = 0.41, 1e-6
    analytic = q6_matter_link_current(psi, a, kappa)
    numerical = np.empty(192)
    for e in range(192):
        direction = np.zeros(192)
        direction[e] = eps
        plus = np.vdot(psi, q6_covariant_laplacian(psi, a + direction)).real
        minus = np.vdot(psi, q6_covariant_laplacian(psi, a - direction)).real
        numerical[e] = 0.5 * kappa * (plus - minus) / (2 * eps)
    assert np.allclose(analytic, numerical, atol=2e-8, rtol=2e-8)


def test_two_sector_gauge_dynamics_is_exchange_equivariant():
    rng = np.random.default_rng(504)
    state = tuple(rng.normal(size=64) + 1j * rng.normal(size=64)
                  for _ in range(4))
    a = rng.normal(scale=0.1, size=192)
    direct = two_sector_gauge_accelerations(state, a)
    swapped_state = (state[1], state[0], state[3], state[2])
    swapped = two_sector_gauge_accelerations(swapped_state, a)
    assert np.allclose(direct[0], swapped[1], atol=2e-13, rtol=2e-13)
    assert np.allclose(direct[1], swapped[0], atol=2e-13, rtol=2e-13)
    assert np.allclose(direct[2], swapped[2], atol=2e-13, rtol=2e-13)


def test_two_sector_hamiltonian_is_exchange_invariant():
    rng = np.random.default_rng(505)
    state = tuple(rng.normal(size=64) + 1j * rng.normal(size=64)
                  for _ in range(4))
    a = rng.normal(scale=0.1, size=192)
    adot = rng.normal(scale=0.1, size=192)
    swapped = (state[1], state[0], state[3], state[2])
    assert abs(two_sector_gauge_energy(state, a, adot)
               - two_sector_gauge_energy(swapped, a, adot)) < 1e-12
