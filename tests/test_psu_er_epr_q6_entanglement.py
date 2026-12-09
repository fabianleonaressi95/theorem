import numpy as np
import pytest

from src.psu_er_epr_q6_entanglement import (
    entanglement_entropy,
    q6_sector_labels,
    q6_sector_probability_matrix,
    reduced_density_matrix_plus,
    schmidt_probabilities,
)


def test_q6_basis_preserves_one_seven_seven_forty_nine_partition():
    labels = q6_sector_labels()
    assert len(labels) == 64
    assert labels[0] == "(0,0)"
    assert labels[1:8] == tuple(f"({a},0)" for a in range(1, 8))
    assert labels[8:15] == tuple(f"(0,{b})" for b in range(1, 8))
    assert len(labels[15:]) == 49


def test_product_state_has_zero_entanglement():
    state = np.zeros((64, 64), dtype=complex)
    state[0, 15] = 1.0
    assert entanglement_entropy(state) == pytest.approx(0.0, abs=1e-12)
    assert np.count_nonzero(schmidt_probabilities(state) > 1e-12) == 1


def test_maximally_entangled_state_has_log_64_entropy():
    state = np.eye(64, dtype=complex) / 8.0
    assert entanglement_entropy(state) == pytest.approx(np.log(64), abs=1e-12)
    assert np.allclose(schmidt_probabilities(state), np.full(64, 1 / 64))


def test_reduced_density_matrix_is_positive_and_unit_trace():
    rng = np.random.default_rng(20261208)
    state = rng.normal(size=(64, 64)) + 1j * rng.normal(size=(64, 64))
    rho = reduced_density_matrix_plus(state)
    assert np.trace(rho) == pytest.approx(1.0 + 0j, abs=1e-12)
    assert np.allclose(rho, rho.conj().T)
    assert np.linalg.eigvalsh(rho).min() >= -1e-12


def test_sector_block_weights_are_normalized_and_keep_mixed_49_block():
    state = np.zeros((64, 64), dtype=complex)
    state[15, 15] = 3.0
    state[0, 0] = 4.0
    weights = q6_sector_probability_matrix(state)
    assert weights.shape == (4, 4)
    assert weights.sum() == pytest.approx(1.0)
    assert weights[3, 3] == pytest.approx(9 / 25)
    assert weights[0, 0] == pytest.approx(16 / 25)


@pytest.mark.parametrize("base", [0.0, 1.0, -2.0])
def test_invalid_entropy_log_base_is_rejected(base):
    state = np.eye(64)
    with pytest.raises(ValueError):
        entanglement_entropy(state, base=base)


@pytest.mark.parametrize("state", [np.zeros((64, 64)), np.zeros((8, 8))])
def test_zero_or_wrong_shape_state_is_rejected(state):
    with pytest.raises(ValueError):
        entanglement_entropy(state)
