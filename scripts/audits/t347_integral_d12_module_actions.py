#!/usr/bin/env python3
"""T347: integral D12-module actions and equivariant splitting audit.

Builds the T346 Artinian quotients in their actual integral quotient-lattice
bases. It certifies that all 24 induced actions are integral unimodular,
checks the pairing equivariance in those bases, and constructs the Reynolds
average of a rational right inverse. The denominator of that equivariant
section determines whether this particular canonical averaging construction
is integral; failure of integrality is not by itself a proof that no other
integral equivariant section exists.
"""
from __future__ import annotations

from math import lcm
from sympy import Matrix

from adiprasito_torus_c4_degree3_pairing import D1, D2, D3, I3, VID
from t345_equivariant_lsop_d12 import audit as lsop_audit, simplicial_automorphisms
from t346_equivariant_artin_pairing import (
    quotient_relations, quotient_map, integral_image,
    multiplication_pairing, action_on_quotient,
)


def integral_action(Q, free, monomials, p, lattice_basis):
    Tq = action_on_quotient(Q, free, monomials, p)
    Tz = lattice_basis.inv() * Tq * lattice_basis
    assert all(x.q == 1 for x in Tz), ("nonintegral induced action", Tz)
    Tz = Tz.applyfunc(int)
    assert abs(int(Tz.det())) == 1
    return Tz


def audit():
    _, C, orbit = lsop_audit()
    _, R1, R2, R3 = quotient_relations(C)
    Q1, free1 = quotient_map(R1)
    Q2, free2 = quotient_map(R2)
    Q3, free3 = quotient_map(R3)
    d1, H1 = integral_image(Q1)
    d2, H2 = integral_image(Q2)
    d3, H3 = integral_image(Q3)
    L1, L2 = H1 / d1, H2 / d2
    L3 = H3 / d3

    Bq, top, _ = multiplication_pairing(C, Q3, free1, free2)
    top_coordinate = (Q3 * Matrix([1 if m == top else 0 for m in D3]))[0]
    top_generator = L3[0, 0]
    top_multiplier = top_coordinate / top_generator
    Pq = (L1.T * Bq * L2) * top_multiplier
    assert all(x.q == 1 for x in Pq)
    P = Pq.applyfunc(int)
    assert P.shape == (9, 15) and P.rank() == 9
    assert P.hermite_normal_form().shape == (9, 9) if hasattr(P, "hermite_normal_form") else True

    _, autos = simplicial_automorphisms()
    actions = []
    top_chars = []
    for p in autos:
        T1 = integral_action(Q1, free1, D1, p, L1)
        T2 = integral_action(Q2, free2, D2, p, L2)
        T3q = action_on_quotient(Q3, free3, D3, p)
        T3 = (L3.inv() * T3q * L3)[0, 0]
        assert T3.q == 1 and abs(int(T3)) == 1
        chi = int(T3)
        assert T1.T * P * T2 == chi * P
        actions.append((T1, T2, chi))
        top_chars.append(chi)

    # A rational right inverse exists because P has full row rank.
    R0, parameters = P.gauss_jordan_solve(Matrix.eye(9))
    R0 = R0.subs({parameter: 0 for parameter in parameters})
    assert P * R0 == Matrix.eye(9)

    # For the pairing convention T1^t P T2 = chi P, the codomain
    # representation is S = chi * (T1^{-1})^t. Reynolds-average a section:
    # Rbar = |G|^{-1} sum_g T2(g) R0 S(g)^{-1}.
    Rbar = Matrix.zeros(15, 9)
    for T1, T2, chi in actions:
        S = chi * T1.inv().T
        Rbar += T2 * R0 * S.inv()
    Rbar /= len(actions)
    assert P * Rbar == Matrix.eye(9)
    equivariant = all(
        T2 * Rbar == Rbar * (chi * T1.inv().T)
        for T1, T2, chi in actions
    )
    assert equivariant

    den = 1
    for x in Rbar:
        den = lcm(den, int(x.q))
    integral_average = all(x.q == 1 for x in Rbar)

    return {
        "automorphism_group_order": len(autos),
        "integral_degree_one_lattice_denominator": d1,
        "integral_degree_two_lattice_denominator": d2,
        "integral_degree_three_lattice_denominator": d3,
        "pairing_matrix_shape": P.shape,
        "pairing_is_integral": True,
        "pairing_rank": P.rank(),
        "all_24_degree_one_actions_in_GL9Z": True,
        "all_24_degree_two_actions_in_GL15Z": True,
        "all_24_pairing_equivariance_checks": True,
        "top_character_values": sorted(set(top_chars)),
        "rational_right_inverse_exists": True,
        "reynolds_section_is_exact_right_inverse": P * Rbar == Matrix.eye(9),
        "reynolds_section_is_D12_equivariant": equivariant,
        "reynolds_section_common_denominator": den,
        "reynolds_section_is_integral": integral_average,
        "integral_equivariant_section_status": (
            "CERTIFIED_BY_REYNOLDS" if integral_average
            else "OPEN: averaged rational section is not integral; other integral sections not excluded"
        ),
        "classification": "EXACT_CERTIFICATE",
    }


def main():
    result = audit()
    print("T347 INTEGRAL D12 MODULE ACTIONS AND SPLITTING AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
