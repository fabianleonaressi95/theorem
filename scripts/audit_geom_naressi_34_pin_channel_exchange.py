#!/usr/bin/env python3
"""Exact matrix audit for GEOM-NARESSI-34.

Requires SymPy. The six Hermitian Majorana generators use the fixed
three-mode Jordan-Wigner convention with tensor factor 0 leftmost.
"""
import json
import sympy as sp

I = sp.I
I2 = sp.eye(2)
Z = sp.diag(1, -1)
ANN = sp.Matrix([[0, 1], [0, 0]])


def kron_all(items):
    out = sp.Matrix([[1]])
    for item in items:
        out = sp.kronecker_product(out, item)
    return out


def build_majoranas():
    annihilators = []
    for a in range(3):
        factors = [Z if j < a else (ANN if j == a else I2)
                   for j in range(3)]
        annihilators.append(kron_all(factors))
    creators = [c.conjugate().T for c in annihilators]
    gamma = []
    for a in range(3):
        gamma.extend([
            annihilators[a] + creators[a],
            -I * (annihilators[a] - creators[a]),
        ])
    return gamma


def is_zero(matrix):
    return matrix.applyfunc(sp.simplify) == sp.zeros(matrix.rows, matrix.cols)


def audit():
    gamma = build_majoranas()
    identity = sp.eye(8)

    # Full Hermitian Clifford relations.
    clifford_checks = 0
    for a in range(6):
        for b in range(6):
            target = 2 * identity if a == b else sp.zeros(8)
            assert is_zero(gamma[a] * gamma[b] + gamma[b] * gamma[a] - target)
            clifford_checks += 1

    # v_j and w_j are orthonormal Clifford bases of the +/- eigenspaces.
    v = [(gamma[j] + gamma[j + 3]) / sp.sqrt(2) for j in range(3)]
    w = [(gamma[j] - gamma[j + 3]) / sp.sqrt(2) for j in range(3)]

    # p implements O under ordinary conjugation.
    p = sp.simplify(v[0] * v[1] * v[2])
    S = sp.simplify(I * p)
    Sinv = S.conjugate().T
    assert is_zero(p * p + identity)
    assert is_zero(S * S - identity)
    assert is_zero(S.conjugate().T - S)

    for j in range(3):
        assert is_zero(p * v[j] * (-p) - v[j])  # p^{-1}=-p
        assert is_zero(p * w[j] * (-p) + w[j])
        assert is_zero(S * gamma[j] * Sinv - gamma[j + 3])
        assert is_zero(S * gamma[j + 3] * Sinv - gamma[j])

    # q is the standard Pin lift under twisted adjoint:
    # alpha(q)=-q, so alpha(q) x q^{-1}=-q x (-q) = q x q.
    q = sp.simplify(w[0] * w[1] * w[2])
    assert is_zero(q * q + identity)
    for j in range(3):
        assert is_zero((-q) * gamma[j] * (-q) - gamma[j + 3])
        assert is_zero((-q) * gamma[j + 3] * (-q) - gamma[j])

    # Fermion parity is (-1)^N = Z tensor Z tensor Z.
    parity = sp.kronecker_product(Z, sp.kronecker_product(Z, Z))
    assert is_zero(parity * parity - identity)
    assert is_zero(S * parity * Sinv + parity)

    # The induced real vector transformation is three transpositions.
    exchange_matrix = sp.zeros(6)
    for j in range(3):
        exchange_matrix[j, j + 3] = 1
        exchange_matrix[j + 3, j] = 1
    assert exchange_matrix * exchange_matrix == sp.eye(6)
    assert exchange_matrix.det() == -1

    return {
        "status": "EXACT_CERTIFICATE",
        "clifford_anticommutator_checks": clifford_checks,
        "exchange_square": "I6",
        "exchange_determinant": -1,
        "standard_pin_lift": "q=w1*w2*w3 under twisted adjoint",
        "standard_pin_lift_square": "-I8",
        "ordinary_adjoint_implementer": "p=v1*v2*v3",
        "ordinary_implementer_square": "-I8",
        "normalized_operator": "S=i*p",
        "S_hermitian": True,
        "S_square": "I8",
        "all_six_generator_exchange_identities": True,
        "fermion_parity": "Z tensor Z tensor Z",
        "S_parity_conjugation": "S P_f S^{-1} = -P_f",
        "fixed_parity_sector_preserved": False,
        "spin6_implementer_exists": False,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
