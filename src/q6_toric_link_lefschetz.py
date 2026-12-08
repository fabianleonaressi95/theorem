"""Exact Lefschetz/Hodge-Riemann certificate for an auxiliary cross-polytope link.

The boundary of the n-dimensional cross-polytope is a simplicial (n-1)-sphere.
Its Stanley-Reisner ring with the balanced l.s.o.p. theta_i=x_i+y_i reduces
to Q[x_1,...,x_n]/(x_1^2,...,x_n^2), the Chow ring of (P^1)^n.
This is an auxiliary PL-sphere realization of the same standard sphere
topology as a doubled-simplex link; it is NOT the barycentric face ring of
that link and no canonical identification of the two face rings is claimed.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from typing import Dict, List, Sequence, Tuple


def _rref(matrix: Sequence[Sequence[int | Fraction]], ncols: int):
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivot_columns: List[int] = []
    pivot_row = 0
    for col in range(ncols):
        selected = next((r for r in range(pivot_row, len(rows))
                         if rows[r][col] != 0), None)
        if selected is None:
            continue
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        pivot = rows[pivot_row][col]
        rows[pivot_row] = [x / pivot for x in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [rows[r][j] - factor * rows[pivot_row][j]
                           for j in range(ncols)]
        pivot_columns.append(col)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return rows, pivot_columns


def _rank(matrix: Sequence[Sequence[int | Fraction]], ncols: int) -> int:
    return len(_rref(matrix, ncols)[1])


def _nullspace(matrix: Sequence[Sequence[int | Fraction]], ncols: int):
    reduced, pivots = _rref(matrix, ncols)
    free_columns = [j for j in range(ncols) if j not in pivots]
    basis = []
    for free in free_columns:
        vector = [Fraction(0)] * ncols
        vector[free] = Fraction(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free]
        basis.append(vector)
    return basis


def _determinant(matrix: Sequence[Sequence[int | Fraction]]) -> Fraction:
    rows = [[Fraction(x) for x in row] for row in matrix]
    n = len(rows)
    if n == 0:
        return Fraction(1)
    determinant = Fraction(1)
    for col in range(n):
        selected = next((r for r in range(col, n) if rows[r][col] != 0), None)
        if selected is None:
            return Fraction(0)
        if selected != col:
            rows[col], rows[selected] = rows[selected], rows[col]
            determinant = -determinant
        pivot = rows[col][col]
        determinant *= pivot
        for r in range(col + 1, n):
            if rows[r][col] != 0:
                factor = rows[r][col] / pivot
                for j in range(col + 1, n):
                    rows[r][j] -= factor * rows[col][j]
    return determinant


def _positive_definite_sylvester(matrix: Sequence[Sequence[Fraction]]) -> bool:
    for size in range(1, len(matrix) + 1):
        leading = [list(row[:size]) for row in matrix[:size]]
        if _determinant(leading) <= 0:
            return False
    return True


def cross_polytope_link_lefschetz(n: int) -> Dict[str, object]:
    """Certify HL maps and HR signs for the toric cross-polytope sphere.

    n is the dimension of the associated product (P^1)^n; the simplicial
    sphere has dimension n-1. All ranks and signatures are exact over Q.
    """
    if n < 1:
        raise ValueError("n must be at least one")
    h_vector = tuple(comb(n, i) for i in range(n + 1))
    records = []
    for k in range(n // 2 + 1):
        source = tuple(combinations(range(n), k))
        target = tuple(combinations(range(n), n - k))
        exponent = n - 2 * k
        coefficient = factorial(exponent)

        # Multiplication by ell^(n-2k), ell=sum_i x_i, in the square-free
        # complete-intersection ring. Rows are target monomials, columns
        # are source monomials.
        hl_matrix = [
            [coefficient if set(i).issubset(j) else 0 for i in source]
            for j in target
        ]
        hl_rank = _rank(hl_matrix, len(source))
        hl_full_rank = hl_rank == len(source) == len(target)

        # Primitive subspace ker(ell^(n-2k+1)).
        primitive_exponent = exponent + 1
        if k == 0:
            primitive_basis = [[Fraction(1)]]
        else:
            primitive_target = tuple(combinations(range(n), n - k + 1))
            primitive_coefficient = factorial(primitive_exponent)
            primitive_matrix = [
                [primitive_coefficient if set(i).issubset(j) else 0
                 for i in source]
                for j in primitive_target
            ]
            primitive_basis = _nullspace(primitive_matrix, len(source))

        # Hodge-Riemann pairing Q_k(a,b)=(-1)^k deg(a*b*ell^(n-2k)).
        pairing = [
            [coefficient if set(i).isdisjoint(j) else 0 for j in source]
            for i in source
        ]
        gram = []
        for left in primitive_basis:
            row = []
            for right in primitive_basis:
                value = sum(
                    left[i] * pairing[i][j] * right[j]
                    for i in range(len(source))
                    for j in range(len(source))
                )
                row.append(value)
            gram.append(row)
        signed_gram = [
            [((-1) ** k) * value for value in row] for row in gram
        ]
        hr_positive = _positive_definite_sylvester(signed_gram)
        primitive_dimension = len(primitive_basis)
        records.append({
            "k": k,
            "source_dimension": len(source),
            "target_dimension": len(target),
            "hl_rank": hl_rank,
            "hl_full_rank": hl_full_rank,
            "primitive_dimension": primitive_dimension,
            "hr_signed_form_positive_definite": hr_positive,
            "hr_signature_positive_negative_zero": (
                (primitive_dimension, 0, 0) if k % 2 == 0
                else (0, primitive_dimension, 0)
            ),
        })

    return {
        "sphere_dimension": n - 1,
        "toric_variety": "(P^1)^n",
        "face_ring": "Q[x_1,...,x_n,y_1,...,y_n]/(x_i*y_i)",
        "lsop": "theta_i=x_i+y_i for i=1,...,n",
        "artinian_reduction": "Q[x_1,...,x_n]/(x_1^2,...,x_n^2)",
        "lefschetz_element": "ell=x_1+...+x_n",
        "h_vector": h_vector,
        "maps": tuple(records),
        "hard_lefschetz_pass": all(item["hl_full_rank"] for item in records),
        "hodge_riemann_pass": all(
            item["hr_signed_form_positive_definite"] for item in records
        ),
        "exact_field": "Q",
        "scope": (
            "auxiliary cross-polytope triangulation of the standard sphere; "
            "not the barycentric face ring of the doubled-simplex link"
        ),
    }
