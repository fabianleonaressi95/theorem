#!/usr/bin/env python3
"""T352: construct an explicit integral section for the maximal feasible reflection.

T351 classifies the subgroup <k -> -k+1> as the unique nontrivial
conjugacy class admitting an integral equivariant section. T352 turns
that existence decision into an explicit 15x9 integer matrix R.
"""
from __future__ import annotations

import json

from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from t348_integral_equivariant_section import build_reduced_integral_system


GENERATOR = (-1, 1)


def as_domain_matrix(M):
    return DomainMatrix(
        [[ZZ(int(M[i, j])) for j in range(M.cols)] for i in range(M.rows)],
        (M.rows, M.cols), ZZ,
    )


def integer_solution(M, b):
    """Solve Mx=b over Z using a transformation-bearing Smith decomposition."""
    D_dm, U_dm, V_dm = smith_normal_decomp(as_domain_matrix(M))
    D = D_dm.to_Matrix()
    U = U_dm.to_Matrix()
    V = V_dm.to_Matrix()
    assert D == U * M * V
    c = U * b
    y = Matrix.zeros(M.cols, 1)

    diagonal = min(D.rows, D.cols)
    rank = 0
    for i in range(diagonal):
        d = int(D[i, i])
        value = int(c[i, 0])
        if d == 0:
            assert value == 0, "Smith zero row has nonzero transformed RHS"
        else:
            assert value % d == 0, "transformed RHS is not divisible by Smith invariant"
            y[i, 0] = value // d
            rank += 1
        for j in range(D.cols):
            if j != i:
                assert D[i, j] == 0
    for i in range(diagonal, D.rows):
        assert c[i, 0] == 0, "left-null Smith row obstructs integer feasibility"

    x = V * y
    assert x.shape == (M.cols, 1)
    assert M * x == b
    return x, rank


def audit():
    M, b, group_order, P, R0, K = build_reduced_integral_system(
        generator_parameters=[GENERATOR]
    )
    assert group_order == 24
    assert M.shape == (135, 54)
    assert b.shape == (135, 1)
    assert P.shape == (9, 15)
    assert R0.shape == (15, 9)
    assert K.shape == (15, 6)

    x, smith_rank = integer_solution(M, b)
    C = Matrix(6, 9, list(x))
    R = R0 + K * C

    # These are the two defining properties of the requested section.
    assert all(value.q == 1 for value in R)
    assert P * R == Matrix.eye(9)
    assert M * x == b

    return {
        "ambient_group": "D12",
        "ambient_group_order": group_order,
        "subgroup_generator": list(GENERATOR),
        "subgroup_action": "k -> -k+1 (mod 12)",
        "subgroup_order": 2,
        "integer_system_shape": list(M.shape),
        "smith_rank": smith_rank,
        "kernel_coordinate_matrix_C": [[int(C[i, j]) for j in range(9)] for i in range(6)],
        "explicit_section_matrix_R": [[int(R[i, j]) for j in range(9)] for i in range(15)],
        "right_inverse_identity_PR_equals_I9": P * R == Matrix.eye(9),
        "equivariance_equations_Mx_equals_b": M * x == b,
        "all_entries_integral": all(value.q == 1 for value in R),
        "classification": "EXACT_CERTIFICATE",
    }


def main():
    result = audit()
    print("T352 EXPLICIT INTEGRAL REFLECTION SECTION")
    for key, value in result.items():
        print(f"{key}={json.dumps(value, separators=(',', ':'))}")
    print("PASS")


if __name__ == "__main__":
    main()
