#!/usr/bin/env python3
"""Exact relative cubical chain audit for (∂I^6, ∂I^3 × ∂I^3)."""
from fractions import Fraction
from itertools import product
import json

def build_cells():
    ambient = {k: [] for k in range(7)}
    subcomplex = set()
    for cell in product((-1, 0, 1), repeat=6):
        if cell == (0, 0, 0, 0, 0, 0):
            continue
        degree = cell.count(0)
        ambient[degree].append(cell)
        if any(x != 0 for x in cell[:3]) and any(x != 0 for x in cell[3:]):
            subcomplex.add(cell)
    relative = {k: [c for c in ambient[k] if c not in subcomplex] for k in range(7)}
    return ambient, subcomplex, relative

def cubical_boundary(cell):
    free = [i for i, value in enumerate(cell) if value == 0]
    out = {}
    for position, coordinate in enumerate(free):
        sign = -1 if position % 2 else 1
        for endpoint, endpoint_sign in ((1, 1), (-1, -1)):
            face = list(cell)
            face[coordinate] = endpoint
            face = tuple(face)
            out[face] = out.get(face, 0) + sign * endpoint_sign
    return out

def relative_matrix(source_cells, target_cells):
    row_index = {cell: i for i, cell in enumerate(target_cells)}
    matrix = [[0 for _ in source_cells] for _ in target_cells]
    for column, cell in enumerate(source_cells):
        for face, coefficient in cubical_boundary(cell).items():
            row = row_index.get(face)
            if row is not None:
                matrix[row][column] += coefficient
    return matrix

def rank_over_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        pivot_value = a[pivot_row][col]
        a[pivot_row] = [x / pivot_value for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row

def run_audit():
    ambient, subcomplex, relative = build_cells()
    d4 = relative_matrix(relative[4], relative[3])
    d5 = relative_matrix(relative[5], relative[4])
    assert [len(ambient[k]) for k in range(6)] == [64, 192, 240, 160, 60, 12]
    assert [len(relative[k]) for k in range(6)] == [0, 0, 0, 16, 24, 12]
    assert [sum(c in subcomplex for c in ambient[k]) for k in range(6)] == [64, 192, 240, 144, 36, 0]
    rank_d4, rank_d5 = rank_over_q(d4), rank_over_q(d5)
    assert (rank_d4, rank_d5) == (14, 10)
    composition = [
        [sum(d4[i][j] * d5[j][k] for j in range(len(relative[4])))
         for k in range(len(relative[5]))]
        for i in range(len(relative[3]))
    ]
    assert all(value == 0 for row in composition for value in row)
    return {
        "status": "EXACT_COMBINATORIAL",
        "ambient_f_vector_boundary_I6": [64, 192, 240, 160, 60, 12],
        "subcomplex_f_vector_K": [64, 192, 240, 144, 36, 0],
        "relative_chain_ranks_C0_to_C5": [0, 0, 0, 16, 24, 12],
        "relative_boundary_ranks_d4_d5": [rank_d4, rank_d5],
        "relative_boundary_squared_zero": True,
        "relative_betti_numbers_b0_to_b5": [0, 0, 0, 2, 0, 2],
        "relative_homology": "H_3 ≅ Z^2, H_5 ≅ Z^2; all other groups vanish",
        "homology_justification": (
            "LES: H_3(pair) ≅ H_2(K) ≅ Z^2; "
            "0→H_5(S^5)≅Z→H_5(pair)→H_4(K)≅Z→0 splits; "
            "H_4(pair)=0 and all remaining relative groups vanish."
        ),
        "euler_characteristic_relative": -4,
    }

if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
