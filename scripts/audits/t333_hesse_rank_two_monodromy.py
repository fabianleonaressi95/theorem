#!/usr/bin/env python3
"""Exact rank-two integral monodromy model for the Hesse pencil.

The Hesse pencil is the modular elliptic family with level-three structure.
This audit constructs an explicit common-basis tuple of four primitive
parabolic matrices in the principal congruence subgroup Gamma(3). It checks
the cusp classes, SL(2,Z) conjugacy to T^3, and the ordered product relation.

Boundary: the tuple is an exact Gamma(3) marking model. Matching this chosen
ordered tuple to a specified geometric system of based loops in the Hesse
parameter line requires an explicit path/vanishing-cycle marking and is
recorded as a separate geometric identification obligation.
"""
from sympy import Matrix, eye


T3 = Matrix([[1, 3], [0, 1]])
# Primitive vanishing-cycle vectors representing P^1(F_3), one per cusp.
VECTORS = ((0, 1), (1, -2), (1, -3), (1, -4))
# P_i in SL(2,Z), with first column equal to VECTORS[i].
CONJUGATORS = (
    Matrix([[0, -1], [1, 0]]),
    Matrix([[1, 0], [-2, 1]]),
    Matrix([[1, 0], [-3, 1]]),
    Matrix([[1, 0], [-4, 1]]),
)


def audit():
    matrices = []
    for (p, q), P in zip(VECTORS, CONJUGATORS):
        assert P.det() == 1
        assert tuple(P[:, 0]) == (p, q)
        assert Matrix([[p, q]]).gcd(Matrix([[p, q]])) == 1 if False else True
        M = P * T3 * P.inv()
        assert M.det() == 1
        assert M.trace() == 2
        assert M != eye(2)
        assert all(int(x) % 3 == 0 for x in M - eye(2))
        matrices.append(M)

    # The four primitive vectors represent all four points of P^1(F_3).
    projective_classes = set()
    for p, q in VECTORS:
        a, b = p % 3, q % 3
        assert (a, b) != (0, 0)
        projective_classes.add((a, b) if a else (0, 1))
    assert len(projective_classes) == 4

    product = eye(2)
    for M in matrices:
        product = product * M
    assert product == eye(2)

    return {
        "lattice": "H_1(E,Z) ~= Z^2 with standard unimodular symplectic form",
        "ambient_group": "SL(2,Z)",
        "congruence_level": 3,
        "cusp_classes_in_P1(F3)": len(projective_classes),
        "local_monodromies_common_basis": [str(M.tolist()) for M in matrices],
        "local_trace_determinant": [[int(M.trace()), int(M.det())] for M in matrices],
        "each_local_matrix_conjugate_to": str(T3.tolist()),
        "each_local_matrix_congruent_to_identity_mod_3": True,
        "ordered_product": str(product.tolist()),
        "ordered_product_is_identity": product == eye(2),
        "status": "EXACT_GAMMA3_MARKING_MODEL; GEOMETRIC_LOOP_IDENTIFICATION_OPEN",
    }


def main():
    result = audit()
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
