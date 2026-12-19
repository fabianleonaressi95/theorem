#!/usr/bin/env python3
"""Exact coefficient-dependent degree-one linear surjection R_f^1 -> A_AHK^1.

This constructs a K-linear map only. It does NOT assert multiplicativity or
an extension to a graded algebra homomorphism.

K = Q(A_x : x in Pi_6 cap (b+M)); the six degree-one Jacobian relations
have columns A_x * (1, x_1-b_1, ..., x_5-b_5).
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
import json

BASE = (0, 1, 2, 3, 4, 5)
N = 6


def subset_minimum(k: int) -> int:
    return k * (k - 1) // 2


def lattice_points() -> list[tuple[int, ...]]:
    out = []
    for x in product(range(6), repeat=6):
        if sum(x) != 15:
            continue
        ordered = sorted(x)
        if all(sum(ordered[:k]) >= subset_minimum(k)
               for k in range(1, 6)):
            out.append(x)
    return sorted(out)


def ray_subsets() -> list[tuple[int, ...]]:
    return [s for k in range(1, 6) for s in combinations(range(6), k)]


def q_vector(x: tuple[int, ...]) -> tuple[int, ...]:
    """The six affine coordinates (1,m_1,...,m_5)."""
    return (1,) + tuple(x[i] - BASE[i] for i in range(5))


def pivot_points() -> list[tuple[int, ...]]:
    """Base vertex and its five adjacent-transposition neighbours."""
    out = [BASE]
    for i in range(5):
        x = list(BASE)
        x[i], x[i + 1] = x[i + 1], x[i]
        out.append(tuple(x))
    return out


def inverse(matrix: list[list[int]]) -> list[list[Fraction]]:
    n = len(matrix)
    a = [[Fraction(v) for v in row]
         + [Fraction(int(i == j)) for j in range(n)]
         for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            raise ValueError("pivot matrix is singular")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(n):
            if r == col:
                continue
            scale = a[r][col]
            if scale:
                a[r] = [a[r][j] - scale * a[col][j]
                        for j in range(2 * n)]
    return [row[n:] for row in a]


def certificate() -> dict:
    points = lattice_points()
    pivots = pivot_points()
    assert len(points) == 2932
    assert all(p in points for p in pivots)

    # Q has the six q-vectors of the pivot monomials as columns.
    qcols = [q_vector(p) for p in pivots]
    qmat = [[qcols[j][i] for j in range(6)] for i in range(6)]
    qinv = inverse(qmat)

    # AHK^1 = Q^62 / five independent linear relations. The five
    # singleton variables x_{ {1}},...,x_{ {5}} are pivots in those
    # relations, so the remaining 57 ray variables form a basis.
    rays = ray_subsets()
    eliminated = [(i,) for i in range(5)]
    target_basis = [s for s in rays if s not in eliminated]
    assert len(rays) == 62 and len(target_basis) == 57

    # Pick 57 source monomials, disjoint from the six affine pivots.
    pivot_set = set(pivots)
    selected = [x for x in points if x not in pivot_set][:57]
    assert len(selected) == 57
    assert len(set(selected)) == 57

    # Define L(y^s_j)=z_j for selected points; L(y^x)=0 for all
    # nonselected, nonpivot points. For each pivot p_k define
    # L(y^p_k) = -sum_j (A_sj/A_pk) (Q^{-1}q_sj)_k z_j.
    # This is precisely V = -diag(A_p)^(-1) Q^{-1} D.
    pivot_images = []
    for k, p in enumerate(pivots):
        terms = []
        for j, s in enumerate(selected):
            qs = q_vector(s)
            coeff = -sum(qinv[k][i] * qs[i] for i in range(6))
            if coeff:
                terms.append({
                    "target_ray": [i + 1 for i in target_basis[j]],
                    "coefficient": str(coeff),
                    "parameter_ratio": f"A[{','.join(map(str, s))}]/A[{','.join(map(str, p))}]",
                })
        pivot_images.append({
            "source_point": list(p),
            "image_terms": terms,
        })

    # Exact symbolic verification: Q*(-Q^{-1}q_s)+q_s=0 for
    # every selected point. This is the coefficient of A_s in each
    # of the six Jacobian-image equations.
    checks = []
    for s in selected:
        qs = q_vector(s)
        w = [-sum(qinv[k][i] * qs[i] for i in range(6))
             for k in range(6)]
        residual = [
            sum(Fraction(qmat[i][k]) * w[k] for k in range(6)) + qs[i]
            for i in range(6)
        ]
        checks.append(all(v == 0 for v in residual))
    assert all(checks)

    # This particular section does not extend multiplicatively. In the
    # semigroup algebra, s_0+s_54=p_0+v. The chosen target rays
    # target_basis[0] subset target_basis[54] form a cone, hence their
    # product is a nonzero invariant codimension-two cycle in the
    # projective permutohedral variety. But v is mapped to zero.
    s0, s54 = selected[0], selected[54]
    p0 = pivots[0]
    v = (0, 2, 3, 3, 3, 4)
    assert tuple(a + b for a, b in zip(s0, s54)) == tuple(
        a + b for a, b in zip(p0, v))
    assert v in points and v not in set(selected) | set(pivots)
    r0, r54 = target_basis[0], target_basis[54]
    assert set(r0).issubset(set(r54))

    return {
        "status": "EXACT_DEGREE_ONE_LINEAR_SURJECTION_ONLY",
        "source_lattice_points": len(points),
        "source_degree_one_quotient_dimension": 2926,
        "jacobian_relation_count": 6,
        "target_ray_count": 62,
        "target_degree_one_dimension": 57,
        "target_basis": [[i + 1 for i in s] for s in target_basis],
        "selected_source_points": [list(x) for x in selected],
        "pivot_source_points": [list(x) for x in pivots],
        "pivot_affine_matrix": qmat,
        "pivot_affine_matrix_inverse": [
            [str(v) for v in row] for row in qinv
        ],
        "pivot_images": pivot_images,
        "jacobian_compatibility_checks": len(checks),
        "jacobian_compatibility_all_exact": all(checks),
        "surjectivity_witness": "the 57 selected source monomials map to the 57 target basis rays",
        "multiplicativity": {
            "extends_to_algebra_homomorphism": False,
            "source_degree_two_binomial_witness": {
                "selected_left": list(s0),
                "selected_right": list(s54),
                "pivot_left": list(p0),
                "zero_image_right": list(v),
                "equal_sum": [a + b for a, b in zip(s0, s54)],
            },
            "target_rays": [
                [i + 1 for i in r0],
                [i + 1 for i in r54],
            ],
            "target_rays_form_chain": True,
            "reason": "the selected pair maps to a nonzero comparable-ray product, while the alternative decomposition has a zero-image factor",
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
