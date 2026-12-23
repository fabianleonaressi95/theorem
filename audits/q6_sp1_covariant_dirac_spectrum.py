#!/usr/bin/env python3
"""Exact active-plane spectral audit reusing the merged Q6 Sp(1) connection.

Quaternion multiplication and right-regular matrices are imported from
q6_quaternionic_sp1_connection.py; no second quaternion convention is defined.
The finite operator acts on spin(8) x active-square(4) x H-fibre(4).
The remaining four Q6 bits are an explicit spectator factor of dimension 16.
"""
import sys
from pathlib import Path

# Make the repository root importable both for direct script execution and pytest.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from audits.q6_quaternionic_sp1_connection import (
    link_quaternions,
    right_matrix,
    run_audit as parent_connection_audit,
)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def kron(a, b):
    return [[a[i][j] * b[p][q]
             for j in range(len(a[0])) for q in range(len(b[0]))]
            for i in range(len(a)) for p in range(len(b))]


def transpose(a):
    return [list(row) for row in zip(*a)]


# Gaussian integers are pairs (real, imaginary).
G0 = (0, 0)
G1 = (1, 0)
GI = (0, 1)


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def matmul_g(a, b):
    return [[
        _gaussian_sum(gmul(a[i][k], b[k][j]) for k in range(len(b)))
        for j in range(len(b[0]))
    ] for i in range(len(a))]


def _gaussian_sum(values):
    out = G0
    for value in values:
        out = gadd(out, value)
    return out


def add_g(a, b):
    return [[gadd(a[i][j], b[i][j]) for j in range(len(a[0]))]
            for i in range(len(a))]


def sub_g(a, b):
    return [[(a[i][j][0] - b[i][j][0],
              a[i][j][1] - b[i][j][1])
             for j in range(len(a[0]))] for i in range(len(a))]


def scale_g(c, a):
    return [[gmul(c, x) for x in row] for row in a]


def kron_g(a, b):
    return [[gmul(a[i][j], b[p][q])
             for j in range(len(a[0])) for q in range(len(b[0]))]
            for i in range(len(a)) for p in range(len(b))]


def adjoint_g(a):
    return [[(a[j][i][0], -a[j][i][1]) for j in range(len(a))]
            for i in range(len(a[0]))]


def zero_g(a):
    return all(x == G0 for row in a for x in row)


def trace_g(a):
    return _gaussian_sum(a[i][i] for i in range(len(a)))


def as_gaussian(a):
    return [[(x, 0) for x in row] for row in a]


def bit_flip_2(bit):
    out = [[0] * 4 for _ in range(4)]
    for source in range(4):
        out[source ^ (1 << bit)][source] = 1
    return out


def clifford_generators():
    """The same six 8x8 generators as the merged Q6 Clifford audit."""
    one = [[G1, G0], [G0, G1]]
    s1 = [[G0, G1], [G1, G0]]
    s2 = [[G0, (0, -1)], [GI, G0]]
    s3 = [[G1, G0], [G0, (-1, 0)]]
    return [
        kron_g(kron_g(s1, one), one),
        kron_g(kron_g(s2, one), one),
        kron_g(kron_g(s3, s1), one),
        kron_g(kron_g(s3, s2), one),
        kron_g(kron_g(s3, s3), s1),
        kron_g(kron_g(s3, s3), s2),
    ]


