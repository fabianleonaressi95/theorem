import numpy as np
import pytest

from src.q6_temporal_maxwell_interface import q6_temporal_constitutive_jump


def test_q6_scalar_constitutive_jump_preserves_D_and_B():
    rng = np.random.default_rng(20261206)
    E = rng.normal(size=192)
    H = rng.normal(size=240)
    out = q6_temporal_constitutive_jump(
        E, H, 2.0, 3.0, 7.0, 11.0
    )
    assert out["dimensions"] == {"C0": 64, "C1": 192, "C2": 240}
    assert out["D_jump_norm"] < 1e-12
    assert out["B_jump_norm"] < 1e-12
    assert out["complex"]["D1D0_exact_zero"]


def test_q6_anisotropic_spd_constitutive_operators():
    rng = np.random.default_rng(41)
    X = rng.normal(size=(192, 192))
    eps0 = X.T @ X + np.eye(192)
    X = rng.normal(size=(192, 192))
    eps1 = X.T @ X + 2.0 * np.eye(192)
    X = rng.normal(size=(240, 240))
    mu0 = X.T @ X + np.eye(240)
    X = rng.normal(size=(240, 240))
    mu1 = X.T @ X + 3.0 * np.eye(240)
    E = rng.normal(size=192)
    H = rng.normal(size=240)
    out = q6_temporal_constitutive_jump(E, H, eps0, mu0, eps1, mu1)
    assert out["D_jump_norm"] < 1e-9
    assert out["B_jump_norm"] < 1e-9
    assert np.allclose(eps1 @ out["E_post"], out["D_pre"], atol=1e-9)
    assert np.allclose(mu1 @ out["H_post"], out["B_pre"], atol=1e-9)


def test_q6_no_quench_returns_original_fields():
    rng = np.random.default_rng(12)
    E = rng.normal(size=192)
    H = rng.normal(size=240)
    out = q6_temporal_constitutive_jump(E, H, 1.7, 2.3, 1.7, 2.3)
    assert np.allclose(out["E_post"], E)
    assert np.allclose(out["H_post"], H)


def test_q6_rejects_bad_shapes_and_nonpositive_constitutive_data():
    with pytest.raises(ValueError, match="shape"):
        q6_temporal_constitutive_jump(np.zeros(191), np.zeros(240), 1, 1, 2, 2)
    with pytest.raises(ValueError, match="positive"):
        q6_temporal_constitutive_jump(np.zeros(192), np.zeros(240), 1, 1, 0, 2)
    with pytest.raises(ValueError, match="symmetric"):
        q6_temporal_constitutive_jump(
            np.zeros(192), np.zeros(240), np.triu(np.ones((192, 192))), 1, 2, 2
        )
