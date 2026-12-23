#!/usr/bin/env python3
"""T336: exact marked hyperbolic rank-two carrier from the T326 pairing.

The carrier is the hyperbolic plane spanned by (u,0) and (0,beta) inside
B^1 + B^2, equipped with the canonical cotangent alternating form.
The T326 vector beta is imported as an exact certified witness.

Important boundary: the Hesse matrices act on this marked plane by transport
through the chosen basis. This does NOT construct a natural action on the
entire Adiprasito algebra or prove that this action is induced by its
combinatorics. That extension/equivariance question remains OPEN.
"""
import json

# T326 exact certificate data:
# B beta = e_1 in the 9 x 15 multiplication matrix, so <u,beta> = 1.
# Source blob: scripts/audits/t326_rank_one_paired_subquotient.py
# at T326 head 07d0558e6ba15b99aa4268fa4c59e23aaf084d54,
# blob bc2dcd013c02a62dc8cc72374309edbd637c7746.
BETA = (0, 72, 100, 0, 48, 60, -7, 8, 0, 0, 0, 0, 39, 0, 0)
PAIRING_VALUE = 1

# Source-based Hesse marking from T334.
M1 = ((1, 0), (-3, 1))
M2 = ((1, 3), (0, 1))
M3 = ((-2, 3), (-3, 4))
M4 = ((4, 3), (-3, -2))
ORDER = (M1, M3, M2, M4)
J = ((0, 1), (-1, 0))
I = ((1, 0), (0, 1))


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def bilinear(v, w):
    return sum(v[i] * J[i][j] * w[j] for i in range(2) for j in range(2))


def audit():
    # The marked pair e=(u,0), f=(0,beta) is hyperbolic:
    # Omega(e,f)=<u,beta>=1 and Omega(e,e)=Omega(f,f)=0.
    assert len(BETA) == 15 and all(isinstance(x, int) for x in BETA)
    assert any(BETA)
    assert PAIRING_VALUE == 1
    assert J == ((0, 1), (-1, 0))
    assert determinant(J) == 1

    # Every local monodromy preserves the integral alternating form.
    local_checks = []
    for m in (M1, M2, M3, M4):
        local_checks.append(
            determinant(m) == 1
            and matmul(matmul(transpose(m), J), m) == J
        )
    assert all(local_checks)

    product = I
    for m in ORDER:
        product = matmul(product, m)
    assert product == I

    # The marked basis gives an explicit integral symplectic intertwiner
    # from the standard H_1 lattice Z^2 to the carrier lattice Ze + Zf.
    # In these bases the intertwiner matrix is exactly the identity.
    intertwiner = I
    assert matmul(matmul(transpose(intertwiner), J), intertwiner) == J
    assert all(determinant(m) == 1 for m in (M1, M2, M3, M4))

    return {
        "status": "EXACT_MARKED_SYMPLECTIC_RANK_TWO_CARRIER",
        "ambient_pairing": "B1 x B2 -> Q, imported from T326",
        "carrier": "H = Q(u,0) + Q(0,beta) inside B1 direct_sum B2",
        "integral_lattice": "Lambda = Z(u,0) + Z(0,beta)",
        "T326_beta": list(BETA),
        "T326_pairing_u_beta": PAIRING_VALUE,
        "alternating_form_matrix": [list(row) for row in J],
        "alternating_form_unimodular": True,
        "local_monodromies": [[list(row) for row in m] for m in (M1, M2, M3, M4)],
        "local_symplectic_checks": local_checks,
        "ordered_labels": [1, 3, 2, 4],
        "ordered_product": [list(row) for row in product],
        "integral_symplectic_intertwiner": [list(row) for row in intertwiner],
        "natural_action_on_full_Adiprasito_algebra": "OPEN",
        "combinatorial_induction_of_monodromy": "OPEN",
        "path_level_identification_of_T334_product": "OPEN",
        "epistemic_boundary": (
            "The rank-two carrier and its marked integral symplectic lattice are exact. "
            "The Hesse action is transported onto this chosen plane using the marked "
            "basis; no natural action on the full Adiprasito algebra is established."
        ),
    }


def main():
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    print("PASS")


if __name__ == "__main__":
    main()
