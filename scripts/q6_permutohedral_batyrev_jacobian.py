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
        "twice_polytope_facet_relative_interior_counts": facet_counts,
        "sum_twice_polytope_facet_relative_interior_counts": sum(facet_counts.values()),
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

def permutohedron_interior_lattice_count(size: int) -> int:
    """Relative-interior lattice count of the standard (size-1)-permutohedron."""
    if size < 1:
        raise ValueError("size must be positive")
    total = size * (size - 1) // 2
    count = 0
    for point in product(range(size), repeat=size):
        if sum(point) != total:
            continue
        ordered = sorted(point)
        if all(sum(ordered[:k]) > k * (k - 1) // 2
               for k in range(1, size)):
            count += 1
    return count


def interior_module_resolution_data(degree_two_facet_counts: dict) -> dict:
    """Euler-characteristic dimensions from Giesler's exact face resolution.

    For k=2, R_Int^2 is D_Delta^2 modulo the facet interiors.
    For k=3, the resolution is
      sum_{codim 2 faces} D_F^1 -> sum_facets D_Gamma^2
        -> D_Delta^3 -> R_Int^3 -> 0.
    """
    face_counts = {m: permutohedron_interior_lattice_count(m)
                   for m in range(1, 7)}

    # A facet of type |S|=k is Pi_k x Pi_(6-k).
    facet_lstar = {
        k: face_counts[k] * face_counts[6-k]
        for k in range(1, 6)
    }
    facet_lstar_sum = sum(
        len(tuple(combinations(range(6), k))) * facet_lstar[k]
        for k in range(1, 6)
    )

    # The existing exact enumeration counts Int(2 Gamma) by facet type.
    facet_lstar_twice_sum = sum(
        len(tuple(combinations(range(6), k)))
        * degree_two_facet_counts["twice_polytope_facet_relative_interior_counts"][
            ",".join(str(i + 1) for i in range(k))
        ]
        for k in range(1, 6)
    )

    # A codimension-two face is a product Pi_a x Pi_b x Pi_c
    # for an ordered set partition into three nonempty blocks.
    codim_two_face_count = 0
    codim_two_relative_interior_sum = 0
    for a in range(1, 5):
        for b in range(1, 6-a):
            c = 6-a-b
            if c < 1:
                continue
            multiplicity = 720 // (math_factorial(a)
                                   * math_factorial(b)
                                   * math_factorial(c))
            codim_two_face_count += multiplicity
            codim_two_relative_interior_sum += (
                multiplicity * face_counts[a] * face_counts[b] * face_counts[c]
            )

    # D_Delta^2 and D_Delta^3 use the length-six logarithmic
    # Jacobian regular sequence; L*(0 Delta)=0 for positive-dimensional Delta.
    D_delta_2 = 27281 - 6 * 560
    D_delta_3 = 238292 - 6 * 27281 + 15 * 560

    # On a facet (dimension four), the restricted Jacobian sequence has
    # length five: dim D_Gamma^2 = l*(2 Gamma) - 5 l*(Gamma).
    facet_D2_sum = facet_lstar_twice_sum - 5 * facet_lstar_sum

    R_int_2 = D_delta_2 - facet_lstar_sum
    R_int_3 = (D_delta_3 - facet_D2_sum
               + codim_two_relative_interior_sum)
    return {
        "permutohedron_interior_counts_by_size": face_counts,
        "facet_relative_interior_count_by_subset_size": facet_lstar,
        "sum_facet_relative_interior_counts": facet_lstar_sum,
        "sum_facet_doubled_relative_interior_counts": facet_lstar_twice_sum,
        "codimension_two_face_count": codim_two_face_count,
        "sum_codimension_two_face_relative_interior_counts":
            codim_two_relative_interior_sum,
        "D_delta_degree_two_dimension": D_delta_2,
        "D_delta_degree_three_dimension": D_delta_3,
        "sum_facet_D_degree_two_dimensions": facet_D2_sum,
        "interior_module_degree_two_dimension": R_int_2,
        "interior_module_degree_three_dimension": R_int_3,
        "degree_three_relation_rank": 238292 - R_int_3,
        "degree_three_listed_generator_count_upper_bound":
            6 * 27281 + facet_lstar_twice_sum,
        "degree_three_generator_dependency_count":
            (6 * 27281 + facet_lstar_twice_sum)
            - (238292 - R_int_3),
    }


def math_factorial(n: int) -> int:
    """Small exact factorial helper (n <= 6)."""
    out = 1
    for value in range(2, n + 1):
        out *= value
    return out



@lru_cache(maxsize=1)
def certificate() -> dict:
    pts = lattice_points()
    ipts = interior_points(pts)
    subsets = facet_subsets()
    degree_two = twice_relative_interior_data()
    degree_two_full = scaled_polytope_counts(2)
    degree_three_interior = scaled_polytope_counts(3)
    resolution = interior_module_resolution_data(degree_two)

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
        "interior_module_face_resolution": resolution,
        "full_jacobian_degree_two_ambient": degree_two_full,
        "interior_module_degree_three_ambient": degree_three_interior,
        "full_jacobian_degree_two_dimension": degree_two_full["lattice_point_count"] - 6 * len(pts) + 15,
        "interior_module_degree_three_generator_count_upper_bound": 6 * degree_two["twice_polytope_interior_lattice_point_count"] + degree_two["sum_twice_polytope_facet_relative_interior_counts"],
        "interior_module_degree_three_dimension": resolution["interior_module_degree_three_dimension"],
        "interior_module_degree_three_relation_rank": resolution["degree_three_relation_rank"],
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
    assert result["interior_module_degree_two"]["sum_twice_polytope_facet_relative_interior_counts"] == 18722
    assert result["interior_module_face_resolution"]["interior_module_degree_two_dimension"] == 23289
    assert result["full_jacobian_degree_two_ambient"] == {"scale": 2, "lattice_point_count": 62683, "interior_lattice_point_count": 27281}
    assert result["interior_module_degree_three_ambient"] == {"scale": 3, "lattice_point_count": 415144, "interior_lattice_point_count": 238292}
    assert result["full_jacobian_degree_two_dimension"] == 45106
    assert result["interior_module_degree_three_dimension"] == 67984
    assert result["interior_module_degree_three_relation_rank"] == 170308
    assert result["interior_module_face_resolution"]["sum_facet_relative_interior_counts"] == 632
    assert result["interior_module_face_resolution"]["sum_facet_D_degree_two_dimensions"] == 15562
    assert result["interior_module_face_resolution"]["sum_codimension_two_face_relative_interior_counts"] == 540
    assert result["interior_module_face_resolution"]["codimension_two_face_count"] == 540
    assert result["difference_determinant"] == 1
    assert all(c["nonnegative"] and c["zero_count"] > 0
               for c in result["facet_checks"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
