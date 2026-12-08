import numpy as np
import pytest

from src.psu_q6_zero_point_energy import (
    coupled_q6_stiffness,
    q6_gaussian_face_entanglement,
    q6_sector_vacuum_energy_weights,
    q6_vacuum_energy_shift,
    q6_zero_point_energy,
)


def test_uncoupled_two_face_zero_point_energy_is_sum_of_128_oscillators():
    w = np.linspace(0.5, 2.0, 64)
    expected = np.sum(w)  # two faces, each contributes hbar/2 * sum(w)
    assert q6_zero_point_energy(w, coupling=0.0) == pytest.approx(expected)


def test_coupling_shifts_zero_point_energy_upward():
    w = np.ones(64)
    assert q6_vacuum_energy_shift(w, coupling=0.7) > 0


def test_identical_mode_spectrum_has_analytic_coupled_vacuum_energy():
    w = np.ones(64)
    kappa = 1.5
    expected = 0.5 * 64 * (1.0 + np.sqrt(1.0 + 2 * kappa))
    assert q6_zero_point_energy(w, kappa) == pytest.approx(expected)


def test_stiffness_is_symmetric_positive_definite():
    w = np.linspace(0.8, 1.4, 64)
    K = coupled_q6_stiffness(w, 0.3)
    assert K.shape == (128, 128)
    assert np.allclose(K, K.T)
    assert np.linalg.eigvalsh(K).min() > 0


def test_uncoupled_ground_state_has_zero_face_entanglement():
    result = q6_gaussian_face_entanglement(np.ones(64), coupling=0.0)
    assert result["entropy_nats"] == pytest.approx(0.0, abs=1e-10)
    assert np.allclose(result["symplectic_eigenvalues"], 0.5, atol=1e-10)


def test_coupling_generates_gaussian_entanglement():
    result = q6_gaussian_face_entanglement(np.ones(64), coupling=0.8)
    assert result["entropy_nats"] > 0
    assert np.all(result["symplectic_eigenvalues"] > 0.5)


def test_sector_vacuum_weights_preserve_1_7_7_49_partition():
    result = q6_sector_vacuum_energy_weights(np.ones(64), coupling=0.2)
    assert result["face_sector_weights"].shape == (2, 4)
    assert result["sector_names"] == ("1", "7_upper", "7_lower", "49_mixed")
    assert result["face_sector_weights"].sum() == pytest.approx(result["total"])


@pytest.mark.parametrize("bad", [0.0, -1.0, np.nan])
def test_invalid_frequencies_rejected(bad):
    w = np.ones(64)
    w[0] = bad
    with pytest.raises(ValueError):
        q6_zero_point_energy(w)


def test_negative_coupling_rejected_in_stable_model():
    with pytest.raises(ValueError):
        coupled_q6_stiffness(np.ones(64), -0.1)
