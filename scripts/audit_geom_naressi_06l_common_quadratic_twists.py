#!/usr/bin/env python3
"""Exact affine-span and common-polar-radical audit of all QArena b12-n70 twists.

Imports the deterministic SplitMix64 matrix generator and polynomial-coordinate
conventions from audit_geom_naressi_06k_qarena_b12n70.py. It computes the
78-bit coefficient vector of each q_y(v)=q_poly(H_y v), then:
  * rank of {q_y + q_0}: affine-span dimension of the quadratic forms;
  * number 78-rank: dimension of coefficient-space linear functionals
    constant on this affine family (NOT the dimension of common forms);
  * common radical dimension of all polar differences B_y+B_0.

All calculations are exact over GF(2).
"""
from __future__ import annotations
import json
from audit_geom_naressi_06k_qarena_b12n70 import (
    POINTS, N, SEED, SplitMix64, draw_H_rows
)

PAIRS = [(i,j) for i in range(N) for j in range(i+1,N)]
assert len(PAIRS) == 66

def quadratic_coeffs(rows: list[int]) -> int:
    """Pack 12 diagonal then 66 mixed coefficients into one 78-bit integer."""
    coeff = 0
    for i in range(N):
        bit = 0
        for j in range(6):
            bit ^= ((rows[j] >> i) & 1) & ((rows[j+6] >> i) & 1)
        coeff |= bit << i
    for p,(i,k) in enumerate(PAIRS):
        bit = 0
        for j in range(6):
            bit ^= (((rows[j] >> i) & 1) & ((rows[j+6] >> k) & 1))
            bit ^= (((rows[j] >> k) & 1) & ((rows[j+6] >> i) & 1))
        coeff |= bit << (N+p)
    return coeff

def insert_basis(basis: dict[int,int], value: int) -> None:
    while value:
        pivot = value.bit_length()-1
        if pivot in basis:
            value ^= basis[pivot]
        else:
            basis[pivot] = value
            return

def binary_rank(values) -> int:
    basis = {}
    for value in values:
        insert_basis(basis, value)
    return len(basis)

def polar_difference_rows(coeff_diff: int) -> list[int]:
    """Rows of the alternating polar matrix encoded by mixed coefficients."""
    rows = [0]*N
    for p,(i,k) in enumerate(PAIRS):
        if (coeff_diff >> (N+p)) & 1:
            rows[i] |= 1 << k
            rows[k] |= 1 << i
    return rows

def audit() -> dict:
    rng = SplitMix64(SEED)
    q0 = None
    diff_basis = {}
    polar_rows = []
    distinct_forms = set()
    for _ in range(POINTS):
        rows = draw_H_rows(rng)
        qy = quadratic_coeffs(rows)
        distinct_forms.add(qy)
        if q0 is None:
            q0 = qy
        diff = qy ^ q0
        insert_basis(diff_basis, diff)
        polar_rows.extend(polar_difference_rows(diff))
    r = len(diff_basis)
    rp = binary_rank(polar_rows)
    return {
        "instance": "b12-n70",
        "seed": SEED,
        "matrices_regenerated": POINTS,
        "quadratic_coefficient_count": 78,
        "distinct_quadratic_forms": len(distinct_forms),
        "quadratic_difference_rank": r,
        "quadratic_affine_span_dimension": r,
        "coefficient_functionals_constant_on_family_dimension": 78-r,
        "polar_difference_row_rank": rp,
        "common_polar_radical_dimension": N-rp,
        "interpretation": {
            "quadratic_difference_rank": "dimension of span{q_y+q_0}; it is not the dimension of a common quadratic form space",
            "coefficient_functionals_constant_on_family_dimension": "dimension of linear functionals on the 78 coefficient coordinates that take the same value on all q_y",
            "common_polar_radical_dimension": "dimension of intersection_y ker(B_y+B_0)",
        },
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
