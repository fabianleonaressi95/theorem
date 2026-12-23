#!/usr/bin/env python3
"""T350: extract a compact Smith modular obstruction from T349.

The exact HNF non-membership result is refined into a checkable witness:
an integer row y and modulus d>1 such that y*M is zero modulo d while
y*b is nonzero modulo d. If the coefficient matrix is rank deficient,
an exact left-nullspace obstruction y*M=0, y*b!=0 is accepted instead.
"""
from __future__ import annotations

from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from t349_generator_reduced_section import audit as t349_audit
from t348_integral_equivariant_section import build_reduced_integral_system


def as_domain_matrix(M):
    return DomainMatrix(
        [[ZZ(int(M[i, j])) for j in range(M.cols)] for i in range(M.rows)],
        (M.rows, M.cols), ZZ,
    )


def extract_obstruction(M, b):
    D, U, V = smith_normal_decomp(as_domain_matrix(M))
    Dm = Matrix(D.to_list())
    Um = Matrix(U.to_list())
    Vm = Matrix(V.to_list())
    assert Dm == Um * M * Vm
    assert abs(int(Um.det())) == 1
    assert abs(int(Vm.det())) == 1

    transformed_b = Um * b
    diagonal_count = min(Dm.rows, Dm.cols)
    rank = sum(1 for i in range(diagonal_count) if Dm[i, i] != 0)

    # In Smith coordinates, U*M*V=D. Thus for i<rank, row_i(U*M)
    # is divisible entrywise by d_i; for i>=rank it is exactly zero.
    for i in range(Dm.rows):
        y = Matrix([list(Um.row(i))])
        yb = int(transformed_b[i, 0])
        ym = y * M
        if i < rank:
            modulus = abs(int(Dm[i, i]))
            if modulus > 1 and yb % modulus != 0:
                assert all(int(x) % modulus == 0 for x in ym)
                return {
                    "obstruction_type": "MODULAR",
                    "row_index": i,
                    "modulus": modulus,
                    "witness_row": [int(x) for x in y],
                    "witness_dot_rhs": yb,
                    "witness_rhs_residue": yb % modulus,
                    "witness_row_times_matrix_divisible_by_modulus": True,
                    "smith_rank": rank,
                    "smith_invariants": [
                        abs(int(Dm[j, j])) for j in range(rank)
                    ],
                }
        elif yb != 0:
            assert all(int(x) == 0 for x in ym)
            return {
                "obstruction_type": "LEFT_NULLSPACE",
                "row_index": i,
                "modulus": None,
                "witness_row": [int(x) for x in y],
                "witness_dot_rhs": yb,
                "witness_rhs_residue": None,
                "witness_row_times_matrix_is_zero": True,
                "smith_rank": rank,
                "smith_invariants": [
                    abs(int(Dm[j, j])) for j in range(rank)
                ],
            }
    raise AssertionError(
        "T349 says the system is infeasible, but no Smith obstruction was extracted"
    )


def audit():
    prior = t349_audit()
    assert prior["integral_D12_equivariant_section_exists"] is False
    M, b, group_order, P, R0, K = build_reduced_integral_system(
        generator_only=True
    )
    assert group_order == 24 and M.shape == (270, 54)
    witness = extract_obstruction(M, b)
    if witness["obstruction_type"] == "MODULAR":
        assert witness["modulus"] > 1
        assert witness["witness_rhs_residue"] != 0
        assert witness["witness_row_times_matrix_divisible_by_modulus"]
    else:
        assert witness["witness_dot_rhs"] != 0
        assert witness["witness_row_times_matrix_is_zero"]
    return {
        "group_order": group_order,
        "system_shape": M.shape,
        "integer_unknown_count": M.cols,
        "classification": "EXACT_CERTIFICATE",
        "integral_D12_equivariant_section_exists": False,
        **witness,
    }


def main():
    result = audit()
    print("T350 SMITH OBSTRUCTION CERTIFICATE")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
