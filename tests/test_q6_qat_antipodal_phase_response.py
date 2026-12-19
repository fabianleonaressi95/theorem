import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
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
