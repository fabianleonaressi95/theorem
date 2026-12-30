#!/usr/bin/env python3
"""Regression tests for the exact sparse Wilkinson inertia prototype."""
import sympy as sp
from q6_wilkinson_exact import exact_wilkinson_inertia, ZeroLeadingMinor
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


def main():
    check([[2, 1, 0], [1, -3, 1], [0, 1, 4]], (2, 1, 0))
    check([[1, 0, 0, 1], [0, -2, 1, 0],
           [0, 1, 3, 1], [1, 0, 1, -4]], (2, 2, 0))
    check([[sp.Rational(1, 3), 1, 0],
           [1, -2, sp.Rational(1, 5)],
           [0, sp.Rational(1, 5), 3]], (2, 1, 0))
    # This method's published Sturm-sign hypothesis excludes zero leading
    # principal minors. It must fail explicitly rather than invent a count.
    try:
        exact_wilkinson_inertia(sparse([[0, 1], [1, 0]]))
    except ZeroLeadingMinor:
        pass
    else:
        raise AssertionError("zero leading minor was not rejected")
    print("WILKINSON_EXACT_UNIT_TESTS_PASS")


if __name__ == "__main__":
    main()
