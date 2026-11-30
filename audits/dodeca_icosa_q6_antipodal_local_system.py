"""Antipodal PSU/Anti-Twin quotient with the nontrivial Z2 local system.

The geometric involution is the golden cut-and-project antipode
    iota(b) = 1 - b,   F(1-b) = -F(b).
On the boundary of the six-cube it acts freely and the quotient is RP^5.
This is NOT the internal sheet exchange J_AT: it is a separate geometric
deck transformation.  The sign local system has monodromy -1 around the
nontrivial loop of RP^5.

All cellular boundaries, quotient relations and d^2 checks are integral.
Ranks are certified over F_1000003 by matching modular lower bounds with
chain-complex upper bounds.  The product-cylinder relative complex shifts
the resulting local-system homology up by one degree.
"""
from __future__ import annotations

from itertools import combinations, product
import json

PRIME = 1000003
N = 6


def cells(k: int) -> list[tuple[int, ...]]:
    """Oriented k-faces of the six-cube boundary; -1 denotes a free axis."""
    out = []
    for free in combinations(range(N), k):
        free_set = set(free)
        fixed_axes = [i for i in range(N) if i not in free_set]
        for bits in product((0, 1), repeat=N-k):
            cell = [0] * N
            for axis in free:
                cell[axis] = -1
            for axis, bit in zip(fixed_axes, bits):
                cell[axis] = bit
            out.append(tuple(cell))
    return out


def antipode(cell: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-1 if value == -1 else 1-value for value in cell)


def quotient_coordinate(cell, degree, index, character):
    """Coordinate in coinvariants with deck character +/-1.

    The geometric push-forward on an oriented k-cell contributes (-1)^k.
    The local-system relation is iota_* c = character * c.
    """
    opposite = antipode(cell)
    representative = min(cell, opposite)
    coefficient = 1 if cell == representative else character * ((-1) ** degree)
    return index[representative], coefficient


def quotient_complex(character: int):
    if character not in (-1, 1):
        raise ValueError("deck character must be +1 or -1")
    reps = []
    full_by_degree = []
    indices = []
    for k in range(6):
        full = cells(k)
        full_by_degree.append(full)
        degree_reps = sorted({min(c, antipode(c)) for c in full})
        reps.append(degree_reps)
        indices.append({c: i for i, c in enumerate(degree_reps)})

    boundaries = []
    for k in range(1, 6):
        target_index = indices[k-1]
        matrix = [[0 for _ in reps[k]] for _ in reps[k-1]]
        for col, cell in enumerate(reps[k]):
            free_axes = [i for i, value in enumerate(cell) if value == -1]
            for position, axis in enumerate(free_axes):
                sign = 1 if position % 2 == 0 else -1
                for side, boundary_sign in ((0, -sign), (1, sign)):
                    face = list(cell)
                    face[axis] = side
                    row, twist = quotient_coordinate(
                        tuple(face), k-1, target_index, character
                    )
                    matrix[row][col] += boundary_sign * twist
        boundaries.append(matrix)
    return reps, boundaries


