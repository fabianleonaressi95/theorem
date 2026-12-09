#!/usr/bin/env python3
"""Exact lattice/Jacobian data for the rank-five standard permutohedron.

The coefficient family is universal: one independent indeterminate A_x is
assigned to every lattice point x of the affine permutohedron.  This defines
the generic Laurent polynomial over Q(A_x); it is not a rational numerical
specialization and is not presented as one.
"""
from __future__ import annotations

from itertools import product
import json

BASE = (0, 1, 2, 3, 4, 5)
N = 6


def subset_minimum(k: int) -> int:
    return k * (k - 1) // 2


def in_permutohedron(x: tuple[int, ...]) -> bool:
    if len(x) != N or sum(x) != 15 or any(v < 0 or v > 5 for v in x):
        return False
    ordered = sorted(x)
    return all(sum(ordered[:k]) >= subset_minimum(k) for k in range(1, N))


def in_relative_interior(x: tuple[int, ...]) -> bool:
    if not in_permutohedron(x):
        return False
    ordered = sorted(x)
    return all(sum(ordered[:k]) > subset_minimum(k) for k in range(1, N))


def lattice_points() -> list[tuple[int, ...]]:
    return sorted(x for x in product(range(6), repeat=6)
                  if in_permutohedron(x))


def interior_points(points: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    return [x for x in points if in_relative_interior(x)]


def facet_subsets() -> list[tuple[int, ...]]:
    return [s for k in range(1, 6)
            for s in __import__("itertools").combinations(range(6), k)]


def exponent(x: tuple[int, ...]) -> tuple[int, ...]:
    """Coordinates in M={m in Z^6: sum(m)=0}, using first five entries."""
    return tuple(x[i] - BASE[i] for i in range(5))


def logarithmic_derivative_coefficients(x: tuple[int, ...]) -> tuple[int, ...]:
    """Coefficients of D_j f, D_j=y_j*d/dy_j, j=1..5."""
    m = tuple(x[i] - BASE[i] for i in range(6))
    return tuple(m[j] - m[5] for j in range(5))


def facet_generator_coefficient(x: tuple[int, ...],
                                subset: tuple[int, ...]) -> int:
    """Integer multiplier of A_x x^(x-BASE) in g_S(f)."""
    k = len(subset)
    return sum(x[i] for i in subset) - subset_minimum(k)


def determinant_bareiss(matrix: list[list[int]]) -> int:
    """Exact determinant over Z (Bareiss fraction-free elimination)."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot_value
    return sign * a[n - 1][n - 1]


def certificate() -> dict:
    pts = lattice_points()
    ipts = interior_points(pts)
    subsets = facet_subsets()

    # b and its five adjacent transpositions are affinely independent.
    witness = [BASE]
    for i in range(5):
        q = list(BASE)
        q[i], q[i + 1] = q[i + 1], q[i]
        witness.append(tuple(q))

    # Difference matrix in the first five M-coordinates is unitriangular.
    diff = [[witness[i + 1][j] - BASE[j] for j in range(5)]
            for i in range(5)]
    # Compute the unimodular determinant exactly, not by floating point.
    det = determinant_bareiss(diff)

    # Check all 62 facet forms vanish exactly on their respective facets
    # and are nonnegative on the whole lattice-point support.
    facet_checks = []
    for s in subsets:
        vals = [facet_generator_coefficient(x, s) for x in pts]
        facet_checks.append({
            "subset": [i + 1 for i in s],
            "minimum": min(vals),
            "zero_count": sum(v == 0 for v in vals),
            "nonnegative": min(vals) >= 0,
        })

    return {
        "dimension": 5,
        "affine_lattice_origin": list(BASE),
        "lattice_point_count": len(pts),
        "interior_lattice_point_count": len(ipts),
        "facet_count": len(subsets),
        "coefficient_field": "Q(A_x : x in Pi_6 cap Z^6), algebraically independent",
        "generic_laurent_polynomial": "f_A = sum_x A_x * y^(x-BASE)",
        "jacobian_degree_one": {
            "ambient_dimension": len(pts),
            "number_of_independent_generators": 6,
            "quotient_dimension": len(pts) - 6,
            "reason": "support affinely spans M_R; the six vectors (1,m_1,...,m_5) have rank 6",
        },
        "interior_module_degree_one_dimension": len(ipts),
        "affine_span_witness": [list(x) for x in witness],
        "difference_matrix": diff,
        "difference_determinant": det,
        "facet_checks": facet_checks,
    }


def main() -> None:
    result = certificate()
    assert result["lattice_point_count"] == 2932
    assert result["interior_lattice_point_count"] == 560
    assert result["facet_count"] == 62
    assert result["jacobian_degree_one"]["quotient_dimension"] == 2926
    assert result["difference_determinant"] == 1
    assert all(c["nonnegative"] and c["zero_count"] > 0
               for c in result["facet_checks"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
