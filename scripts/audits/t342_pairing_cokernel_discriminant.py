#!/usr/bin/env python3
"""T342: exact cokernel/discriminant audit for the T341 integral pairing.

The pairing matrix P: Z^15 -> Z^9 has full rational rank. Its finite
cokernel is measured exactly by the Smith normal form. This script
computes its invariant factors, prime-primary elementary divisors, and
order, and checks that the latter agrees with the HNF image index.

A basis change in either integral lattice is unimodular and therefore
cannot change the Smith invariants. Saturating the image inside Z^9
replaces it by Z^9; it does not make the original map surjective and
does not prove an integral perfect pairing for the original lattices.
"""
from math import prod
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from t341_integral_perfect_pairing import integral_image, quotient_map
from adiprasito_torus_c4_degree3_pairing import (
    D3, VID, degree2_relations, degree3_relations, theta_matrix,
)
from t326_rank_one_paired_subquotient import build_adiprasito_pairing


def pairing_matrix():
    _, _, B = build_adiprasito_pairing()
    R1, R2, R3 = theta_matrix(), degree2_relations(), degree3_relations()
    Q1, Q2, Q3 = quotient_map(R1), quotient_map(R2), quotient_map(R3)
    d1, H1 = integral_image(Q1)
    d2, H2 = integral_image(Q2)
    d3, H3 = integral_image(Q3)
    assert H3.shape == (1, 1) and H3[0, 0] != 0

    top_triangle = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    top_vector = Matrix([1 if m == top_triangle else 0 for m in D3])
    top_class_coordinate = (Q3 * top_vector)[0]
    top_generator = H3[0, 0] / d3
    multiplier = top_class_coordinate / top_generator
    assert multiplier.q == 1

    Pq = (H1 / d1).T * B * (H2 / d2) * multiplier
    assert Pq.shape == (9, 15) and Pq.rank() == 9
    assert all(x.q == 1 for x in Pq)
    return Pq.applyfunc(int)


def audit():
    P = pairing_matrix()
    H = hermite_normal_form(P)
    assert H.shape == (9, 9)
    image_index = abs(int(H.det()))

    S = smith_normal_form(P, domain=ZZ)
    invariants = [abs(int(S[i, i])) for i in range(9)]
    assert all(d > 0 for d in invariants)
    assert all(invariants[i + 1] % invariants[i] == 0 for i in range(8))

    cokernel_order = prod(invariants)
    assert cokernel_order == image_index
    factorization = factorint(cokernel_order)

    primary = {}
    for prime in sorted(factorization):
        powers = [prime ** e for d in invariants
                  if (e := factorint(d).get(prime, 0)) > 0]
        primary[prime] = powers
        assert prod(powers) == prime ** factorization[prime]

    expected = [1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]
    assert invariants == expected
    assert factorization == {2: 13, 3: 13, 5: 12, 7: 8, 13: 7}

    nontrivial = [d for d in invariants if d > 1]
    group = " + ".join(f"Z/{d}Z" for d in nontrivial)
    print("T342 EXACT PAIRING COKERNEL / DISCRIMINANT AUDIT")
    print(f"pairing_matrix_shape={P.shape}; rank={P.rank()}")
    print(f"smith_invariant_factors={invariants}")
    print(f"cokernel_group={group}")
    print(f"cokernel_order={cokernel_order}")
    print(f"cokernel_order_prime_factorization={factorization}")
    print(f"prime_primary_elementary_divisors={primary}")
    print(f"image_index_in_dual_lattice={image_index}")
    print("image_saturation_in_dual_lattice=Z^9")
    print("original_pairing_surjective_over_Z=False")
    print("unimodular_basis_change_can_remove_obstruction=False")
    print("integral_perfect_pairing=False")
    print("STATUS: exact Smith/Hermite arithmetic; finite cokernel classified")
    print("BOUNDARY: no canonical rescaling or full integral symplectic splitting inferred")
    print("PASS")


if __name__ == "__main__":
    audit()
