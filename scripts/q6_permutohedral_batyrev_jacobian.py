#!/usr/bin/env python3
"""Exact lattice/Jacobian data for the rank-five standard permutohedron.

The coefficient family is universal: one independent indeterminate A_x is
assigned to every lattice point x of the affine permutohedron.  This defines
the generic Laurent polynomial over Q(A_x); it is not a rational numerical
specialization and is not presented as one.
"""
from __future__ import annotations

from itertools import combinations, product
from functools import lru_cache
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
            for s in combinations(range(6), k)]


def exponent(x: tuple[int, ...]) -> tuple[int, ...]:
    """Coordinates in M={m in Z^6: sum(m)=0}, using first five entries."""
    return tuple(x[i] - BASE[i] for i in range(5))


def logarithmic_derivative_coefficients(x: tuple[int, ...]) -> tuple[int, ...]:
    """Coefficients of D_j f, D_j=y_j*d/dy_j, j=1..5."""
    m = tuple(x[i] - BASE[i] for i in range(5))
    return m


def facet_generator_coefficient(x: tuple[int, ...],
                                subset: tuple[int, ...]) -> int:
    """Integer multiplier of A_x x0*y^(x-BASE) in g_S(f)."""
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



def twice_polytope_points() -> list[tuple[int, ...]]:
    """Integer points of 2*Pi_6 in the affine lattice sum(x_i)=30."""
    out = []
    for x in product(range(11), repeat=6):
        if sum(x) != 30:
            continue
        ordered = sorted(x)
        if all(sum(ordered[:k]) >= k * (k - 1) for k in range(1, 6)):
            out.append(x)
    return out


def twice_relative_interior_data() -> dict:
    """Exact interior and relative-interior facet counts for 2*Pi_6."""
    points = twice_polytope_points()
    subsets = facet_subsets()

    def slack(x: tuple[int, ...], subset: tuple[int, ...]) -> int:
        k = len(subset)
        return sum(x[i] for i in subset) - k * (k - 1)

    interior_count = sum(
        all(slack(x, subset) > 0 for subset in subsets) for x in points
    )
    facet_counts = {}
    for facet in subsets:
        facet_counts[",".join(str(i + 1) for i in facet)] = sum(
            slack(x, facet) == 0
            and all(slack(x, other) > 0 for other in subsets if other != facet)
            for x in points
        )
    return {
        "twice_polytope_lattice_point_count": len(points),
        "twice_polytope_interior_lattice_point_count": interior_count,
        "facet_relative_interior_counts": facet_counts,
        "sum_facet_relative_interior_counts": sum(facet_counts.values()),
    }


def scaled_polytope_counts(scale: int) -> dict:
    """Exact lattice/interior counts for scale*Pi_6 via bounded compositions."""
    total = 15 * scale
    bound = 5 * scale
    facet_thresholds = {
        subset: scale * subset_minimum(len(subset))
        for subset in facet_subsets()
    }
    lattice_count = 0
    interior_count = 0
    # Stars-and-bars: every weak composition of total into six parts appears once.
    for cuts in combinations(range(total + 5), 5):
        previous = -1
        values = []
        for cut in cuts:
            values.append(cut - previous - 1)
            previous = cut
        values.append(total + 5 - previous - 1)
        if max(values) > bound:
            continue
        x = tuple(values)
        if any(sum(x[i] for i in subset) < threshold
               for subset, threshold in facet_thresholds.items()):
            continue
        lattice_count += 1
        if all(sum(x[i] for i in subset) > threshold
               for subset, threshold in facet_thresholds.items()):
            interior_count += 1
    return {
        "scale": scale,
        "lattice_point_count": lattice_count,
        "interior_lattice_point_count": interior_count,
    }

 
@lru_cache(maxsize=1)
def certificate() -> dict:
    pts = lattice_points()
    ipts = interior_points(pts)
    subsets = facet_subsets()
    degree_two = twice_relative_interior_data()
    degree_two_full = scaled_polytope_counts(2)
    degree_three_interior = scaled_polytope_counts(3)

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
        "interior_module_degree_two": degree_two,
        "full_jacobian_degree_two_ambient": degree_two_full,
        "interior_module_degree_three_ambient": degree_three_interior,
        "full_jacobian_degree_two_dimension": degree_two_full["lattice_point_count"] - 6 * len(pts) + 15,
        "interior_module_degree_three_generator_count_upper_bound": 6 * degree_two["twice_polytope_interior_lattice_point_count"] + degree_two["sum_facet_relative_interior_counts"],
        "interior_module_degree_three_dimension_lower_bound": degree_three_interior["interior_lattice_point_count"] - 6 * degree_two["twice_polytope_interior_lattice_point_count"] - degree_two["sum_facet_relative_interior_counts"],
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
    assert result["interior_module_degree_two"]["twice_polytope_interior_lattice_point_count"] == 27281
    assert result["interior_module_degree_two"]["sum_facet_relative_interior_counts"] == 18722
    assert result["interior_module_degree_two"]["twice_polytope_interior_lattice_point_count"] - 6 * 560 - 18722 == 5199
    assert result["full_jacobian_degree_two_ambient"] == {"scale": 2, "lattice_point_count": 62683, "interior_lattice_point_count": 27281}
    assert result["interior_module_degree_three_ambient"] == {"scale": 3, "lattice_point_count": 415144, "interior_lattice_point_count": 238292}
    assert result["full_jacobian_degree_two_dimension"] == 45106
    assert result["interior_module_degree_three_generator_count_upper_bound"] == 182408
    assert result["interior_module_degree_three_dimension_lower_bound"] == 55884
    assert result["difference_determinant"] == 1
    assert all(c["nonnegative"] and c["zero_count"] > 0
               for c in result["facet_checks"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
