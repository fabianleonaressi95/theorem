#!/usr/bin/env python3
"""Regression tests: fraction-free inertia agrees with rational block LDLT."""
import random
import sympy as sp

from q6_exact_block_ldlt import exact_block_ldlt_inertia
from q6_fraction_free_symmetric_inertia import exact_fraction_free_inertia


def check(matrix, expected=None):
    M = sp.SparseMatrix(matrix)
    got = exact_fraction_free_inertia(M, progress_interval=0)
    reference = exact_block_ldlt_inertia(M, progress_interval=0)
    observed = (got["positive"], got["negative"], got["zero"])
    reference_inertia = (reference["positive"], reference["negative"], reference["zero"])
    assert observed == reference_inertia, (observed, reference_inertia, matrix)
    if expected is not None:
        assert observed == expected, (observed, expected, matrix)
    assert got["all_bareiss_divisions_exact"] is True
    assert sum(observed) == M.rows
    return got


def test_scalar_and_singular_blocks():
    check(sp.diag(sp.Rational(3, 2), -sp.Rational(5, 7)), (1, 1, 0))
    check(sp.diag(1, 0, -2, 0), (1, 1, 2))


def test_zero_diagonal_requires_unimodular_shear():
    result = check([[0, 1], [1, 0]], (1, 1, 0))
    assert len(result["unimodular_shears"]) == 1
    assert result["unimodular_shears"][0]["unimodular"] is True


def test_mixed_rational_symmetric_matrices():
    matrices = [
        [[0, 2, 1], [2, 0, 3], [1, 3, 0]],
        [[2, 1, 0], [1, -3, 1], [0, 1, 4]],
        [[sp.Rational(1, 3), 1, 0],
         [1, sp.Rational(2, 5), 1],
         [0, 1, -sp.Rational(7, 4)]],
    ]
    for matrix in matrices:
        check(matrix)


def test_deterministic_congruence_families():
    patterns = [
        [1, -2, 3],
        [-1, -2, -3, -4],
        [0, 0, 1, -1, 2],
        [sp.Rational(1, 7), -sp.Rational(5, 11), 0, 4, -9],
    ]
    for seed, diagonal in enumerate(patterns, 73):
        rng = random.Random(seed)
        n = len(diagonal)
        L = sp.eye(n)
        for i in range(n):
            for j in range(i):
                L[i, j] = sp.Rational(rng.randint(-2, 2), rng.randint(1, 5))
        D = sp.diag(*[sp.Rational(x) for x in diagonal])
        check(L * D * L.T, (
            sum(bool(sp.sign(x) > 0) for x in diagonal),
            sum(bool(sp.sign(x) < 0) for x in diagonal),
            sum(bool(sp.sign(x) == 0) for x in diagonal),
        ))


if __name__ == "__main__":
    tests = [
        test_scalar_and_singular_blocks,
        test_zero_diagonal_requires_unimodular_shear,
        test_mixed_rational_symmetric_matrices,
        test_deterministic_congruence_families,
    ]
    for test in tests:
        test()
        print(f"PASS: {test.__name__}", flush=True)
    print(f"PASS: {len(tests)} fraction-free inertia regression tests", flush=True)
