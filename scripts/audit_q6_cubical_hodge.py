#!/usr/bin/env python3
"""Exact cubical-chain and finite Hodge audit for the 3-skeleton of the 6-cube.

Standard-library only. All boundary matrices and ranks are computed over Q
using integer incidence data and exact Fraction elimination.
Run: python scripts/audit_q6_cubical_hodge.py
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json
from math import comb


N = 6


def cells_of_dimension(k: int):
    """Cells [a; I], with I free and a_i=0 for i in I."""
    out = []
    for free in combinations(range(N), k):
        free_mask = sum(1 << i for i in free)
        fixed = [i for i in range(N) if i not in free]
        for bits in range(1 << len(fixed)):
            base = 0
            for j, coordinate in enumerate(fixed):
                if (bits >> j) & 1:
                    base |= 1 << coordinate
            out.append((free_mask, base))
    return sorted(out)


def boundary_matrix(cells_k, cells_km1):
    """Return columns of partial_k as sparse {row: integer} dictionaries."""
    index = {cell: i for i, cell in enumerate(cells_km1)}
    columns = []
    for free_mask, base in cells_k:
        free = [i for i in range(N) if (free_mask >> i) & 1]
        column = {}
        for j, coordinate in enumerate(free):
            reduced_mask = free_mask ^ (1 << coordinate)
            lower = (reduced_mask, base)
            upper = (reduced_mask, base | (1 << coordinate))
            sign = -1 if j % 2 else 1
            lo, hi = index[lower], index[upper]
            column[lo] = column.get(lo, 0) - sign
            column[hi] = column.get(hi, 0) + sign
        columns.append({r: v for r, v in column.items() if v})
    return columns


def compose_is_zero(left_columns, right_columns):
    """Test left * right == 0, where columns encode sparse matrices."""
    for column in right_columns:
        result = {}
        for middle, coefficient in column.items():
            for row, value in left_columns[middle].items():
                result[row] = result.get(row, 0) + coefficient * value
        if any(result.values()):
            return False
    return True


def exact_rank(columns):
    """Exact column rank over Q by sparse Gaussian elimination."""
    basis = {}
    rank = 0
    for column in columns:
        vector = {r: Fraction(v) for r, v in column.items() if v}
        while vector:
            pivot = min(vector)
            if pivot not in basis:
                scale = vector[pivot]
                basis[pivot] = {r: value / scale for r, value in vector.items()}
                rank += 1
                break
            factor = vector[pivot]
            for row, value in basis[pivot].items():
                updated = vector.get(row, Fraction(0)) - factor * value
                if updated:
                    vector[row] = updated
                else:
                    vector.pop(row, None)
    return rank


def add_outer_product(matrix_columns, vector):
    """Add v v^T to a sparse column-oriented square matrix."""
    for row, a in vector:
        target = matrix_columns[row]
        for col, b in vector:
            value = target.get(col, 0) + a * b
            if value:
                target[col] = value
            else:
                target.pop(col, None)


def hodge_laplacian(k, cell_counts, boundaries):
    """Build Delta_k = partial_k^T partial_k + partial_{k+1} partial_{k+1}^T."""
    size = cell_counts[k]
    laplacian = [dict() for _ in range(size)]

    # partial_k^T partial_k: sum over (k-1)-cells of incidence outer products.
    if k >= 1:
        for lower_row in range(cell_counts[k - 1]):
            incident = [
                (column_index, column.get(lower_row, 0))
                for column_index, column in enumerate(boundaries[k])
                if lower_row in column
            ]
            add_outer_product(laplacian, incident)

    # partial_{k+1} partial_{k+1}^T: sum over (k+1)-cells.
    if k < 3:
        for column in boundaries[k + 1]:
            add_outer_product(laplacian, list(column.items()))

    # Symmetry is checked exactly; the Gram-sum construction proves PSD.
    for col, entries in enumerate(laplacian):
        for row, value in entries.items():
            if laplacian[row].get(col, 0) != value:
                raise AssertionError(f"Delta_{k} is not symmetric at ({row},{col})")
    return laplacian


def verify_vertex_walsh_spectrum(vertices, edges):
    """Verify L chi_S = 2|S| chi_S for all 64 Walsh characters."""
    vertex_index = {v: i for i, v in enumerate(vertices)}
    adjacency = [[] for _ in vertices]
    for free_mask, base in edges:
        coordinate = (free_mask & -free_mask).bit_length() - 1
        lower = vertex_index[(0, base)]
        upper = vertex_index[(0, base | (1 << coordinate))]
        adjacency[lower].append(upper)
        adjacency[upper].append(lower)

    if any(len(neighbors) != N for neighbors in adjacency):
        raise AssertionError("The 1-skeleton is not 6-regular")

    multiplicities = [0] * (N + 1)
    for subset in range(1 << N):
        weight = subset.bit_count()
        multiplicities[weight] += 1
        character = [
            -1 if (subset & vertex).bit_count() % 2 else 1
            for _, vertex in vertices
        ]
        eigenvalue = 2 * weight
        for i, neighbors in enumerate(adjacency):
            lhs = N * character[i] - sum(character[j] for j in neighbors)
            if lhs != eigenvalue * character[i]:
                raise AssertionError(
                    f"Walsh eigenvector failure: subset={subset}, vertex={i}"
                )
    expected = [comb(N, j) for j in range(N + 1)]
    if multiplicities != expected:
        raise AssertionError("Unexpected Walsh multiplicities")
    return {str(2 * j): multiplicities[j] for j in range(N + 1)}


def main():
    cells = [cells_of_dimension(k) for k in range(4)]
    counts = [len(level) for level in cells]
    expected_counts = [comb(N, k) * (2 ** (N - k)) for k in range(4)]
    if counts != expected_counts or counts != [64, 192, 240, 160]:
        raise AssertionError(f"Unexpected cell counts: {counts}")

    boundaries = [None]
    for k in range(1, 4):
        boundaries.append(boundary_matrix(cells[k], cells[k - 1]))

    chain_checks = {
        "partial_1_partial_2_zero": compose_is_zero(boundaries[1], boundaries[2]),
        "partial_2_partial_3_zero": compose_is_zero(boundaries[2], boundaries[3]),
    }
    if not all(chain_checks.values()):
        raise AssertionError(f"Boundary-of-boundary check failed: {chain_checks}")

    ranks = [None] + [exact_rank(boundaries[k]) for k in range(1, 4)]
    expected_ranks = [None, 63, 129, 111]
    if ranks != expected_ranks:
        raise AssertionError(f"Unexpected boundary ranks: {ranks}")

    betti = [
        counts[0] - ranks[1],
        counts[1] - ranks[1] - ranks[2],
        counts[2] - ranks[2] - ranks[3],
        counts[3] - ranks[3],
    ]
    if betti != [1, 0, 0, 49]:
        raise AssertionError(f"Unexpected Betti numbers: {betti}")

    hodge = {}
    for k in range(4):
        laplacian = hodge_laplacian(k, counts, boundaries)
        laplacian_rank = exact_rank(laplacian)
        hodge[str(k)] = {
            "dimension": counts[k],
            "laplacian_rank_over_Q": laplacian_rank,
            "harmonic_nullity": counts[k] - laplacian_rank,
            "expected_betti": betti[k],
        }
        if hodge[str(k)]["harmonic_nullity"] != betti[k]:
            raise AssertionError(f"Hodge nullity mismatch in degree {k}")

    walsh_spectrum = verify_vertex_walsh_spectrum(cells[0], cells[1])
    euler = sum(((-1) ** k) * counts[k] for k in range(4))
    if euler != -48:
        raise AssertionError(f"Unexpected Euler characteristic: {euler}")

    report = {
        "status": "PASS",
        "arithmetic": "exact_Q",
        "complex": "3-skeleton of the 6-cube",
        "cell_counts_C0_to_C3": counts,
        "boundary_matrix_shapes": {
            "partial_1": [counts[0], counts[1]],
            "partial_2": [counts[1], counts[2]],
            "partial_3": [counts[2], counts[3]],
        },
        "boundary_ranks": ranks[1:],
        "chain_identities": chain_checks,
        "betti_numbers_b0_to_b3": betti,
        "hodge_laplacians": hodge,
        "vertex_graph_laplacian_spectrum": walsh_spectrum,
        "euler_characteristic": euler,
        "mixed_49_identification": {
            "status": "OPEN",
            "reason": (
                "The 49-dimensional coordinate subspace supported on mixed "
                "vertices lies in C^0, whereas H^3 lies in C^3. Equal dimensions "
                "do not define a canonical identification; an explicit map "
                "with declared properties is still required."
            ),
        },
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
