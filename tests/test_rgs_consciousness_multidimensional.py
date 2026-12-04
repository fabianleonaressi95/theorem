import numpy as np
import pytest
from src.rgs_consciousness_multidimensional import (
    CHANNELS, exchange_residual, phenomenal_bridge_status,
    simulate_multidimensional,
)


def test_channel_set_is_explicit_and_nonphenomenal():
    assert len(CHANNELS) == 7
    assert "phenomenal" not in CHANNELS
    assert phenomenal_bridge_status().startswith("OPEN")


def test_two_sheet_exchange_symmetric_trajectory():
    w = np.array([[0.0, 0.2], [0.2, 0.0]])
    initial = np.zeros((2, 2, len(CHANNELS)))
    initial[:, 0, 0] = 0.1
    result = simulate_multidimensional(w, steps=20, initial=initial,
                                       sheet_coupling=0.15)
    assert result.state.shape == (21, 2, 2, 7)
    assert exchange_residual(result.state) < 1e-12
    assert np.all(np.isfinite(result.monitor))


def test_uncoupled_sheets_remain_independent():
    w = np.zeros((2, 2))
    initial = np.zeros((2, 2, len(CHANNELS)))
    initial[0, 0, 0] = 0.4
    result = simulate_multidimensional(w, steps=15, initial=initial,
                                       sheet_coupling=0.0)
    assert np.allclose(result.state[:, 1], 0.0)


def test_cross_channel_coupling_changes_other_channel():
    w = np.zeros((1, 1))
    initial = np.zeros((2, 1, len(CHANNELS)))
    initial[:, 0, 0] = 0.5
    k = np.zeros((7, 7)); k[1, 0] = 0.8
    a = simulate_multidimensional(w, steps=5, initial=initial)
    b = simulate_multidimensional(w, steps=5, initial=initial,
                                  channel_coupling=k)
    assert np.max(np.abs(b.state[:, :, :, 1])) > np.max(np.abs(a.state[:, :, :, 1]))


def test_invalid_channel_matrix_rejected():
    with pytest.raises(ValueError):
        simulate_multidimensional(np.eye(2), channel_coupling=np.eye(3))