def matmul(a, b):
    if not a or not b:
        return []
    rows, inner, cols = len(a), len(b), len(b[0])
    out = [[0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            if a[i][k]:
                for j in range(cols):
                    out[i][j] += a[i][k] * b[k][j]
    return out


def rank_mod(matrix, prime=PRIME):
    if not matrix:
        return 0
    a = [[value % prime for value in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows)
                      if a[r][col] % prime), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inv = pow(a[pivot_row][col], prime-2, prime)
        a[pivot_row] = [(value * inv) % prime for value in a[pivot_row]]
        for r in range(pivot_row+1, rows):
            factor = a[r][col]
            if factor:
                a[r] = [(a[r][j] - factor*a[pivot_row][j]) % prime
                        for j in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def max_abs(matrix):
    return max((abs(value) for row in matrix for value in row), default=0)


def audit_character(character: int):
    reps, boundaries = quotient_complex(character)
    dims = [len(group) for group in reps]
    d2_residuals = [
        max_abs(matmul(boundaries[k-1], boundaries[k]))
        for k in range(1, len(boundaries))
    ]
    ranks = [rank_mod(matrix) for matrix in boundaries]

    # RP^5 is connected.  This gives rank(d1)<=dim(C0)-1 for
    # the trivial system; for the sign system the general bound is dim(C0).
    upper = []
    previous_rank_upper = 0
    for k, matrix in enumerate(boundaries, start=1):
        target_dim = dims[k-1]
        source_dim = dims[k]
        if k == 1 and character == 1:
            bound = min(source_dim, target_dim-1)
        else:
            bound = min(source_dim, target_dim-previous_rank_upper)
        upper.append(bound)
        previous_rank_upper = bound
    if ranks != upper:
        raise AssertionError(
            f"modular ranks {ranks} do not meet chain upper bounds {upper}"
        )

    betti = []
    for k, dimension in enumerate(dims):
        incoming = ranks[k] if k < len(ranks) else 0
        outgoing = ranks[k-1] if k > 0 else 0
        betti.append(dimension-incoming-outgoing)
    if any(d2_residuals):
        raise AssertionError(f"quotient chain identity failed: {d2_residuals}")

    return {
        "deck_character": character,
        "chain_dimensions_degrees_0_to_5": dims,
        "boundary_ranks_degrees_1_to_5_mod_prime": ranks,
        "chain_upper_bounds_degrees_1_to_5": upper,
        "betti_degrees_0_to_5": betti,
        "d_squared_max_abs_residuals": d2_residuals,
        "ranks_certified_over_Q": ranks == upper,
    }


def run_audit():
    untwisted = audit_character(+1)
    twisted = audit_character(-1)
    if untwisted["chain_dimensions_degrees_0_to_5"] != [32, 96, 120, 80, 30, 6]:
        raise AssertionError("unexpected antipodal quotient cell counts")
    if untwisted["betti_degrees_0_to_5"] != [1, 0, 0, 0, 0, 1]:
        raise AssertionError("untwisted RP5 homology mismatch")
    if twisted["betti_degrees_0_to_5"] != [0, 0, 0, 0, 0, 0]:
        raise AssertionError("sign-local-system homology should be rationally acyclic")
    if untwisted["boundary_ranks_degrees_1_to_5_mod_prime"] != [31, 65, 55, 25, 5]:
        raise AssertionError("unexpected untwisted quotient boundary ranks")
    if twisted["boundary_ranks_degrees_1_to_5_mod_prime"] != [32, 64, 56, 24, 6]:
        raise AssertionError("unexpected twisted quotient boundary ranks")
    if not untwisted["ranks_certified_over_Q"] or not twisted["ranks_certified_over_Q"]:
        raise AssertionError("quotient ranks lack rational certificates")

    return {
        "status": "pass",
        "geometric_involution": "iota(b)=1-b; F(1-b)=-F(b)",
        "quotient": "boundary of 6-cube / antipode = RP^5",
        "local_system": "rank-one rational local system with monodromy -1",
        "distinction": (
            "geometric antipodal deck transformation is distinct from "
            "the internal PSU/Anti-Twin sheet exchange J_AT"
        ),
        "modular_prime": PRIME,
        "untwisted": untwisted,
        "twisted": twisted,
        "relative_cylinder": {
            "pair": "(RP^5 x I, RP^5 x {0,1})",
            "homology_shift": "H_k(pair;L)=H_{k-1}(RP^5;L)",
            "untwisted_relative_betti_degrees_1_to_6":
                [1, 0, 0, 0, 0, 1],
            "twisted_relative_betti_degrees_1_to_6":
                [0, 0, 0, 0, 0, 0],
            "sheet_reflection_character": -1,
        },
        "interpretation": (
            "The geometrically sourced nontrivial sign local system removes "
            "the rational inter-sheet H1 bridge class; it does not create a "
            "new rational charge or derive 1/120."
        ),
        "scope": (
            "Exact cubical quotient chain construction; finite-field rank "
            "certificates with chain upper bounds; no continuum gauge action "
            "or physical axial U(1) is inferred."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
