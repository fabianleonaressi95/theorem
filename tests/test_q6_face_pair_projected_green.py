import numpy as np

from scripts.q6_face_pair_projected_green import (
    face_pair_green_decomposition,
    projected_green_action,
)


def _spd(rng, n):
    x = rng.normal(size=(n, n))
    return x.T @ x + np.eye(n)


def test_projected_green_action_is_symmetric_psd_and_annihilates_coarse_duals():
    rng = np.random.default_rng(20261205)
    n, r = 9, 3
    mass = _spd(rng, n)
    a = rng.normal(size=(n, r))
    b = rng.normal(size=(n, 4))
    h_b = projected_green_action(mass, a, b)
    h = np.column_stack(
        [projected_green_action(mass, a, np.eye(n)[:, j])[:, 0] for j in range(n)]
    )
    assert np.allclose(h, h.T, atol=1e-11)
    assert np.linalg.eigvalsh(h).min() >= -1e-10
    assert np.allclose(h @ mass @ a, 0.0, atol=1e-10)
    assert np.allclose(h_b, h @ b, atol=1e-10)


def test_face_pair_gram_reconstructs_total_energy_and_pair_split():
    rng = np.random.default_rng(985240)
    n, r, nf, nc = 10, 2, 5, 3
    mass = _spd(rng, n)
    a = rng.normal(size=(n, r))
    blocks = rng.normal(size=(n, nf, nc))
    result = face_pair_green_decomposition(mass, a, blocks)
    total = blocks.sum(axis=1)
    h_total = projected_green_action(mass, a, total)
    expected = float(np.sum(total * h_total))
    assert np.isclose(result["gram"].sum(), expected, atol=1e-10)
    assert np.allclose(
        result["gram"],
        result["fine_green"] - result["coarse_subtraction"],
        atol=1e-10,
    )
    assert np.allclose(result["gram"], result["gram"].T, atol=1e-10)
    assert np.linalg.eigvalsh(result["gram"]).min() >= -1e-9
    assert result["reconstruction_error"] < 1e-10
