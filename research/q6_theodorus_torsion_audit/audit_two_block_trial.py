#!/usr/bin/env python3
"""Exact audit of the two-block Teodorus trial torsion on Λ*(R^6).

Uses only the Python standard library.  Scalars are represented exactly as
a + b*sqrt(2), with a,b in Q (here all intermediate coefficients are integral).
This is an audit of the explicit trial H = e123 + sqrt(2)e456, not a claim
that this trial is the final Q6/Borgi–Guadagnuolo–Naressi torsion.
"""
from fractions import Fraction as F

N = 64
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
SQRT2 = (F(0), F(1))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    # (a+b√2)(c+d√2) = (ac+2bd)+(ad+bc)√2
    return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])


def inv(x):
    den = x[0]*x[0] - 2*x[1]*x[1]
    if den == 0:
        raise ZeroDivisionError
    return (x[0]/den, -x[1]/den)


def wedge_sign(form_mask, state_mask):
    # Sign in e_form ∧ e_state after sorting all basis indices increasingly.
    inversions = 0
    for i in range(6):
        if (form_mask >> i) & 1:
            inversions += (state_mask & ((1 << i) - 1)).bit_count()
    return -1 if inversions % 2 else 1


def creation_matrix(form_mask):
    M = [[ZERO for _ in range(N)] for _ in range(N)]
    for state in range(N):
        if state & form_mask:
            continue
        target = state | form_mask
        M[target][state] = (F(wedge_sign(form_mask, state)), F(0))
    return M


def transpose(M):
    return [[M[j][i] for j in range(N)] for i in range(N)]


def matrix_add(A, B):
    return [[add(A[i][j], B[i][j]) for j in range(N)] for i in range(N)]


def matrix_scale(c, A):
    return [[mul(c, A[i][j]) for j in range(N)] for i in range(N)]


def matrix_mul(A, B):
    C = [[ZERO for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for k in range(N):
            if A[i][k] == ZERO:
                continue
            for j in range(N):
                if B[k][j] != ZERO:
                    C[i][j] = add(C[i][j], mul(A[i][k], B[k][j]))
    return C


def rank_over_qsqrt2(A):
    M = [row[:] for row in A]
    pivot_row = 0
    for col in range(N):
        pivot = next((r for r in range(pivot_row, N) if M[r][col] != ZERO), None)
        if pivot is None:
            continue
        M[pivot_row], M[pivot] = M[pivot], M[pivot_row]
        p = inv(M[pivot_row][col])
        M[pivot_row] = [mul(p, x) for x in M[pivot_row]]
        for r in range(N):
            if r == pivot_row or M[r][col] == ZERO:
                continue
            q = M[r][col]
            M[r] = [sub(M[r][j], mul(q, M[pivot_row][j])) for j in range(N)]
        pivot_row += 1
        if pivot_row == N:
            break
    return pivot_row


def swap_blocks_sign(state):
    # Exterior lift of e_i ↦ e_{i+3}, e_{i+3} ↦ e_i.
    mapped = []
    for i in range(6):
        if (state >> i) & 1:
            mapped.append((i + 3) % 6)
    inversions = sum(mapped[i] > mapped[j]
                     for i in range(len(mapped)) for j in range(i + 1, len(mapped)))
    target = sum(1 << i for i in mapped)
    return target, (-1 if inversions % 2 else 1)


def conjugate_by_swap(K):
    # S K S^{-1}; S is an orthogonal signed permutation matrix.
    out = [[ZERO for _ in range(N)] for _ in range(N)]
    images = [swap_blocks_sign(s) for s in range(N)]
    for i in range(N):
        for j in range(N):
            if K[i][j] == ZERO:
                continue
            si, sgn_i = images[i]
            sj, sgn_j = images[j]
            out[si][sj] = mul((F(sgn_i*sgn_j), F(0)), K[i][j])
    return out


def main():
    e123 = (1 << 0) | (1 << 1) | (1 << 2)
    e456 = (1 << 3) | (1 << 4) | (1 << 5)
    E1 = creation_matrix(e123)
    E2 = creation_matrix(e456)
    A = matrix_add(E1, transpose(E1))
    B = matrix_add(E2, transpose(E2))
    K = matrix_add(A, matrix_scale(SQRT2, B))

    assert K == transpose(K), "K must be self-adjoint"
    K2 = matrix_mul(K, K)
    assert all(K2[i][j] == ZERO for i in range(N) for j in range(N) if i != j), \
        "K^2 should be diagonal for this disjoint-block trial"

    squares = {}
    for i in range(N):
        squares[K2[i][i]] = squares.get(K2[i][i], 0) + 1
    expected = {(F(3), F(0)): 4, (F(1), F(0)): 12,
                (F(2), F(0)): 12, ZERO: 36}
    assert squares == expected, (squares, expected)

    rank = rank_over_qsqrt2(K)
    trace_K2 = ZERO
    for i in range(N):
        trace_K2 = add(trace_K2, K2[i][i])
    assert rank == 28
    assert trace_K2 == (F(48), F(0))

    # Degree parity Γ anticommutes with every odd-degree creation+adjoint term.
    for i in range(N):
        degree_i = i.bit_count()
        for j in range(N):
            if K[i][j] != ZERO:
                degree_j = j.bit_count()
                assert (degree_i + degree_j) % 2 == 1

    # Plain exchange of the two 3-dimensional blocks is NOT the desired
    # anticommuting symmetry for unequal coefficients 1 and sqrt(2).
    SKS = conjugate_by_swap(K)
    exchange_anticommutes = all(
        add(SKS[i][j], K[i][j]) == ZERO
        for i in range(N) for j in range(N)
    )
    assert not exchange_anticommutes

    print("PASS: K is real symmetric (self-adjoint)")
    print("PASS: rank(K) = 28")
    print("PASS: multiplicities of K^2: 3:4, 2:12, 1:12, 0:36")
    print("PASS: trace(K^2) = 48")
    print("PASS: degree parity anticommutes with K")
    print("CONFIRMED: plain block exchange does NOT anticommute with K")


if __name__ == "__main__":
    main()
