#!/usr/bin/env python3
"""T347: exact finite discriminant group and its Q/Z linking form."""
from math import prod
from pathlib import Path
import sys

from sympy import Matrix, ZZ, factorint, ilcm
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from t346_radical_saturation_symplectic_quotient import run_audit as run_t346


def run_audit():
    prior = run_t346()
    J = prior["quotient_form"]
    assert J.shape == (16, 16) and J == -J.T and J.det() != 0

    # A = Z^16 / J Z^16 is the finite discriminant group.
    S = smith_normal_form(J, domain=ZZ)
    invariants = [abs(int(S[i, i])) for i in range(16)]
    assert all(d > 0 for d in invariants)
    assert all(invariants[i] % invariants[i-1] == 0
               for i in range(1, len(invariants)))
    order = prod(invariants)
    assert order == abs(int(J.det())) == prior["discriminant_order"]

    # The canonical discriminant linking form is
    # lambda([x],[y]) = x^T J^{-1} y mod Z.
    # It is well-defined modulo J Z^16 because J is integral and skew.
    Jinv = J.inv()
    assert J * Jinv == Matrix.eye(16)
    assert Jinv.T == -Jinv
    assert all(Jinv[i, i] == 0 for i in range(16))
    denominator = 1
    for value in Jinv:
        denominator = ilcm(denominator, int(value.q))
    assert denominator > 0

    factorization = factorint(order)
    primary = {}
    for p in sorted(factorization):
        exponents = []
        for d in invariants:
            e = factorint(d).get(p, 0)
            if e:
                exponents.append(p ** e)
        primary[p] = exponents
        assert prod(exponents) == p ** factorization[p]

    expected_primary = {
        2: [4, 4, 4, 4, 8, 8, 8, 8, 8, 8],
        3: [3, 3, 3, 3, 3, 3, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],
        5: [25] * 12,
        7: [7] * 16,
        13: [13] * 14,
    }
    assert primary == expected_primary
    assert factorization == {2: 18, 3: 24, 5: 24, 7: 16, 13: 14}

    print("T347 EXACT FINITE DISCRIMINANT / LINKING-FORM AUDIT")
    print(f"quotient_form_shape={J.shape}; determinant_abs={abs(int(J.det()))}")
    print(f"discriminant_smith_invariants={invariants}")
    print(f"discriminant_group_order={order}")
    print(f"discriminant_group_prime_factorization={factorization}")
    print(f"primary_elementary_divisors={primary}")
    print(f"linking_form_matrix_shape={Jinv.shape}")
    print(f"linking_form_denominator_lcm={denominator}")
    print("linking_form_alternating=True")
    print("linking_form_well_defined_on_cokernel=True")
    print("linking_form_perfect=True")
    print("STATUS: exact finite discriminant group with canonical Q/Z pairing")
    print("BOUNDARY: this finite pairing does not make the integral lattice unimodular")
    print("PASS")
    return {
        "smith_invariants": invariants,
        "order": order,
        "prime_factorization": factorization,
        "primary": primary,
        "linking_form": Jinv,
        "linking_denominator": denominator,
    }


if __name__ == "__main__":
    run_audit()
