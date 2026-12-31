"""Regression tests for exact sparse symmetric block LDL^T inertia.

All expected inertias are known from exact rational congruences, not floating
point eigenvalue calculations. Run with:
    python scripts/audits/test_q6_exact_block_ldlt_regression.py
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from q6_exact_block_ldlt import exact_block_ldlt_inertia


def inertia(matrix):
    result = exact_block_ldlt_inertia(sp.SparseMatrix(matrix), progress_interval=0)
    assert result["factorization_identity_verified_exactly"] is True
    assert result["positive"] + result["negative"] + result["zero"] == matrix.rows
    return (result["positive"], result["negative"], result["zero"]), result


def congruence_example(diagonal, seed):
    """Return A=L*D*L.T with rational unit-lower L and known inertia(D)."""
    rng = random.Random(seed)
    n = len(diagonal)
    L = sp.eye(n)
    for i in range(n):
        for j in range(i):
            L[i, j] = sp.Rational(rng.randint(-5, 5), rng.randint(1, 7))
    D = sp.diag(*[sp.Rational(x) for x in diagonal])
    return L * D * L.T


def expected_from_diagonal(diagonal):
    # Convert SymPy's sign objects to native Python integers before counting.
    signs = [int(sp.sign(sp.Rational(x))) for x in diagonal]
    return (sum(s == 1 for s in signs),
            sum(s == -1 for s in signs),
            sum(s == 0 for s in signs))


def test_exact_rational_scalar_pivots():
    A = sp.diag(sp.Rational(3, 2), -sp.Rational(5, 7), sp.Rational(11, 13))
    assert inertia(A)[0] == (2, 1, 0)


def test_required_zero_diagonal_two_by_two_pivot():
    A = sp.Matrix([[0, 1], [1, 0]])
    observed, result = inertia(A)
    assert observed == (1, 1, 0)
    assert 2 in result["block_sizes"]


def test_singular_matrix_and_exact_nullity():
    A = congruence_example([3, -2, 0, 0], seed=19)
    assert inertia(A)[0] == (1, 1, 2)


def test_simultaneous_permutation_invariance():
    diagonal = [5, -3, 2, -7, 0]
    A = congruence_example(diagonal, seed=23)
    permutation = [3, 0, 4, 1, 2]
    P = sp.eye(5)[:, permutation]
    permuted = P.T * A * P
    expected = expected_from_diagonal(diagonal)
    assert inertia(A)[0] == expected
    assert inertia(permuted)[0] == expected


def test_positive_and_negative_scaling():
    A = congruence_example([7, -2, 0, 5], seed=31)
    expected = (2, 1, 1)
    assert inertia(3 * A)[0] == expected
    assert inertia(-2 * A)[0] == (1, 2, 1)


def test_deterministic_rational_congruence_family():
    diagonal_patterns = [
        [1, 2, 3, 4],
        [-1, -2, -3, -4],
        [1, -1, 2, -2, 3],
        [0, 1, -1, 0, 2, -3],
        [sp.Rational(1, 17), -sp.Rational(5, 19), 0, 11],
    ]
    for seed, diagonal in enumerate(diagonal_patterns, start=101):
        A = congruence_example(diagonal, seed)
        assert inertia(A)[0] == expected_from_diagonal(diagonal)


def test_rejects_nonsymmetric_input():
    A = sp.SparseMatrix([[1, 2], [0, 1]])
    try:
        exact_block_ldlt_inertia(A, progress_interval=0)
    except ValueError as exc:
        assert "symmetric" in str(exc)
    else:
        raise AssertionError("nonsymmetric input was not rejected")


def test_rejects_nonsquare_input():
    A = sp.SparseMatrix([[1, 2, 3], [2, 4, 5]])
    try:
        exact_block_ldlt_inertia(A, progress_interval=0)
    except ValueError as exc:
        assert "square" in str(exc)
    else:
        raise AssertionError("nonsquare input was not rejected")


if __name__ == "__main__":
    tests = [
        test_exact_rational_scalar_pivots,
        test_required_zero_diagonal_two_by_two_pivot,
        test_singular_matrix_and_exact_nullity,
        test_simultaneous_permutation_invariance,
        test_positive_and_negative_scaling,
        test_deterministic_rational_congruence_family,
        test_rejects_nonsymmetric_input,
        test_rejects_nonsquare_input,
    ]
    for test in tests:
        test()
        print(f"PASS: {test.__name__}", flush=True)
    print(f"PASS: {len(tests)} exact rational inertia regression tests", flush=True)
