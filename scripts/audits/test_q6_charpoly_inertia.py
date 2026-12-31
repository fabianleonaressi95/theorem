#!/usr/bin/env python3
"""Small exact regression tests for the characteristic-polynomial inertia method."""
import random
import sympy as sp

from q6_freudenthal_ab_charpoly_inertia import exact_characteristic_inertia
from q6_exact_block_ldlt import exact_block_ldlt_inertia


def expected_from_diagonal(values):
    signs = [int(sp.sign(sp.Rational(x))) for x in values]
    return (sum(s > 0 for s in signs),
            sum(s < 0 for s in signs),
            sum(s == 0 for s in signs))


def check(matrix, expected):
    got = exact_characteristic_inertia(sp.SparseMatrix(matrix), "unit-test")
    observed = (got["positive"], got["negative"], got["zero"])
    assert observed == expected, (observed, expected)
    reference = exact_block_ldlt_inertia(sp.SparseMatrix(matrix), progress_interval=0)
    assert observed == (reference["positive"], reference["negative"], reference["zero"])


def test_diagonal_repeated_and_zero_roots():
    check(sp.diag(2, 2, -3, -3, 0, 0), (2, 2, 2))


def test_rational_congruence_family():
    patterns = [
        [1, -2, 3],
        [-1, -2, -3, -4],
        [0, 0, 1, -1, 2],
        [sp.Rational(1, 7), -sp.Rational(5, 11), 0, 4, -9],
    ]
    for seed, diagonal in enumerate(patterns, 41):
        rng = random.Random(seed)
        n = len(diagonal)
        L = sp.eye(n)
        for i in range(n):
            for j in range(i):
                L[i, j] = sp.Rational(rng.randint(-3, 3), rng.randint(1, 5))
        D = sp.diag(*[sp.Rational(x) for x in diagonal])
        check(L * D * L.T, expected_from_diagonal(diagonal))


def test_descartes_sign_variations_for_symmetric_integer_examples():
    # These include repeated eigenvalues; no square-free assumption is used.
    matrices = [
        sp.Matrix([[0, 1], [1, 0]]),
        sp.Matrix([[4, 2, 0], [2, 1, 0], [0, 0, -5]]),
        sp.Matrix([[3, 1, 1], [1, 3, 1], [1, 1, 3]]),
    ]
    for matrix in matrices:
        reference = exact_block_ldlt_inertia(sp.SparseMatrix(matrix), progress_interval=0)
        check(matrix, (reference["positive"], reference["negative"], reference["zero"]))


if __name__ == "__main__":
    tests = [
        test_diagonal_repeated_and_zero_roots,
        test_rational_congruence_family,
        test_descartes_sign_variations_for_symmetric_integer_examples,
    ]
    for test in tests:
        test()
        print(f"PASS: {test.__name__}", flush=True)
    print(f"PASS: {len(tests)} characteristic-polynomial inertia tests", flush=True)
