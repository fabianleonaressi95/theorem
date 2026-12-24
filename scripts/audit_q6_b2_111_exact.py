#!/usr/bin/env python3
"""Exact chain-complex certificate for b_2 of the 6-cube 2-skeleton.

All boundary matrices are built with integral coefficients and ranked over Q
using sparse Fraction Gaussian elimination. No floating-point arithmetic or
external algebra package is used.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
import json

BITS = tuple(product((0, 1), repeat=6))
VERTEX_INDEX = {v: i for i, v in enumerate(BITS)}


def edge_cells():
    # Oriented from the endpoint with bit i=0 to the endpoint with bit i=1.
    return tuple((v, i) for v in BITS for i in range(6) if v[i] == 0)


def square_cells():
    # Ordered coordinate orientation e_i wedge e_j, i < j.
    return tuple(
        (v, i, j)
        for v in BITS
        for i, j in combinations(range(6), 2)
        if v[i] == 0 and v[j] == 0
    )


def cube_cells():
    # Ordered coordinate orientation e_i wedge e_j wedge e_k, i < j < k.
    return tuple(
        (v, i, j, k)
        for v in BITS
        for i, j, k in combinations(range(6), 3)
        if v[i] == 0 and v[j] == 0 and v[k] == 0
    )


VERTICES = BITS
EDGES = edge_cells()
SQUARES = square_cells()
CUBES = cube_cells()
EDGE_INDEX = {cell: i for i, cell in enumerate(EDGES)}
SQUARE_INDEX = {cell: i for i, cell in enumerate(SQUARES)}


def flip(v, axis):
    w = list(v)
    w[axis] ^= 1
    return tuple(w)


def d1_columns():
    # C1 -> C0: upper endpoint minus lower endpoint.
    cols = []
    for v, axis in EDGES:
        upper = flip(v, axis)
        cols.append({VERTEX_INDEX[upper]: 1, VERTEX_INDEX[v]: -1})
    return cols


def d2_columns():
    # Boundary of oriented square e_i wedge e_j:
    # (edge j at x+e_i) - (edge j at x)
    # - (edge i at x+e_j) + (edge i at x).
    cols = []
    for v, i, j in SQUARES:
        vi = flip(v, i)
        vj = flip(v, j)
        cols.append({
            EDGE_INDEX[(vi, j)]: 1,
            EDGE_INDEX[(v, j)]: -1,
            EDGE_INDEX[(vj, i)]: -1,
            EDGE_INDEX[(v, i)]: 1,
        })
    return cols


def d3_columns():
    # Boundary of e_i wedge e_j wedge e_k is
    # sum_r (-1)^r (upper_r face - lower_r face), r=0,1,2.
    cols = []
    for v, i, j, k in CUBES:
        axes = (i, j, k)
        col = {}
        for position, axis in enumerate(axes):
            remaining = tuple(a for a in axes if a != axis)
            lower_face = SQUARE_INDEX[(v, *remaining)]
            upper_face = SQUARE_INDEX[(flip(v, axis), *remaining)]
            sign = 1 if position % 2 == 0 else -1
            col[upper_face] = col.get(upper_face, 0) + sign
            col[lower_face] = col.get(lower_face, 0) - sign
        cols.append({r: c for r, c in col.items() if c})
    return cols


def exact_sparse_rank(columns):
    """Rank of a column-oriented sparse matrix over Q."""
    pivots = {}
    for raw in columns:
        col = {r: Fraction(c) for r, c in raw.items() if c}
        while col:
            pivot = min(col)
            if pivot not in pivots:
                scale = col[pivot]
                pivots[pivot] = {r: value / scale for r, value in col.items()}
                break
            factor = col[pivot]
            for row, value in pivots[pivot].items():
                new_value = col.get(row, Fraction(0)) - factor * value
                if new_value:
                    col[row] = new_value
                elif row in col:
                    del col[row]
    return len(pivots)


def composition_is_zero(left_columns, right_columns):
    """Check left ∘ right = 0 for column-oriented matrices."""
    for right_col in right_columns:
        result = {}
        for middle_index, coefficient in right_col.items():
            for row, left_coefficient in left_columns[middle_index].items():
                result[row] = result.get(row, 0) + coefficient * left_coefficient
        if any(result.values()):
            return False
    return True


def certify():
    d1, d2, d3 = d1_columns(), d2_columns(), d3_columns()
    rank_d1 = exact_sparse_rank(d1)
    rank_d2 = exact_sparse_rank(d2)
    rank_d3 = exact_sparse_rank(d3)
    chain_1_2 = composition_is_zero(d1, d2)
    chain_2_3 = composition_is_zero(d2, d3)

    beta_1 = len(EDGES) - rank_d1 - rank_d2
    beta_2_skeleton = len(SQUARES) - rank_d2
    beta_2_full = len(SQUARES) - rank_d2 - rank_d3

    return {
        "status": "EXACT_CERTIFICATE",
        "coefficient_field": "Q (exact Fraction arithmetic)",
        "complex": "standard oriented cubical chain complex of I^6",
        "cell_counts": {
            "C0": len(VERTICES),
            "C1": len(EDGES),
            "C2": len(SQUARES),
            "C3": len(CUBES),
        },
        "boundary_ranks": {
            "rank_d1": rank_d1,
            "rank_d2": rank_d2,
            "rank_d3": rank_d3,
        },
        "chain_condition": {
            "d1_d2_zero": chain_1_2,
            "d2_d3_zero": chain_2_3,
        },
        "betti_numbers": {
            "b0": 1,
            "b1": beta_1,
            "b2_two_skeleton": beta_2_skeleton,
            "b2_full_cubical_complex": beta_2_full,
        },
        "euler_characteristic_two_skeleton": (
            len(VERTICES) - len(EDGES) + len(SQUARES)
        ),
        "conclusion": (
            "The 2-skeleton has b2=111. Attaching the 160 standard "
            "3-cubes contributes rank(d3)=111 and kills all H2; "
            "the full 6-cube is contractible."
        ),
    }


if __name__ == "__main__":
    report = certify()
    print(json.dumps(report, indent=2, sort_keys=True))
    expected = (
        report["cell_counts"] == {"C0": 64, "C1": 192, "C2": 240, "C3": 160}
        and report["boundary_ranks"] == {
            "rank_d1": 63, "rank_d2": 129, "rank_d3": 111
        }
        and report["chain_condition"] == {
            "d1_d2_zero": True, "d2_d3_zero": True
        }
        and report["betti_numbers"] == {
            "b0": 1, "b1": 0, "b2_two_skeleton": 111,
            "b2_full_cubical_complex": 0
        }
    )
    raise SystemExit(0 if expected else 1)
