import numpy as np
import pytest

from scripts.q6_projected_green_identity import (
    projected_green_action,
    projected_source_gram,
    source_interference,
)


def test_projected_green_is_symmetric_positive_semidefinite():
    rng = np.random.default_rng(20261205)
    X = rng.normal(size=(9, 9))
    M = X.T @ X + np.eye(9)
    A = rng.normal(size=(9, 3))
    H = np.column_stack([
        projected_green_action(M, A, np.eye(9)[:, j:j+1])[:, 0]
        for j in range(9)
    ])
    assert np.allclose(H, H.T, atol=1e-11)
    assert np.linalg.eigvalsh(H).min() >= -1e-10
    assert np.linalg.norm(H @ M @ A) < 1e-10


def test_source_gram_equals_direct_projected_codifferential_energy():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(8, 8))
    M = X.T @ X + np.eye(8)
    A = rng.normal(size=(8, 2))
    B = rng.normal(size=(8, 4))
    H = projected_green_action(M, A, B)
    R = H
    direct = R.T @ M @ R
    formula = projected_source_gram(M, A, B)
    assert np.allclose(formula, direct, atol=1e-10, rtol=1e-10)


def test_exact_two_source_interference_identity():
    rng = np.random.default_rng(7)
    X = rng.normal(size=(10, 10))
    M = X.T @ X + np.eye(10)
    A = rng.normal(size=(10, 2))
    Bc = rng.normal(size=(10, 3))
    Bf = rng.normal(size=(10, 3))
    result = source_interference(M, A, Bc, Bf)
    R = projected_green_action(M, A, Bc + Bf)
    direct_energy = float(np.trace(R.T @ M @ R))
    assert result["combined_energy"] == pytest.approx(direct_energy, abs=1e-10)
    assert result["combined_energy"] >= -1e-10
