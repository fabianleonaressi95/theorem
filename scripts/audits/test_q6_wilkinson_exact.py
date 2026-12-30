#!/usr/bin/env python3
"""Regression and independent Sturm-sequence audit for exact Wilkinson inertia."""
import random
import sympy as sp
from q6_wilkinson_exact import (
    exact_wilkinson_inertia, ZeroLeadingMinor, _amd_on_ata
)
from q6_exact_block_ldlt import exact_block_ldlt_inertia


def sparse(a):
    return sp.SparseMatrix(a)


def check(a, expected):
    M = sparse(a)
    got = exact_wilkinson_inertia(M)
    ref = exact_block_ldlt_inertia(M, progress_interval=0)
    assert (got["positive"], got["negative"], got["zero"]) == expected
    assert (got["positive"], got["negative"], got["zero"]) == (
        ref["positive"], ref["negative"], ref["zero"])
    return got


def sturm_count_after_ordering(M):
    """Independent determinant-based Sturm count in Wilkinson's ordering."""
    rows = [
        {j: sp.Rational(M[i, j]) for j in range(M.cols) if M[i, j] != 0}
        for i in range(M.rows)
    ]
    order = _amd_on_ata(rows)
    P = M.extract(order, order)
    signs = [1]
    for k in range(1, M.rows + 1):
        det = sp.Rational(P[:k, :k].det())
        if det == 0:
            return None
        signs.append(1 if det > 0 else -1)
    return sum(a != b for a, b in zip(signs, signs[1:]))


def randomized_sturm_audit():
    rng = random.Random(20261230)
    accepted = 0
    attempts = 0
    while accepted < 100 and attempts < 3000:
        attempts += 1
        n = 4
        a = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                a[i][j] = a[j][i] = rng.randint(-4, 4)
        M = sparse(a)
        expected = sturm_count_after_ordering(M)
        if expected is None:
            continue
        got = exact_wilkinson_inertia(M)
        assert got["negative"] == expected, (a, got, expected)
        assert got["positive"] == n - expected
        assert got["zero"] == 0
        accepted += 1
    assert accepted == 100, f"only {accepted} nonsingular Sturm cases found"


def main():
    check([[2, 1, 0], [1, -3, 1], [0, 1, 4]], (2, 1, 0))
    check([[1, 0, 0, 1], [0, -2, 1, 0],
           [0, 1, 3, 1], [1, 0, 1, -4]], (2, 2, 0))
    check([[sp.Rational(1, 3), 1, 0],
           [1, -2, sp.Rational(1, 5)],
           [0, sp.Rational(1, 5), 3]], (2, 1, 0))
    # Force the stabilized row-interchange branch and verify its inertia.
    swapped = check([[1, 2], [2, 1]], (1, 1, 0))
    assert swapped["row_swaps"] > 0
    # The published Sturm-sequence hypothesis excludes zero leading minors.
    try:
        exact_wilkinson_inertia(sparse([[0, 1], [1, 0]]))
    except ZeroLeadingMinor:
        pass
    else:
        raise AssertionError("zero leading minor was not rejected")
    randomized_sturm_audit()
    print("WILKINSON_EXACT_UNIT_TESTS_PASS")
    print("WILKINSON_RANDOMIZED_STURM_AUDIT_PASS cases=100 seed=20261230")


if __name__ == "__main__":
    main()
