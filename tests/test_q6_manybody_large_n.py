import numpy as np

from audits.morphodynamics.q6_manybody_large_n import (
    fock_basis, product_fock_state, q6_manybody_hamiltonian,
    one_body_density_matrix, run_large_n_convergence,
)


def test_fock_basis_and_product_state_normalization():
    assert len(fock_basis(2)) == 2080
    assert len(fock_basis(3)) == 45760
    phi = np.zeros(64, dtype=complex)
    phi[0] = 1 / np.sqrt(2)
    phi[1] = 1j / np.sqrt(2)
    for N in (2, 3):
        psi = product_fock_state(phi, N)
        assert np.isclose(np.vdot(psi, psi).real, 1.0)
        gamma = one_body_density_matrix(psi, N)
        assert np.isclose(np.trace(gamma).real, N)
        assert np.allclose(gamma / N, np.outer(phi, phi.conj()), atol=1e-11)


def test_manybody_hamiltonian_is_hermitian():
    H = q6_manybody_hamiltonian(2, interaction=0.4)
    assert np.max(np.abs((H - H.getH()).data), initial=0.0) < 1e-12


def test_noninteracting_exact_manybody_and_hartree_agree():
    result = run_large_n_convergence(
        particle_numbers=(2, 3), interaction=0.0, final_time=0.025, samples=3
    )
    assert all(r["max_normalized_1rdm_frobenius_error"] < 2e-6
               for r in result["records"])
    assert all(r["max_norm_drift"] < 2e-6 for r in result["records"])
