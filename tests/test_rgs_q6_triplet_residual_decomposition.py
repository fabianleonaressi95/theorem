import numpy as np
from scipy.sparse import csr_matrix
from scripts.audit_rgs_q6_triplet_residual_decomposition import (
    residual_decomposition, weighted_norm, _cross_metrics,
)


def test_residual_split_is_m0_orthogonal_and_pythagorean():
    I = csr_matrix([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    M = csr_matrix([[2.0, 0.0, 0.0], [0.0, 3.0, 0.0], [0.0, 0.0, 4.0]])
    F = np.array([[1.0], [2.0], [4.0]])
    C = I @ np.array([[1.0], [1.0]])
    split = residual_decomposition(F, C, I, M)
    assert split["projection_orthogonality_fro"] < 1e-12
    assert split["pythagorean_abs"] < 1e-12
    coeff, *_ = np.linalg.lstsq(I.toarray(), split["parallel"], rcond=None)
    assert np.linalg.norm(split["parallel"] - I @ coeff) < 1e-12
    assert weighted_norm(split["parallel"], M) > 1e-3


def test_cross_metrics_reports_canonical_correlations():
    M = np.eye(4)
    A = np.array([[1.0], [0.0], [0.0], [0.0]])
    B = np.array([[0.5], [np.sqrt(0.75)], [0.0], [0.0]])
    result = _cross_metrics(A, B, M)
    assert np.isclose(result["max_canonical_correlation"], 0.5)
