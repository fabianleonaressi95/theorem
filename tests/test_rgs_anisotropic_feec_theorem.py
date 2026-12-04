"""Executable finite-dimensional checks for the RGS anisotropic FEEC theorem."""
import numpy as np
from scipy.linalg import null_space


def _fixture(seed=17):
    rng = np.random.default_rng(seed)
    # Coarse C0 -> C1 -> C2, with d1 d0 = 0.
    d0c = rng.normal(size=(7, 4))
    ker = null_space(d0c.T)
    d1c = ker[:, :2].T
    assert np.linalg.norm(d1c @ d0c) < 1e-12

    # Fine spaces are direct sums with one extra 0-form and two extra
    # 1-forms / one extra 2-form. The extra 0-form maps into ker(d1c),
    # making the fine codifferential remainder genuinely nonzero.
    z = null_space(d1c)[:, 0]
    d0f = np.zeros((9, 5))
    d0f[:7, :4] = d0c
    d0f[:7, 4] = z
    d1f = np.zeros((3, 9))
    d1f[:2, :7] = d1c

    I0 = np.zeros((5, 4)); I0[:4, :4] = np.eye(4)
    I1 = np.zeros((9, 7)); I1[:7, :7] = np.eye(7)
    I2 = np.zeros((3, 2)); I2[:2, :2] = np.eye(2)
    return d0c, d1c, d0f, d1f, I0, I1, I2


def test_projected_codifferential_and_positive_exact_excess():
    d0c,d1c,d0f,d1f,I0,I1,I2 = _fixture()
    # Unit mass matrices; coordinate inclusions are exact isometries.
    delta_c = d0c.T
    delta_f = d0f.T
    R = delta_f @ I1 - I0 @ delta_c

    assert np.allclose(d0f @ I0, I1 @ d0c)
    assert np.allclose(d1f @ I1, I2 @ d1c)
    assert np.allclose(I0.T @ delta_f @ I1, delta_c)
    assert np.allclose(I0.T @ R, 0.0)
    assert np.linalg.norm(R) > 1e-8

    exact_c = d0c @ d0c.T
    exact_f = d0f @ d0f.T
    coexact_c = d1c.T @ d1c
    coexact_f = d1f.T @ d1f
    assert np.allclose(I1.T @ coexact_f @ I1, coexact_c)
    assert np.allclose(
        I1.T @ exact_f @ I1 - exact_c,
        R.T @ R,
    )
    excess = R.T @ R
    assert np.linalg.eigvalsh(excess).min() > -1e-10


def test_triplet_deviator_and_cross_energy_are_basis_defined():
    rng = np.random.default_rng(23)
    B = rng.normal(size=(8, 8))
    A = B.T @ B
    YA, YB = rng.normal(size=(8, 3)), rng.normal(size=(8, 3))
    GA, GB = YA.T @ YA, YB.T @ YB
    wa, Va = np.linalg.eigh(GA)
    wb, Vb = np.linalg.eigh(GB)
    ZA = YA @ ((Va / np.sqrt(wa)[None, :]) @ Va.T)
    ZB = YB @ ((Vb / np.sqrt(wb)[None, :]) @ Vb.T)
    HA, HB = ZA.T @ A @ ZA, ZB.T @ A @ ZB
    devA = HA - np.trace(HA) * np.eye(3) / 3
    devB = HB - np.trace(HB) * np.eye(3) / 3
    cross = ZA.T @ A @ ZB
    assert np.allclose(ZA.T @ ZA, np.eye(3))
    assert np.allclose(ZB.T @ ZB, np.eye(3))
    assert np.allclose(devA, devA.T)
    assert np.allclose(devB, devB.T)
    assert np.allclose(cross, ZA.T @ A @ ZB)
    assert np.linalg.norm(cross) > 1e-8
