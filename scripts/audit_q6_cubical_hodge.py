#!/usr/bin/env python3
"""Exact cubical-chain and finite Hodge audit for the 3-skeleton of the 6-cube.

Standard-library only. All boundary matrices and ranks are computed over Q
using integer incidence data and exact Fraction elimination.
Run: python scripts/audit_q6_cubical_hodge.py
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations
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



def exact_rref_kernel(columns, nrows, ncols):
    """Return exact RREF pivots, free columns and a Q-basis of ker(A)."""
    matrix = [
        [Fraction(columns[j].get(i, 0)) for j in range(ncols)]
        for i in range(nrows)
    ]
    pivot_cols = []
    pivot_row = 0
    for col in range(ncols):
        pivot = next((i for i in range(pivot_row, nrows) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        scale = matrix[pivot_row][col]
        matrix[pivot_row] = [value / scale for value in matrix[pivot_row]]
        for row in range(nrows):
            if row != pivot_row and matrix[row][col]:
                factor = matrix[row][col]
                matrix[row] = [
                    value - factor * pivot_value
                    for value, pivot_value in zip(matrix[row], matrix[pivot_row])
                ]
        pivot_cols.append(col)
        pivot_row += 1
        if pivot_row == nrows:
            break

    pivot_set = set(pivot_cols)
    free_cols = [col for col in range(ncols) if col not in pivot_set]
    kernel_basis = []
    for free_col in free_cols:
        vector = [Fraction(0) for _ in range(ncols)]
        vector[free_col] = Fraction(1)
        for row, pivot_col in enumerate(pivot_cols):
            vector[pivot_col] = -matrix[row][free_col]
        kernel_basis.append(vector)
    return pivot_cols, free_cols, kernel_basis


def permute_cubical_cell(cell, coordinate_permutation):
    """Apply a coordinate permutation, including its induced orientation sign."""
    free_mask, base = cell
    old_free = [i for i in range(N) if (free_mask >> i) & 1]
    mapped_free = [coordinate_permutation[i] for i in old_free]
    inversions = sum(
        mapped_free[i] > mapped_free[j]
        for i in range(len(mapped_free))
        for j in range(i + 1, len(mapped_free))
    )
    sign = -1 if inversions % 2 else 1
    new_free = sorted(mapped_free)
    new_mask = sum(1 << i for i in new_free)
    new_base = 0
    for i in range(N):
        if not ((free_mask >> i) & 1) and ((base >> i) & 1):
            new_base |= 1 << coordinate_permutation[i]
    return (new_mask, new_base), sign


def chain_character(cells_k, coordinate_permutation):
    """Trace of the induced oriented coordinate-permutation action on C_k."""
    trace = 0
    for cell in cells_k:
        image, sign = permute_cubical_cell(cell, coordinate_permutation)
        if image == cell:
            trace += sign
    return trace


def fixed_nonzero_vectors(coordinate_permutation):
    """Number of nonzero F_2^3 vectors fixed by a permutation of 3 coordinates."""
    return sum(
        1
        for vector in range(1, 1 << 3)
        if sum(
            ((vector >> i) & 1) << coordinate_permutation[i]
            for i in range(3)
        ) == vector
    )


def compare_mixed_and_harmonic_characters(cells):
    """Compare characters on S3 x S3; one mismatch disproves equivariance."""
    mismatches = []
    tested = 0
    for left_perm in permutations(range(3)):
        for right_perm in permutations(range(3)):
            coordinate_perm = tuple(left_perm) + tuple(3 + i for i in right_perm)
            traces = [
                chain_character(cells[k], coordinate_perm)
                for k in range(4)
            ]
            # Euler-Poincare character identity; H_0 is the trivial module
            # and H_1=H_2=0 for this 3-skeleton.
            harmonic_character = 1 - traces[0] + traces[1] - traces[2] + traces[3]
            mixed_character = (
                fixed_nonzero_vectors(left_perm)
                * fixed_nonzero_vectors(right_perm)
            )
            tested += 1
            if harmonic_character != mixed_character:
                mismatches.append({
                    "left_permutation": list(left_perm),
                    "right_permutation": list(right_perm),
                    "chain_traces_C0_to_C3": traces,
                    "H3_character": harmonic_character,
                    "mixed_vertex_character": mixed_character,
                })
    return {
        "group": "S3 x S3 acting by coordinate permutations in the two 3-bit factors",
        "elements_tested": tested,
        "character_mismatches": len(mismatches),
        "first_mismatch": mismatches[0] if mismatches else None,
        "equivariant_isomorphism_exists": len(mismatches) == 0,
    }


def build_noncanonical_mixed_to_harmonic_map(cells, boundary_3):
    """Map lexicographic mixed-state basis to the RREF kernel basis of partial_3."""
    pivot_cols, free_cols, kernel_basis = exact_rref_kernel(
        boundary_3, len(cells[2]), len(cells[3])
    )
    mixed_states = [
        (left, right)
        for left in range(1, 1 << 3)
        for right in range(1, 1 << 3)
    ]
    if len(mixed_states) != len(kernel_basis):
        raise AssertionError("Mixed-state dimension does not equal dim ker(partial_3)")

    for vector in kernel_basis:
        for row in range(len(cells[2])):
            value = sum(
                Fraction(boundary_3[col].get(row, 0)) * vector[col]
                for col in range(len(cells[3]))
            )
            if value:
                raise AssertionError("RREF kernel basis contains a non-cycle")

    mapping = []
    for state, free_col in zip(mixed_states, free_cols):
        free_cell = cells[3][free_col]
        mapping.append({
            "mixed_state": list(state),
            "free_3_cell": {
                "free_coordinate_mask": free_cell[0],
                "fixed_coordinate_bits": free_cell[1],
            },
        })
    return {
        "status": "EXACT_NONCANONICAL_LINEAR_ISOMORPHISM",
        "domain_basis_order": "lexicographic (left=1..7, right=1..7)",
        "codomain_basis": "RREF nullspace basis of partial_3 over Q, using lexicographic cell order",
        "dimension": len(kernel_basis),
        "boundary_kernel_verified_exactly": True,
        "pivot_column_count": len(pivot_cols),
        "free_column_count": len(free_cols),
        "basis_assignment": mapping,
        "equivariance": "NOT_CLAIMED; see S3 x S3 character obstruction",
    }


def dense_matrix_product(left, right):
    """Exact dense matrix product over Q, skipping zero entries."""
    rows, inner, cols = len(left), len(right), len(right[0])
    result = [[Fraction(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k, value in enumerate(left[i]):
            if value:
                for j, other in enumerate(right[k]):
                    if other:
                        result[i][j] += value * other
    return result


def exact_dense_rank(rows):
    """Exact row rank over Q for a dense matrix."""
    pivots = {}
    for row in rows:
        vector = {j: value for j, value in enumerate(row) if value}
        while vector:
            pivot = min(vector)
            if pivot not in pivots:
                scale = vector[pivot]
                pivots[pivot] = {
                    j: value / scale for j, value in vector.items()
                }
                break
            factor = vector[pivot]
            for j, value in pivots[pivot].items():
                updated = vector.get(j, Fraction(0)) - factor * value
                if updated:
                    vector[j] = updated
                else:
                    vector.pop(j, None)
    return len(pivots)


def apply_coordinate_permutation_to_chain(vector, cells_3, coordinate_permutation):
    """Apply a signed coordinate permutation to a 3-chain."""
    index = {cell: i for i, cell in enumerate(cells_3)}
    result = [Fraction(0) for _ in cells_3]
    for source, coefficient in enumerate(vector):
        if coefficient:
            image, sign = permute_cubical_cell(
                cells_3[source], coordinate_permutation
            )
            result[index[image]] += sign * coefficient
    return result


def build_diagonal_c3_equivariant_map(cells, boundary_3, kernel_basis, free_cols):
    """Reynolds-average a fixed diagonal seed to obtain an exact C3 intertwiner."""
    # Simultaneous cyclic rotation of the three coordinates in each factor.
    coordinate_cycle = (1, 2, 0, 4, 5, 3)
    mixed_states = [
        (left, right)
        for left in range(1, 1 << 3)
        for right in range(1, 1 << 3)
    ]
    state_index = {state: i for i, state in enumerate(mixed_states)}

    def rotate_vector(vector):
        return sum(
            ((vector >> i) & 1) << ((i + 1) % 3)
            for i in range(3)
        )

    state_cycle = [
        state_index[(rotate_vector(left), rotate_vector(right))]
        for left, right in mixed_states
    ]
    state_cycle_squared = [state_cycle[state_cycle[j]] for j in range(49)]

    # P is the permutation representation on the 49 mixed states.
    P = [[Fraction(0) for _ in range(49)] for _ in range(49)]
    for source, target in enumerate(state_cycle):
        P[target][source] = Fraction(1)

    # M is the induced action on ker(partial_3), in the RREF kernel basis.
    cell_action = [[Fraction(0) for _ in range(49)] for _ in range(49)]
    for source, basis_vector in enumerate(kernel_basis):
        image = apply_coordinate_permutation_to_chain(
            basis_vector, cells[3], coordinate_cycle
        )
        for target, free_column in enumerate(free_cols):
            cell_action[target][source] = image[free_column]

    M2 = dense_matrix_product(cell_action, cell_action)
    # A0 is a deterministic seed: diagonal entries 1,...,49.
    seed = [
        [Fraction(i + 1) if i == j else Fraction(0) for j in range(49)]
        for i in range(49)
    ]
    M_seed = dense_matrix_product(cell_action, seed)
    M2_seed = dense_matrix_product(M2, seed)

    # Reynolds projection: A = (1/3) sum_{g in C3} M(g) A0 P(g)^(-1).
    averaged = [
        [
            (
                seed[i][j]
                + M_seed[i][state_cycle_squared[j]]
                + M2_seed[i][state_cycle[j]]
            ) / 3
            for j in range(49)
        ]
        for i in range(49)
    ]

    lhs = dense_matrix_product(cell_action, averaged)
    rhs = [
        [averaged[i][state_cycle[j]] for j in range(49)]
        for i in range(49)
    ]
    if lhs != rhs:
        raise AssertionError("C3 intertwining identity M A = A P failed")

    rank = exact_dense_rank(averaged)
    if rank != 49:
        raise AssertionError(
            f"Reynolds-averaged C3 intertwiner is singular: rank={rank}"
        )

    # Check that the induced chain action and mixed-state action both have order 3.
    M3 = dense_matrix_product(M2, cell_action)
    P2 = dense_matrix_product(P, P)
    P3 = dense_matrix_product(P2, P)
    identity = [
        [Fraction(int(i == j)) for j in range(49)]
        for i in range(49)
    ]
    if M3 != identity or P3 != identity:
        raise AssertionError("The proposed cyclic actions do not have order 3")

    mixed_character = [49, sum(P[i][i] for i in range(49)),
                       sum(P2[i][i] for i in range(49))]
    harmonic_character = [49, sum(cell_action[i][i] for i in range(49)),
                          sum(M2[i][i] for i in range(49))]
    if mixed_character != harmonic_character:
        raise AssertionError("C3 characters of mixed and harmonic modules differ")

    return {
        "status": "EXACT_C3_EQUIVARIANT_ISOMORPHISM",
        "group": "diagonal C3: simultaneous cyclic coordinate rotation in both 3-bit factors",
        "seed": "diagonal matrix diag(1,...,49) in lexicographic mixed-state and RREF-kernel bases",
        "construction": "Reynolds average A=(1/3) sum_g M(g) A0 P(g)^(-1)",
        "rank_over_Q": rank,
        "intertwining_identity_verified": "M A = A P",
        "mixed_character_on_identity_generator_generator_squared": [
            int(value) for value in mixed_character
        ],
        "harmonic_character_on_identity_generator_generator_squared": [
            int(value) for value in harmonic_character
        ],
        "denominators_in_intertwiner": sorted({
            value.denominator for row in averaged for value in row
        }),
        "canonicality": "C3-equivariant, but still depends on the declared lexicographic bases and seed",
        "boundary_kernel": "The codomain basis is the exact RREF basis of ker(partial_3)",
    }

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
    explicit_map = build_noncanonical_mixed_to_harmonic_map(cells, boundaries[3])
    character_comparison = compare_mixed_and_harmonic_characters(cells)
    _, free_cols, kernel_basis = exact_rref_kernel(
        boundaries[3], len(cells[2]), len(cells[3])
    )
    diagonal_c3_map = build_diagonal_c3_equivariant_map(
        cells, boundaries[3], kernel_basis, free_cols
    )
    if character_comparison["equivariant_isomorphism_exists"]:
        raise AssertionError("Expected the S3 x S3 character obstruction to be detected")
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
        "mixed_to_harmonic_map": explicit_map,
        "S3xS3_equivariance_test": character_comparison,
        "diagonal_C3_equivariant_map": diagonal_c3_map,
        "interpretation": {
            "linear_isomorphism": "EXACT_NONCANONICAL",
            "S3xS3_equivariant_isomorphism": "NO_GO_FOR_THIS_NATURAL_ACTION",
            "diagonal_C3_equivariant_isomorphism": "EXACT_CERTIFICATE",
            "full_GL3xGL3_equivariance": "NOT_TESTED",
        },
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
