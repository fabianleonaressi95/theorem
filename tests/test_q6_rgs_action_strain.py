import numpy as np

from audits.morphodynamics.q6_rgs_action_strain import (
    derived_strain_modes, action_derived_metric_hamiltonian,
)


def test_rgs_strain_hessian_is_positive_and_full_rank():
    result = derived_strain_modes()
    values = result["eigenvalues"]
    assert values.shape == (10,)
    assert np.all(values > 0)
    assert result["response_rank"] == 10
    assert np.allclose(result["hessian"], result["hessian"].T, atol=1e-12)


def test_hessian_modes_are_symmetric_frobenius_orthonormal():
    modes = derived_strain_modes()["modes"]
    assert modes.shape == (10, 4, 4)
    for mode in modes:
        assert np.allclose(mode, mode.T, atol=1e-12)
    gram = np.einsum("aij,bij->ab", modes, modes)
    assert np.allclose(gram, np.eye(10), atol=1e-10)


def test_action_derived_metric_is_symmetric_positive_semidefinite():
    H = action_derived_metric_hamiltonian(0.41, amplitude=0.02)
    assert H.shape == (64, 64)
    assert np.allclose(H, H.T, atol=1e-12)
    assert np.linalg.eigvalsh(H).min() > -1e-9
    assert np.linalg.norm(H @ np.ones(64)) < 1e-8


def test_action_derived_ground_state_berry_control_is_trivial():
    from audits.morphodynamics.q6_rgs_action_strain import action_derived_berry_holonomy
    result = action_derived_berry_holonomy(
        band_index=0, amplitude=0.02, steps=24
    )
    assert result["minimum_spectral_gap"] > 1e-9
    assert result["minimum_neighbor_overlap"] > 0.99
    assert abs(result["berry_phase_radians"]) < 1e-7
