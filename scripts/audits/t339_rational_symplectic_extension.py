#!/usr/bin/env python3
"""T339: exact rational symplectic extension of the T336 marked carrier.

The calculation is performed in a normalized rational symplectic basis
adapted to the T336 pair (e,f). It extends each Hesse matrix by identity
on the symplectic orthogonal complement. It does NOT assert that this
normalized basis is unimodular in the original T326 ambient lattice.
"""
from fractions import Fraction as Q

N = 9
I2 = ((1, 0), (0, 1))
J2 = ((0, 1), (-1, 0))
HESSE = {
    "M1": ((1, 0), (-3, 1)),
    "M2": ((1, 3), (0, 1)),
    "M3": ((-2, 3), (-3, 4)),
    "M4": ((4, 3), (-3, -2)),
}
ORDER = ("M1", "M3", "M2", "M4")


def zeros(n):
    return [[Q(0) for _ in range(n)] for _ in range(n)]


def eye(n):
    a = zeros(n)
    for i in range(n):
        a[i][i] = Q(1)
    return a


def transpose(a):
    return [list(row) for row in zip(*a)]


def mmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def msub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def block_symplectic_form():
    # Coordinates are (x_1,...,x_9, alpha_1,...,alpha_9).
    w = zeros(2 * N)
    for i in range(N):
        w[i][N + i] = Q(1)
        w[N + i][i] = Q(-1)
    return w


def extend_to_18(m):
    # The marked hyperbolic plane is span(x_1, alpha_1).
    # All other eight hyperbolic coordinate pairs are fixed pointwise.
    e = eye(2 * N)
    indices = (0, N)
    for i in indices:
        for j in indices:
            e[i][j] = Q(0)
    for i in range(2):
        for j in range(2):
            e[indices[i]][indices[j]] = Q(m[i][j])
    return e


def audit():
    omega = block_symplectic_form()
    extended = {name: extend_to_18(m) for name, m in HESSE.items()}
    checks = {}
    for name, e in extended.items():
        checks[name] = (
            mmul(mmul(transpose(e), omega), e) == omega
            and all(x.denominator == 1 for row in e for x in row)
        )
    assert all(checks.values())

    # Restriction to H is the original Hesse matrix; the complement is fixed.
    restrictions = {}
    complement_fixed = {}
    for name, e in extended.items():
        restrictions[name] = [[int(e[i][j]) for j in (0, N)]
                              for i in (0, N)]
        complement_fixed[name] = all(
            e[i][j] == (1 if i == j else 0)
            for i in range(2 * N) for j in range(2 * N)
            if (i, j) != (0, 0) and (i, j) not in
            {(0, N), (N, 0), (N, N)}
            and (i == j or (i, j) not in {(0, N), (N, 0)})
        )
    assert all(restrictions[k] == [list(row) for row in HESSE[k]]
               for k in HESSE)
    assert all(complement_fixed.values())

    product = eye(2 * N)
    for name in ORDER:
        product = mmul(product, extended[name])
    assert product == eye(2 * N)

    # Orthogonal projection in the adapted splitting:
    # v=(x,alpha) -> (x_1,alpha_1) on H, with remaining coordinates H^perp.
    assert omega[0][N] == 1 and omega[N][0] == -1
    h_indices = (0, N)
    complement_indices = tuple(i for i in range(2 * N) if i not in h_indices)
    assert all(omega[i][h] == 0 for i in complement_indices for h in h_indices)
    assert all(omega[i][j] == 0 for i in h_indices for j in complement_indices)
    assert all(omega[i][N + i] == 1 and omega[N + i][i] == -1
               for i in range(1, N))
    return {
        "ambient_rational_dimension": 18,
        "marked_carrier_dimension": 2,
        "symplectic_complement_dimension": 16,
        "ambient_form": "standard nondegenerate alternating form on Q^9 + Q^9",
        "extension_rule": "Hesse on span(e,f); identity on H_perp",
        "symplectic_extension_checks": checks,
        "restrictions_to_marked_carrier": restrictions,
        "complement_fixed_pointwise": complement_fixed,
        "ordered_product_M1_M3_M2_M4_is_identity": True,
        "normalized_basis_extension_integral": True,
        "integrality_in_original_T326_ambient_lattice": "OPEN",
        "natural_action_from_face_ring_or_triangulation": "OPEN",
        "classification": "EXACT_RATIONAL_SYMPLECTIC_EXTENSION_RELATIVE_TO_MARKING",
    }


if __name__ == "__main__":
    print(audit())
    print("PASS")
