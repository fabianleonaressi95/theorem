#!/usr/bin/env python3
"""T348: symplectic elementary divisors and Lagrangian existence certificate."""
from math import prod, isqrt
from pathlib import Path
import sys

from sympy import factorint

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from t347_finite_discriminant_linking_form import run_audit as run_t347
from t346_radical_saturation_symplectic_quotient import run_audit as run_t346


EXPECTED_ELEMENTARY = [21, 273, 6825, 81900, 81900, 163800, 163800, 163800]
EXPECTED_PRIMARY_LAGRANGIAN = {
    2: [4, 4, 8, 8, 8],
    3: [3, 3, 3, 9, 9, 9, 9, 9],
    5: [25] * 6,
    7: [7] * 8,
    13: [13] * 7,
}


def run_audit():
    finite = run_t347()
    quotient = run_t346()
    smith = finite["smith_invariants"]
    elementary = quotient["symplectic_elementary_divisors"]

    assert len(smith) == 16 and len(elementary) == 8
    assert elementary == EXPECTED_ELEMENTARY
    assert all(smith[2*i] == smith[2*i+1] == elementary[i]
               for i in range(8))
    assert all(elementary[i] % elementary[i-1] == 0
               for i in range(1, len(elementary)))

    # In the standard finite symplectic normal form,
    # A ~= direct_sum_i ((Z/d_i) x (Z/d_i)).
    # The first cyclic factor in each hyperbolic plane is Lagrangian.
    lagrangian_order = prod(elementary)
    group_order = finite["order"]
    assert lagrangian_order * lagrangian_order == group_order
    assert isqrt(group_order) ** 2 == group_order
    assert lagrangian_order == isqrt(group_order)

    primary_lagrangian = {}
    for p in sorted(finite["prime_factorization"]):
        factors = [p ** factorint(d).get(p, 0)
                   for d in elementary if factorint(d).get(p, 0)]
        primary_lagrangian[p] = factors
        assert prod(factors) == p ** (finite["prime_factorization"][p] // 2)
    assert primary_lagrangian == EXPECTED_PRIMARY_LAGRANGIAN

    # The pairing is perfect and alternating by T347. For each p-primary
    # component, the standard decomposition theorem for finite abelian
    # groups with perfect alternating pairing splits off hyperbolic
    # planes (Z/p^k)^2. Their first factors form an isotropic subgroup
    # equal to its own orthogonal complement.
    print("T348 EXACT FINITE SYMPLECTIC / LAGRANGIAN AUDIT")
    print(f"symplectic_elementary_divisors={elementary}")
    print(f"paired_smith_invariants={all(smith[2*i] == smith[2*i+1] for i in range(8))}")
    print(f"discriminant_group_order={group_order}")
    print(f"lagrangian_order={lagrangian_order}")
    print(f"lagrangian_primary_elementary_divisors={primary_lagrangian}")
    print("lagrangian_isotropic_and_self_orthogonal_by_finite_symplectic_normal_form=True")
    print("lagrangian_exists=True")
    print("explicit_generators_in_original_Z16_coordinates=False")
    print("STATUS: exact arithmetic invariants plus theorem-backed Lagrangian existence")
    print("BOUNDARY: no explicit coordinate generators or integral unimodularity claimed")
    print("PASS")
    return {
        "elementary_divisors": elementary,
        "group_order": group_order,
        "lagrangian_order": lagrangian_order,
        "lagrangian_primary": primary_lagrangian,
        "explicit_generators": False,
    }


if __name__ == "__main__":
    run_audit()
