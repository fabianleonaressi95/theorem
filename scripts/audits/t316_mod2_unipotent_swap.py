#!/usr/bin/env python3
"""Exact characteristic-two structure of the T316 factor-swap action."""

import json

from scripts.audits.t316_integral_swap_eigensublattices import run_audit


def mat_mul(a, b, p=2):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) % p
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def mat_sub(a, b, p=2):
    return [
        [(a[i][j] - b[i][j]) % p for j in range(len(a[0]))]
        for i in range(len(a))
    ]


def rank_f2(matrix):
    a = [[x % 2 for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(rows):
            if r != rank and a[r][col]:
                a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def run_audit():
    integral = run_audit_integral()
    swap = [[0, 1], [1, 0]]
    identity = [[1, 0], [0, 1]]
    nilpotent = mat_sub(swap, identity)
    nilpotent_squared = mat_mul(nilpotent, nilpotent)

    assert nilpotent == [[1, 1], [1, 1]]
    assert nilpotent_squared == [[0, 0], [0, 0]]
    assert rank_f2(nilpotent) == 1

    # In F_2^2, ker(N) = im(N) = span{(1,1)}.
    fixed_vector = [1, 1]
    assert mat_mul(nilpotent, [[fixed_vector[0]], [fixed_vector[1]]]) == [[0], [0]]

    groups = {}
    for group in ("H3", "H5"):
        groups[group] = {
            "swap_matrix_over_F2": swap,
            "N_equals_S_minus_I": nilpotent,
            "N_squared": nilpotent_squared,
            "rank_N": 1,
            "kernel_dimension": 1,
            "image_dimension": 1,
            "kernel_equals_image": True,
            "fixed_space_basis": [[1, 1]],
            "coinvariant_dimension": 1,
            "jordan_blocks": [2],
            "reduced_plus_and_minus_generators_equal": True,
        }

    return {
        "status": "EXACT_COMBINATORIAL",
        "coefficient_field": "F_2",
        "groups": groups,
        "interpretation": (
            "The order-two factor exchange is non-semisimple in characteristic two: "
            "S=I+N with N nonzero and N^2=0. Each two-dimensional module is one "
            "Jordan block of size two; invariants and coinvariants each have dimension one."
        ),
        "integral_link": {
            "eigensublattice_index": integral["eigensublattice_index_in_H"],
            "determinant": integral["change_of_basis_determinant"],
            "warning": (
                "The mod-2 Jordan block describes the reduced swap representation. "
                "The index-two integral eigensublattice does not by itself imply "
                "2-torsion in the integral homology groups."
            ),
        },
        "scope": (
            "Reduction modulo 2 of the induced factor-swap action on H3 and H5 "
            "of (partial I^6, partial I^3_L x partial I^3_R) only."
        ),
    }


def run_audit_integral():
    return run_audit_imported()


# Keep the imported audit name distinct from this module's run_audit.
from scripts.audits.t316_integral_swap_eigensublattices import run_audit as run_audit_imported


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
