#!/usr/bin/env python3
"""T346: construct a rational right inverse with cokernel-order denominator."""
from math import lcm
from pathlib import Path
import sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import t343_unimodular_overlattice as t343


def integer_matrix_to_domain(P):
    return DomainMatrix(
        [[ZZ(int(P[i, j])) for j in range(P.cols)] for i in range(P.rows)],
        (P.rows, P.cols), ZZ
    )


def common_denominator(values):
    d = 1
    for value in values:
        d = lcm(d, int(value.q))
    return d


def prime_valuation(n, p):
    n = abs(int(n))
    count = 0
    while n and n % p == 0:
        n //= p
        count += 1
    return count


def audit():
    P = t343.integral_pairing_matrix()
    assert P.shape == (9, 15) and P.rank() == 9
    H = hermite_normal_form(P)
    D = abs(int(H.det()))
    assert D > 0

    smith, left, right = smith_normal_decomp(integer_matrix_to_domain(P))
    S, T, A = Matrix(left.to_list()), Matrix(right.to_list()), Matrix(smith.to_list())
    assert A == S * P * T
    assert S.det() in (1, -1) and T.det() in (1, -1)

    Y = Matrix.zeros(15, 9)
    SDI = S * (D * Matrix.eye(9))
    for i in range(9):
        invariant = abs(int(A[i, i]))
        assert invariant > 0 and D % invariant == 0
        for j in range(9):
            numerator = SDI[i, j]
            assert numerator % invariant == 0
            Y[i, j] = numerator // invariant

    X = T * Y
    assert all(value.q == 1 for value in X)
    assert P * X == D * Matrix.eye(9)
    R = X / D
    assert P * R == Matrix.eye(9)

    section_denominator = common_denominator(list(R))
    assert D % section_denominator == 0
    assert prime_valuation(section_denominator, 11) == 0

    generators = Matrix.hstack(Matrix.eye(15), R)
    denominator = common_denominator(list(generators))
    assert denominator == section_denominator
    lattice_hnf = hermite_normal_form((generators * denominator).applyfunc(int))
    assert lattice_hnf.shape == (15, 15) and lattice_hnf.det() != 0
    lattice_basis = lattice_hnf / denominator
    inclusion = lattice_basis.inv()
    assert all(value.q == 1 for value in inclusion)
    overlattice_index = abs(int(inclusion.det()))
    assert overlattice_index > 0
    assert prime_valuation(overlattice_index, 11) == 0

    return {
        "pairing_shape": P.shape,
        "smith_invariants": [abs(int(A[i, i])) for i in range(9)],
        "cokernel_order_D": D,
        "cokernel_order_11_valuation": prime_valuation(D, 11),
        "integer_lift_identity": "P*X = D*I_9 (exact)",
        "right_inverse_identity": "P*R = I_9 (exact)",
        "section_common_denominator": section_denominator,
        "section_denominator_11_valuation": prime_valuation(section_denominator, 11),
        "overlattice_index": overlattice_index,
        "overlattice_index_11_valuation": prime_valuation(overlattice_index, 11),
        "11_eliminated_from_this_exact_section": True,
        "section_canonicality": "NONCANONICAL",
        "geometric_canonicity": "OPEN",
        "classification": "EXACT_CERTIFICATE",
    }


def main():
    result = audit()
    print("T346 COKERNEL-ANNIHILATOR SECTION")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
