#!/usr/bin/env python3
"""Exact obstruction to compressing Hesse H^1 monodromy to a line."""
import json

I = ((1, 0), (0, 1))
M1 = ((1, 0), (-3, 1))
M2 = ((1, 3), (0, 1))


def row_times_matrix(row, matrix):
    return tuple(sum(row[k] * matrix[k][j] for k in range(2)) for j in range(2))


def col_times_matrix(matrix, col):
    return tuple(sum(matrix[i][k] * col[k] for k in range(2)) for i in range(2))


def multiply(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def audit():
    assert determinant(M1) == determinant(M2) == 1
    assert row_times_matrix((1, 0), M1) == (1, 0)
    assert row_times_matrix((0, 1), M2) == (0, 1)
    assert row_times_matrix((0, 1), M1) != (0, 1)
    assert row_times_matrix((1, 0), M2) != (1, 0)
    assert col_times_matrix(M1, (0, 1)) == (0, 1)
    assert col_times_matrix(M2, (1, 0)) == (1, 0)
    assert col_times_matrix(M1, (1, 0)) != (1, 0)
    assert col_times_matrix(M2, (0, 1)) != (0, 1)

    inv1 = ((1, 0), (3, 1))
    inv2 = ((1, -3), (0, 1))
    commutator = multiply(multiply(multiply(M1, M2), inv1), inv2)
    assert determinant(commutator) == 1 and commutator != I

    return {
        "source": "T334 Hesse source-slope marking; first two local I3 monodromies",
        "M1": M1, "M2": M2,
        "determinants": [determinant(M1), determinant(M2)],
        "fixed_covector_line_M1": "span((1,0))",
        "fixed_covector_line_M2": "span((0,1))",
        "common_nonzero_invariant_covector": False,
        "fixed_vector_line_M1": "span((0,1))",
        "fixed_vector_line_M2": "span((1,0))",
        "common_nonzero_invariant_vector": False,
        "commutator": commutator,
        "commutator_nontrivial": True,
        "one_dimensional_equivariant_quotient_exists": False,
        "status": "EXACT_RANK_ONE_EQUIVARIANT_QUOTIENT_OBSTRUCTION",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
