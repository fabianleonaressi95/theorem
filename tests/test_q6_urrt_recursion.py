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
