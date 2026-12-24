#!/usr/bin/env python3
"""Exact audit of the 64-state Singer lift and its auxiliary VPF channels.

Uses only Python's standard library and integer arithmetic. It checks the
state permutation, its order, the seven nonzero A-fibres, and the induced
Fano/cycle intertwining identities. It deliberately does NOT claim that
Singer preserves the Hamming graph, cubical cells, or Hodge Laplacians.
"""

from __future__ import annotations

N = 64
POINTS = 7


def mat_vec_mod2(matrix: tuple[tuple[int, ...], ...], vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(a * b for a, b in zip(row, vector)) % 2 for row in matrix)


# Multiplication by alpha in F_8 = F_2[alpha]/(alpha^3 + alpha + 1),
# in the polynomial basis (1, alpha, alpha^2).
S = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)


def apply_s(x: tuple[int, int, int]) -> tuple[int, int, int]:
    return mat_vec_mod2(S, x)  # type: ignore[return-value]


def encode(u: tuple[int, int, int], v: tuple[int, int, int]) -> int:
    bits = u + v
    return sum(bit << i for i, bit in enumerate(bits))


def decode(state: int) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    bits = tuple((state >> i) & 1 for i in range(6))
    return bits[:3], bits[3:]


def tau(state: int) -> int:
    u, v = decode(state)
    return encode(apply_s(u), apply_s(v))


def weight(x: tuple[int, ...]) -> int:
    return sum(x)


def main() -> None:
    # Nonzero field elements alpha^k, represented in the fixed basis.
    powers = []
    x = (1, 0, 0)
    for _ in range(POINTS):
        powers.append(x)
        x = apply_s(x)
    assert x == (1, 0, 0)
    assert len(set(powers)) == POINTS
    point_index = {p: i for i, p in enumerate(powers)}

    # The seven Fano lines are L_k = {alpha^k, alpha^(k+1), alpha^(k+3)}.
    incidence = [[0] * POINTS for _ in range(POINTS)]
    for k in range(POINTS):
        for j in (k, (k + 1) % POINTS, (k + 3) % POINTS):
            incidence[point_index[powers[j]]][k] = 1

    # R e_j = e_(j+1), and the same shift acts on cycle edges.
    def shift_vector(vector: list[int]) -> list[int]:
        out = [0] * POINTS
        for j, value in enumerate(vector):
            out[(j + 1) % POINTS] = value
        return out

    # State permutation and exact order seven.
    permutation = [tau(s) for s in range(N)]
    assert sorted(permutation) == list(range(N))
    current = list(range(N))
    for _ in range(7):
        current = [tau(s) for s in current]
    assert current == list(range(N))

    # A(u,v)=u+v has one zero fibre and seven nonzero fibres, each of size 8.
    fibres = [[s for s in range(N)
               if tuple(a ^ b for a, b in zip(*decode(s))) == p]
              for p in powers]
    assert [len(fibre) for fibre in fibres] == [8] * POINTS
    assert sum(1 for s in range(N)
               if tuple(a ^ b for a, b in zip(*decode(s))) == (0, 0, 0)) == 8

    # P^T U_0 = R P^T, where (U_0 f)(x)=f(tau^{-1}x).
    # Test on all 64 coordinate basis functions, exactly.
    inverse = [0] * N
    for source, target in enumerate(permutation):
        inverse[target] = source
    for basis_state in range(N):
        f = [int(s == basis_state) for s in range(N)]
        u0f = [f[inverse[s]] for s in range(N)]
        lhs = [sum(u0f[s] for s in fibre) for fibre in fibres]
        rhs = shift_vector([sum(f[s] for s in fibre) for fibre in fibres])
        assert lhs == rhs

    # M R = R M, checked on all seven standard basis vectors.
    for j in range(POINTS):
        column = [incidence[i][j] for i in range(POINTS)]
        lhs = shift_vector(column)
        shifted_basis_column = (j + 1) % POINTS
        rhs = [incidence[i][shifted_basis_column] for i in range(POINTS)]
        assert lhs == rhs

    # Oriented cycle coboundary B_7 f has entries f_(k+1)-f_k.
    def b7(vector: list[int]) -> list[int]:
        return [vector[(k + 1) % POINTS] - vector[k]
                for k in range(POINTS)]

    for basis_index in range(POINTS):
        basis = [int(i == basis_index) for i in range(POINTS)]
        assert b7(shift_vector(basis)) == shift_vector(b7(basis))

    # Singer is not a Hamming-graph automorphism: e_(alpha^2) has weight 1,
    # while S(e_(alpha^2))=(1,1,0) has weight 2.
    witness = (0, 0, 1)
    assert weight(witness) == 1
    assert weight(apply_s(witness)) == 2

    print("PASS: multiplication-by-alpha matrix has order 7 on F_8^*")
    print("PASS: tau is a permutation of all 64 states and tau^7 = I")
    print("PASS: A(u,v)=u+v has seven nonzero fibres of size 8")
    print("PASS: P^T U_0 = R P^T on all 64 coordinate basis functions")
    print("PASS: Fano incidence is Singer-equivariant (M R = R M)")
    print("PASS: B_7 R = R_E B_7 for the oriented 7-cycle")
    print("WITNESS: Hamming weight 1 is sent to Hamming weight 2")
    print("LIMIT: no natural cubical-cell action or Hodge-isometry is asserted")


if __name__ == "__main__":
    main()
