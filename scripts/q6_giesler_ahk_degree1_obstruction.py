#!/usr/bin/env python3
"""Exact audit of the Q6 permutohedral facet-form / Jacobian-span identity.

For the standard permutohedron Pi_6 = conv(S_6.(0,1,2,3,4,5)),
the 62 affine facet slack functions lambda_S are all in the
six-dimensional span of 1 and the five independent lattice coordinates.
Consequently the corresponding coefficient vectors g_S(f) lie in the
span of f and its five logarithmic derivatives.

This is an exact integer certificate; it does not use a numerical rank
tolerance or a specialization of the universal coefficients.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product

B = (0, 1, 2, 3, 4, 5)
N = 6


def lattice_points():
    """Enumerate Pi_6 lattice points using its exact majorization test."""
    points = []
    for x in product(range(6), repeat=6):
        if sum(x) != 15:
            continue
        sx = sorted(x)
        if all(sum(sx[:k]) >= k * (k - 1) // 2 for k in range(1, 6)):
            points.append(x)
    return points


def subsets():
    return [
        s
        for k in range(1, 6)
        for s in combinations(range(6), k)
    ]


def rank_q(matrix):
    """Exact Gaussian rank over Q for a small integer matrix."""
    a = [[Fraction(v) for v in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((r for r in range(pivot_row, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        q = a[pivot_row][col]
        a[pivot_row] = [v / q for v in a[pivot_row]]
        for r in range(m):
            if r != pivot_row and a[r][col]:
                q = a[r][col]
                a[r] = [u - q * v for u, v in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def facet_coefficients(s):
    """lambda_S(x) = c0 + sum_{j=0}^4 c_j (x_j-b_j), x_5-b_5=-sum z_j."""
    k = len(s)
    c0 = sum(B[i] for i in s) - k * (k - 1) // 2
    contains_6 = 5 in s
    coeffs = tuple((1 if j in s else 0) - (1 if contains_6 else 0)
                   for j in range(5))
    return (c0,) + coeffs


def audit():
    pts = lattice_points()
    facets = subsets()
    assert len(pts) == 2932
    assert len(facets) == 62

    interior = []
    for x in pts:
        sx = sorted(x)
        if all(sum(sx[:k]) > k * (k - 1) // 2 for k in range(1, 6)):
            interior.append(x)
    assert len(interior) == 560

    coeff_rows = [facet_coefficients(s) for s in facets]
    assert rank_q(coeff_rows) == 6

    # Verify the affine identity for every one of the 62 facets and all
    # 2,932 lattice support points of the universal Laurent polynomial.
    for s, row in zip(facets, coeff_rows):
        k = len(s)
        for x in pts:
            lhs = sum(x[i] for i in s) - k * (k - 1) // 2
            rhs = row[0] + sum(row[j + 1] * (x[j] - B[j])
                               for j in range(5))
            assert lhs == rhs, (s, x, lhs, rhs)

    # Six singleton facet functions x_i span the six-dimensional space
    # of affine functions on the affine hyperplane sum(x_i)=15.
    singleton_rows = [facet_coefficients((i,)) for i in range(6)]
    assert rank_q(singleton_rows) == 6

    print("permutohedron_lattice_points=2932")
    print("permutohedron_interior_lattice_points=560")
    print("facet_count=62")
    print("facet_affine_coefficient_rank=6")
    print("singleton_affine_coefficient_rank=6")
    print("all_facet_identities_checked=62*2932=181784")
    print("conclusion=span(g_S) subset span(F_0,...,F_5)")


if __name__ == "__main__":
    audit()
