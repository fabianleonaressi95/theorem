#!/usr/bin/env python3
"""Exact audit of the cyclic, curved rank-7 transport on the B7 bipyramid.

Convention:
  - oriented triangles: (A_+, e_i, e_{i+1}) and (A_-, e_i, e_{i+1});
  - edge cochain on u->v takes values in the fibre at v;
  - (D0 x)_{uv} = x_v - T_uv x_u;
  - (D1 y)_{abc} = T_bc y_ab + y_bc - y_ac.

All matrix entries are integers. Ranks are computed over Q exactly.
This is a cellular covariant coboundary pair, not a cochain complex when
the triangular holonomy is nontrivial.
"""
from fractions import Fraction
from math import isqrt

N = 7
R = range(N)
FIBRE_DIM = 7
I = [[int(i == j) for j in R] for i in R]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def block_add(target, row0, col0, block, scale=1):
    for i in range(len(block)):
        for j in range(len(block[i])):
            target[row0 + i][col0 + j] += scale * block[i][j]


def zero_matrix(m, n):
    return [[0] * n for _ in range(m)]


def rank_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [a[r][c] - q * a[rank][c] for c in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def make_cycle_shift():
    p = zero_matrix(N, N)
    for i in R:
        p[(i + 1) % N][i] = 1  # P e_i = e_(i+1)
    return p


def build_covariant_matrices():
    p = make_cycle_shift()
    # Vertex blocks: A+, A-, e_0,...,e_6.
    vertex_block = {"plus": 0, "minus": 1}
    def equator_vertex(i):
        return 2 + (i % N)

    # Edge blocks: seven plus spokes, seven minus spokes, seven equator edges.
    def plus_edge(i):
        return i % N
    def minus_edge(i):
        return N + (i % N)
    def equator_edge(i):
        return 2 * N + (i % N)

    d0 = zero_matrix(3 * N * FIBRE_DIM, 9 * FIBRE_DIM)
    for i in R:
        # A+ -> e_i and A- -> e_i have identity transport.
        row = plus_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, I)
        block_add(d0, row, vertex_block["plus"] * FIBRE_DIM, I, -1)

        row = minus_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, I)
        block_add(d0, row, vertex_block["minus"] * FIBRE_DIM, I, -1)

        # e_i -> e_(i+1) has transport P.
        row = equator_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex((i + 1) % N) * FIBRE_DIM, I)
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, p, -1)

    # Face blocks: seven plus triangles followed by seven minus triangles.
    d1 = zero_matrix(2 * N * FIBRE_DIM, 3 * N * FIBRE_DIM)
    for side in range(2):
        for i in R:
            face = (side * N + i) * FIBRE_DIM
            spoke_ab = (plus_edge(i) if side == 0 else minus_edge(i)) * FIBRE_DIM
            equator_bc = equator_edge(i) * FIBRE_DIM
            spoke_ac = (plus_edge((i + 1) % N) if side == 0
                        else minus_edge((i + 1) % N)) * FIBRE_DIM
            # D1 y = T_bc y_ab + y_bc - y_ac, with T_bc=P.
            block_add(d1, face, spoke_ab, p)
            block_add(d1, face, equator_bc, I)
            block_add(d1, face, spoke_ac, I, -1)
    return p, d0, d1


def frobenius_squared(a):
    return sum(x * x for row in a for x in row)


def main():
    p, d0, d1 = build_covariant_matrices()
    d1d0 = mm(d1, d0)

    # Every triangular holonomy is P; the based curvature defect is I-P.
    defect = [[I[i][j] - p[i][j] for j in R] for i in R]
    for side in range(2):
        for i in R:
            face_row = (side * N + i) * FIBRE_DIM
            apex_col = side * FIBRE_DIM
            expected = zero_matrix(FIBRE_DIM, 9 * FIBRE_DIM)
            block_add(expected, 0, apex_col, defect)
            assert d1d0[face_row:face_row + FIBRE_DIM] == expected, (
                f"curvature defect mismatch on side={side}, face={i}"
            )

    p7 = I
    for _ in R:
        p7 = mm(p, p7)
    assert p7 == I, "P^7 != I"
    assert rank_q(defect) == 6, "rank(I-P) != 6"

    r0 = rank_q(d0)
    r1 = rank_q(d1)
    rcomp = rank_q(d1d0)
    norm_sq = frobenius_squared(d1d0)
    norm = isqrt(norm_sq)
    assert norm * norm == norm_sq, "Frobenius norm is not integral"
    assert (r0, r1, rcomp) == (62, 91, 12), (
        f"unexpected ranks {(r0, r1, rcomp)}"
    )
    assert norm_sq == 196 and norm == 14, (
        f"unexpected Frobenius norm squared {norm_sq}"
    )

    # The parallel sections are the common fixed vectors of P: constants.
    assert r0 == 9 * FIBRE_DIM - 1
    print("PASS: transport convention and all 14 oriented triangles")
    print("PASS: P^7 = I; triangular holonomy H = P != I")
    print("PASS: each face defect is (I-P) on its apex fibre")
    print("PASS: rank(I-P) = 6")
    print("PASS: rank(D0^nabla) = 62")
    print("PASS: rank(D1^nabla) = 91")
    print("PASS: rank(D1^nabla D0^nabla) = 12")
    print("PASS: ||D1^nabla D0^nabla||_F = 14 exactly")
    print("CONCLUSION: D1^nabla D0^nabla != 0; this is not a cochain complex")


if __name__ == "__main__":
    main()