def run_audit():
    # Reuse and recheck the exact parent construction rather than redefining
    # quaternion multiplication or the right-regular representation here.
    parent = parent_connection_audit()
    assert parent["edge_links_in_Sp1"] == "PASS"
    assert parent["left_quaternionic_structure_parallel"] == "PASS"
    assert parent["plaquette_count"] == 240
    assert parent["nontrivial_plaquettes"] == 16
    assert parent["identity_plaquettes"] == 224

    qdirs = link_quaternions()
    ri = right_matrix(qdirs[0])
    rj = right_matrix(qdirs[1])
    p1, p2 = bit_flip_2(0), bit_flip_2(1)
    u1 = kron(p1, ri)
    u2 = kron(p2, rj)
    i16 = eye(16)
    minus_i16 = scale(-1, i16)

    # These are the already-audited link variables, combined with the
    # elementary translations on the active square.
    assert matmul(u1, u1) == minus_i16
    assert matmul(u2, u2) == minus_i16
    assert transpose(u1) == scale(-1, u1)
    assert transpose(u2) == scale(-1, u2)
    u12 = matmul(u1, u2)
    assert u12 == scale(-1, matmul(u2, u1))
    assert matmul(u12, u12) == minus_i16

    gammas = clifford_generators()
    i8 = [[G1 if i == j else G0 for j in range(8)] for i in range(8)]
    for r, gamma in enumerate(gammas):
        assert adjoint_g(gamma) == gamma
        for s, other in enumerate(gammas):
            anticommutator = add_g(matmul_g(gamma, other),
                                   matmul_g(other, gamma))
            target = scale_g((2, 0) if r == s else G0, i8)
            assert zero_g(sub_g(anticommutator, target))

    # D_12 = -i (gamma_1 tensor U_1 + gamma_2 tensor U_2).
    gamma1_u1 = kron_g(gammas[0], as_gaussian(u1))
    gamma2_u2 = kron_g(gammas[1], as_gaussian(u2))
    d12 = scale_g((0, -1), add_g(gamma1_u1, gamma2_u2))
    assert adjoint_g(d12) == d12

    gamma12 = matmul_g(gammas[0], gammas[1])
    k_operator = kron_g(gamma12, as_gaussian(u12))
    i128 = [[G1 if i == j else G0 for j in range(128)]
            for i in range(128)]
    assert adjoint_g(k_operator) == k_operator
    assert matmul_g(k_operator, k_operator) == i128
    assert trace_g(k_operator) == G0

    # Verify the operator identity by multiplying the actual 128x128 matrices.
    d_squared = matmul_g(d12, d12)
    factorized = sub_g(scale_g((2, 0), i128),
                       scale_g((2, 0), k_operator))
    assert d_squared == factorized

    # Inherit the six-dimensional chirality from the existing Clifford module.
    gamma_product = i8
    for gamma in gammas:
        gamma_product = matmul_g(gamma_product, gamma)
    gamma7 = scale_g(GI, gamma_product)
    assert adjoint_g(gamma7) == gamma7
    assert matmul_g(gamma7, gamma7) == i8
    for gamma in gammas[:2]:
        assert zero_g(add_g(matmul_g(gamma7, gamma),
                            matmul_g(gamma, gamma7)))
    gamma7_active = kron_g(gamma7, as_gaussian(i16))
    assert zero_g(add_g(matmul_g(gamma7_active, d12),
                        matmul_g(d12, gamma7_active)))

    # K is a Hermitian involution with trace zero: its +/-1 eigenspaces
    # both have dimension 64. D^2=2(I-K) gives 0 and 4, each 64-fold.
    # Chirality pairs the nonzero D eigenvalues +2 and -2 equally.
    active_spectrum = {"0": 64, "+2": 32, "-2": 32}
    spectator_factor = 2 ** 4
    full_spectrum = {key: value * spectator_factor
                     for key, value in active_spectrum.items()}
    assert full_spectrum == {"0": 1024, "+2": 512, "-2": 512}

    return {
        "reuses_merged_quaternionic_connection": "PASS",
        "parent_plaquettes": {"total": 240, "minus_identity": 16,
                              "identity": 224},
        "quaternionic_right_links": "PASS",
        "link_unitarity_and_antihermiticity": "PASS",
        "U1_U2_anticommutation": "PASS",
        "six_dimensional_clifford_relations": "PASS",
        "actual_D_matrix_hermiticity": "PASS",
        "actual_K_matrix_involution": "PASS",
        "actual_K_matrix_trace": 0,
        "actual_D_squared_factorization": "PASS",
        "inherited_chirality": "PASS",
        "active_dimension": 128,
        "active_spectrum": active_spectrum,
        "Q6_spectator_factor": spectator_factor,
        "full_dimension": 2048,
        "full_spectrum": full_spectrum,
        "evidence": "EXACT_CERTIFICATE",
        "scope": "two active directions; four spectator coordinates",
    }


if __name__ == "__main__":
    print(run_audit())
