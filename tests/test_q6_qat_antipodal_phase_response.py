import pytest
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import q6_qat_antipodal_phase_response as model

def test_q6_counts_and_cap_support():
    assert model.N_VERTICES == 64
    assert sum(1 for v in range(64) for i in range(6) if not ((v >> i) & 1)) == 192
    a = model.cap_observable()
    assert np.count_nonzero(a > 0) == 7
    assert np.count_nonzero(a < 0) == 7
    assert np.count_nonzero(a == 0) == 50
    assert np.array_equal(a[[v ^ 63 for v in range(64)]], -a)

def test_phase_family_has_nonzero_plaquette_curvature():
    eps = 0.17
    flux = model.plaquette_flux_01(0, eps)
    assert np.isclose(abs(flux), 2 * abs(eps))
    assert not np.isclose(np.exp(1j * flux), 1.0)

def test_antipodal_hamiltonian_covariance():
    eps = 0.13
    s = model.antipode_permutation_matrix()
    assert np.allclose(s @ model.hamiltonian(eps) @ s.T,
                       model.hamiltonian(-eps), atol=1e-12)

def test_gauge_covariance_by_unitary_conjugation():
    eps = 0.09
    alpha = np.linspace(-0.4, 0.7, 64)
    h_gauge = model.gauge_transformed_hamiltonian(eps, alpha)
    d = np.diag(np.exp(1j * alpha))
    expected = d @ model.hamiltonian(eps) @ d.conjugate().T
    assert np.allclose(h_gauge, expected, atol=1e-12)
    assert np.allclose(h_gauge, h_gauge.conjugate().T, atol=1e-12)

def test_polarization_is_odd_under_epsilon_reversal():
    eps = 0.07
    for t in (0.1, 0.3, 0.7):
        assert np.isclose(model.polarization(eps, t),
                          -model.polarization(-eps, t), atol=2e-10)

def test_susceptibility_is_finite_and_not_assumed_nonzero():
    for t in (0.1, 0.3, 0.7):
        assert np.isfinite(model.cap_susceptibility(t))



def test_q6_equator_feec_m1_is_antipodally_invariant():
    from scripts.audit_rgs_q6_equator_triplets import (
        assemble_intrinsic_q6_m1, build_equator_data,
    )
    states = np.array([[((v >> k) & 1) for k in range(6)] for v in range(64)], dtype=int)
    edges = np.array([
        (v, v ^ (1 << k), k)
        for v in range(64) for k in range(6) if v < (v ^ (1 << k))
    ], dtype=int)
    data = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    p, s = data["antipode_edge_permutation"], data["antipode_edge_sign"]
    R = np.zeros((192, 192))
    R[np.arange(192), p] = s
    assert np.linalg.eigvalsh(M1).min() > 0
    assert np.max(np.abs(R.T @ M1 @ R - M1)) < 1e-13


def test_q6_equator_feec_m1_has_only_cross_side_interface_coupling():
    from scripts.audit_rgs_q6_equator_triplets import (
        assemble_intrinsic_q6_m1, build_equator_data,
    )
    states = np.array([[((v >> k) & 1) for k in range(6)] for v in range(64)], dtype=int)
    edges = np.array([
        (v, v ^ (1 << k), k)
        for v in range(64) for k in range(6) if v < (v ^ (1 << k))
    ], dtype=int)
    data = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    lo, hi = data["lower_edges"], data["upper_edges"]
    assert np.max(np.abs(M1[np.ix_(lo, lo)] - (5/3)*np.eye(60))) < 1e-13
    assert np.max(np.abs(M1[np.ix_(hi, hi)] - (5/3)*np.eye(60))) < 1e-13
    cross = M1[np.ix_(lo, hi)]
    assert np.count_nonzero(cross) == 180
    assert np.max(np.abs(cross)) == pytest.approx(1/6)
