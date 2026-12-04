import numpy as np
from scipy.linalg import eigh
from scripts.audit_rgs_q6_anisotropic_triplets import anisotropy_summary, _invsqrt_spd


def test_anisotropic_triplet_is_not_collapsed_to_a_scalar():
    result = anisotropy_summary(np.diag([0.5, 0.6, 0.7]))
    assert np.allclose(result["eigenvalues_ascending"], [0.5, 0.6, 0.7])
    assert np.isclose(result["mean_eigenvalue"], 0.6)
    assert np.isclose(result["tr_D2"], 0.02)
    assert np.isclose(result["det_D"], 0.0, atol=1e-14)
    assert result["relative_anisotropy"] > 0.0


def test_metric_whitening_preserves_generalized_eigenvalues():
    G = np.array([[2.0, 0.2, 0.0], [0.2, 1.5, 0.1], [0.0, 0.1, 1.0]])
    H = np.array([[1.0, 0.1, 0.0], [0.1, 2.0, 0.2], [0.0, 0.2, 3.0]])
    W = _invsqrt_spd(G)
    assert np.allclose(W @ G @ W, np.eye(3), atol=1e-12)
    assert np.allclose(np.linalg.eigvalsh(W @ H @ W), eigh(H, G)[0], atol=1e-12)
