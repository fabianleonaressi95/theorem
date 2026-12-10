#!/usr/bin/env python3
"""Exact rational audit of the 30 proper coordinate-face Gaussian bases.

For J subset {1,...,5}, M_J(0) is the positive-orthant integral with
precision C_J. This module computes det(C_J), C_J^{-1}, and the associated
Gaussian correlation matrix exactly over Q. It gives closed orthant formulas
for dimensions 1, 2, and 3. In dimension 4 it deliberately records the
remaining four-variate orthant probability instead of pretending it is
elementary or numerically certified.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd
from typing import Iterable

N = 5


def gap_covariance_entry(i: int, j: int) -> Fraction:
    """C_ij=min(i,j)-ij/6, with indices in 1,...,5."""
    return Fraction(min(i, j), 1) - Fraction(i * j, 6)


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Exact determinant by fraction-preserving Gaussian elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    result = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign *= -1
        p = a[col][col]
        result *= p
        for r in range(col + 1, n):
            if a[r][col]:
                factor = a[r][col] / p
                for c in range(col + 1, n):
                    a[r][c] -= factor * a[col][c]
                a[r][col] = Fraction(0)
    return sign * result


def inverse(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    """Exact Gauss-Jordan inverse over Q."""
    n = len(matrix)
    a = [row[:] + [Fraction(int(i == j)) for j in range(n)]
         for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            raise ValueError("singular principal submatrix")
        a[col], a[pivot] = a[pivot], a[col]
        p = a[col][col]
        a[col] = [x / p for x in a[col]]
        for r in range(n):
            if r != col:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


def principal_matrix(subset: tuple[int, ...]) -> list[list[Fraction]]:
    return [[gap_covariance_entry(i, j) for j in subset] for i in subset]


def correlation_matrix(covariance: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(covariance)
    return [[
        Fraction(1) if i == j else
        covariance[i][j] / (covariance[i][i] * covariance[j][j]) ** Fraction(1, 2)
        for j in range(n)] for i in range(n)]


def reversal(subset: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sorted(6 - i for i in subset))


def face_records() -> list[dict[str, object]]:
    records = []
    for size in range(1, 5):
        for subset in combinations(range(1, 6), size):
            c = principal_matrix(subset)
            det = determinant(c)
            sigma = inverse(c)
            # Correlations are represented as exact rational squares:
            # rho_ij^2 = sigma_ij^2/(sigma_ii sigma_jj), with sign retained.
            rho = []
            for i in range(size):
                row = []
                for j in range(size):
                    if i == j:
                        row.append("1")
                    else:
                        q = sigma[i][j] ** 2 / (sigma[i][i] * sigma[j][j])
                        row.append(("-" if sigma[i][j] < 0 else "+") +
                                   f"sqrt({q.numerator}/{q.denominator})")
                rho.append(row)
            if size == 1:
                probability = "1/2"
            elif size == 2:
                probability = "1/4 + asin(rho_12)/(2*pi)"
            elif size == 3:
                probability = ("1/8 + (asin(rho_12)+asin(rho_13)+"
                               "asin(rho_23))/(4*pi)")
            else:
                probability = "Phi_4(0; correlation_matrix), exact orthant probability"
            records.append({
                "subset": list(subset),
                "dimension": size,
                "det_precision": f"{det.numerator}/{det.denominator}",
                "inverse_precision": [[f"{x.numerator}/{x.denominator}" for x in row]
                                      for row in sigma],
                "correlation_matrix": rho,
                "orthant_probability": probability,
                "base_integral": (
                    f"(2*pi)^({size}/2)/sqrt(det_precision) * orthant_probability"
                ),
                "reversal_orbit_representative": list(min(subset, reversal(subset))),
            })
    return records


def symmetry_representatives() -> list[tuple[int, ...]]:
    return sorted({tuple(r["reversal_orbit_representative"]) for r in face_records()})


def audit() -> dict[str, object]:
    records = face_records()
    reps = symmetry_representatives()
    by_dim = {str(k): sum(r["dimension"] == k for r in records) for k in range(1, 5)}
    reps_by_dim = {
        str(k): sum(len(s) == k for s in reps) for k in range(1, 5)
    }
    return {
        "status": "EXACT_RATIONAL_REDUCTION_WITH_OPEN_4D_ORTHANT_BASES",
        "face_integral_count": len(records),
        "reversal_symmetry": "i -> 6-i",
        "reversal_orbit_count": len(reps),
        "faces_by_dimension": by_dim,
        "reversal_representatives_by_dimension": reps_by_dim,
        "closed_form_dimensions": [1, 2, 3],
        "open_dimension": 4,
        "records": records,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
