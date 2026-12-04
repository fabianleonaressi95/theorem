"""Tests for the finite Q6 Maxwell kernel K_Q6 = D1^T D1."""
from __future__ import annotations

import numpy as np
import pytest
import sympy as sp

from src.q6_maxwell_kernel import (
    audit_q6_maxwell_kernel,
    build_q6_maxwell_kernel,
    coexact_basis_numeric,
    curvature,
    gauge_transform,
    maxwell_action,
)


def test_exact_complex_identities():
    d = build_q6_maxwell_kernel()
    D0, D1, K = d["D0"], d["D1"], d["K"]
    # d1 d0 = 0 over Z, hence K d0 = 0 exactly
    assert np.all(D1 @ D0 == 0)
    assert np.all(K @ D0 == 0)
    assert np.array_equal(K, K.T)


    assert np.issubdtype(K.dtype, np.integer)
    assert np.array_equal(K, K.T)


def test_face_weight_validation_and_psd():
    d = build_q6_maxwell_kernel(face_weights=np.eye(240))
    assert np.linalg.eigvalsh(d["K"].astype(float))[0] > -1e-9
    with pytest.raises(ValueError, match="symmetric"):
        build_q6_maxwell_kernel(face_weights=np.triu(np.ones((240, 240)), 1))
    with pytest.raises(ValueError, match="positive semidefinite"):
        build_q6_maxwell_kernel(face_weights=-np.eye(240))


def test_kernel_and_psd():
    d = build_q6_maxwell_kernel()
    K = d["K"].astype(float)
    evals = np.linalg.eigvalsh(K)
    assert evals[0] > -1e-9                       # PSD
    assert int(np.sum(evals < 1e-9)) == 63        # nullity = rank D0
    # K = B^T B form => PSD by construction; check action positivity
    rng = np.random.default_rng(0)
    for _ in range(5):
        A = rng.normal(size=192)
        F = curvature(d["D1"], A)
        assert float(F @ F) >= -1e-12
        assert maxwell_action(d["D1"], d["W"], A) >= -1e-12


def test_gauge_invariance_action_and_curvature():
    d = build_q6_maxwell_kernel()
    rng = np.random.default_rng(20261204)
    A = rng.normal(size=192)
    lam = rng.integers(-2, 3, size=64).astype(float)
    A_g = gauge_transform(d["D0"], A, lam)
    assert np.allclose(curvature(d["D1"], A_g), curvature(d["D1"], A), atol=1e-12)
    S0 = maxwell_action(d["D1"], d["W"], A)
    S1 = maxwell_action(d["D1"], d["W"], A_g)
    assert abs(S1 - S0) <= 1e-9 * max(1.0, abs(S0))


def test_coexact_sector_and_top_modes():
    d = build_q6_maxwell_kernel()
    Q = coexact_basis_numeric(d["D0"])
    assert Q.shape == (129, 192)
    # rows span ker D0^T
    assert np.abs(d["D0"].T.astype(float) @ Q.T).max() < 1e-10
    Kc = Q @ d["K"].astype(float) @ Q.T
    ev = np.linalg.eigvalsh(Kc)
    assert ev[0] > 1e-9                            # SPD on coexact
    assert abs(ev[-1] - 12.0) < 1e-8
    assert int(np.sum(np.abs(ev - 12.0) < 1e-8)) == 5
    # integer spectrum: all eigenvalues near-even integers in [4,12]
    rounded = np.round(ev)
    assert np.all(np.abs(ev - rounded) < 1e-6)
    assert set(rounded.astype(int)) <= {4, 6, 8, 10, 12}


def test_full_audit_passes():
    report = audit_q6_maxwell_kernel()
    assert report["all_checks_passed"]
    assert report["checks"]["top_eigenvalue_is_12_mult5"]
    assert report["checks"]["harmonic_dimension_zero"]


def test_exact_integer_ranks_and_betti_one():
    d = build_q6_maxwell_kernel()
    D0, D1 = d["D0"], d["D1"]
    rank_D0 = sp.Matrix(D0.tolist()).rank()
    rank_D1 = sp.Matrix(D1.tolist()).rank()
    assert rank_D0 == 63
    assert rank_D1 == 129
    assert 192 - rank_D0 - rank_D1 == 0
