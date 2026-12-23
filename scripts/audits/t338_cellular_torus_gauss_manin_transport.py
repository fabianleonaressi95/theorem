#!/usr/bin/env python3
"""T338: exact cellular mapping-class transport on the one-vertex torus CW complex.

This is an explicit cellular local-system model, not a derived map from the
T326 Artinian quotient.  The torus CW complex has one 0-cell, two 1-cells,
and one 2-cell; its cellular differentials vanish.  An SL(2,Z) matrix acts
on C_1=Z^2 and by its determinant on C_2=Z, giving a chain automorphism.
"""
from math import prod

I = ((1, 0), (0, 1))
J = ((0, 1), (-1, 0))
HESSE = {
    "M1": ((1, 0), (-3, 1)),
    "M2": ((1, 3), (0, 1)),
    "M3": ((-2, 3), (-3, 4)),
    "M4": ((4, 3), (-3, -2)),
}
ORDER = ("M1", "M3", "M2", "M4")


def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def mdet(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def msub(A, B):
    return tuple(tuple(A[i][j] - B[i][j] for j in range(2)) for i in range(2))


def mscale(A, c):
    return tuple(tuple(c * A[i][j] for j in range(2)) for i in range(2))


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(2)) for i in range(2))


def chain_map(M):
    """Return maps on C0, C1, C2 for the standard torus CW complex."""
    return {"C0": ((1,),), "C1": M, "C2": ((mdet(M),),)}


def preserves_intersection(M):
    return mmul(mmul(transpose(M), J), M) == J


def audit():
    assert all(mdet(M) == 1 for M in HESSE.values())
    maps = {name: chain_map(M) for name, M in HESSE.items()}
    # All cellular boundary maps are zero, so every displayed degree map
    # commutes with the differentials.  C2 acts by det(M)=1.
    assert all(f["C0"] == ((1,),) and f["C2"] == ((1,),)
               for f in maps.values())
    assert all(preserves_intersection(M) for M in HESSE.values())

    product_matrix = I
    for name in ORDER:
        product_matrix = mmul(product_matrix, HESSE[name])
    assert product_matrix == I

    nilpotent_checks = {}
    for name, M in HESSE.items():
        N = msub(M, I)
        nilpotent_checks[name] = (
            M != I and mmul(N, N) == ((0, 0), (0, 0))
        )
    assert all(nilpotent_checks.values())

    # Each M is an integral automorphism: inverse = adjugate for det=1.
    inverses = {
        name: ((M[1][1], -M[0][1]), (-M[1][0], M[0][0]))
        for name, M in HESSE.items()
    }
    assert all(mmul(M, inverses[name]) == I and
               mmul(inverses[name], M) == I
               for name, M in HESSE.items())

    return {
        "cellular_chain_ranks_C0_C1_C2": [1, 2, 1],
        "cellular_differentials": "d1=0, d2=0",
        "H1_action": {name: [list(row) for row in M]
                      for name, M in HESSE.items()},
        "all_maps_integral_chain_automorphisms": True,
        "all_maps_preserve_oriented_fundamental_class": True,
        "all_maps_preserve_intersection_form": True,
        "all_generators_nontrivial_unipotent": nilpotent_checks,
        "ordered_product_M1_M3_M2_M4": [list(row) for row in product_matrix],
        "classification": "EXACT_CELLULAR_MAPPING_CLASS_TRANSPORT_MODEL",
        "bridge_to_T326_artinian_quotient": "OPEN",
        "scope": (
            "Realizes the Hesse matrices as cellular mapping-class actions "
            "on the standard torus CW complex. It does not construct chain "
            "maps on the fixed T326 triangulation, an induced action on its "
            "l.s.o.p. quotient, or a natural Gauss-Manin connection there."
        ),
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}={value}")
    print("PASS")
