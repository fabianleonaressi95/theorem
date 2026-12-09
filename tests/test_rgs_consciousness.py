import numpy as np
import pytest
from src.rgs_consciousness import (
    exchange_sectors, participation_ratio, perturbational_spread,
    q6_adjacency, recurrence, simulate, two_sheet_operator,
)


def test_q6_incidence():
    a = q6_adjacency()
    assert a.shape == (64, 64)
    assert np.allclose(a, a.T)
    assert np.all(np.diag(a) == 0)
    assert np.all(a.sum(axis=1) == 6)
    assert np.count_nonzero(a) == 384


def test_two_sheet_exchange_symmetry():
    w = two_sheet_operator(coupling=0.3)
    n = 64
    swap = np.block([[np.zeros((n, n)), np.eye(n)],
                     [np.eye(n), np.zeros((n, n))]])
    assert w.shape == (128, 128)
    assert np.allclose(w @ swap, swap @ w)


def test_even_odd_coordinates_preserve_norm():
    x = np.arange(128, dtype=float)
    even, odd = exchange_sectors(x)
    assert even.shape == odd.shape == (64,)
    assert np.allclose(x @ x, even @ even + odd @ odd)


def test_uncoupled_sheets_are_independent():
    w = two_sheet_operator(coupling=0.0)
    x0 = np.zeros(128)
    x0[0] = 0.2
    result = simulate(w, steps=20, initial=x0, dt=0.01)
    assert np.allclose(result.activity[:, 64:], 0.0)
    assert np.all(np.isfinite(result.activity))
    assert np.all(np.isfinite(result.self_model))


def test_diagnostics_handle_degenerate_and_random_data():
    assert participation_ratio(np.ones((10, 4))) == 0.0
    assert recurrence(np.ones((10, 4))) == 0.0
    rng = np.random.default_rng(20261203)
    x = rng.normal(size=(100, 8))
    assert 1.0 <= participation_ratio(x) <= 8.0
    assert -1.0 <= recurrence(x) <= 1.0


def test_perturbational_spread_is_fraction():
    w = two_sheet_operator(coupling=0.2)
    value = perturbational_spread(w, node=0, horizon=5)
    assert 0.0 <= value <= 1.0


def test_invalid_shapes_raise():
    with pytest.raises(ValueError):
        two_sheet_operator(np.ones((2, 3)))
    with pytest.raises(ValueError):
        simulate(np.eye(3), initial=[1.0, 2.0])
