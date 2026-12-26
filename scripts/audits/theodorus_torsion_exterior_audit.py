#!/usr/bin/env python3
"""Exact audit of K = eps(e123 + sqrt(2)e456) + adjoint on Lambda*(R^6).

Uses only the Python standard library. Scalars are exact pairs (a,b) for
a+b*sqrt(2). This verifies the matrix and its square, rather than merely
asserting a precomputed characteristic-polynomial factorization.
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
    return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])


def inv(x):
    den = x[0]*x[0] - 2*x[1]*x[1]
    if den == 0:
        raise ZeroDivisionError("zero divisor")
    return (x[0]/den, -x[1]/den)


def wedge_sign(form_mask, state_mask):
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


def main():
    e123 = 0b000111
    e456 = 0b111000
    E1 = creation_matrix(e123)
    E2 = creation_matrix(e456)
    A = matrix_add(E1, transpose(E1))
    B = matrix_add(E2, transpose(E2))
    K = matrix_add(A, matrix_scale(SQRT2, B))

    assert K == transpose(K), "K is not self-adjoint"
    K2 = matrix_mul(K, K)
    assert all(K2[i][j] == ZERO for i in range(N) for j in range(N) if i != j), \
        "K^2 is not diagonal in the ordered exterior basis"

    square_multiplicities = {}
    for i in range(N):
        square_multiplicities[K2[i][i]] = square_multiplicities.get(K2[i][i], 0) + 1
    expected_squares = {
        (F(3), F(0)): 4,
        (F(2), F(0)): 12,
        (F(1), F(0)): 12,
        ZERO: 36,
    }
    assert square_multiplicities == expected_squares, square_multiplicities

    rank = rank_over_qsqrt2(K)
    trace_square = ZERO
    for i in range(N):
        trace_square = add(trace_square, K2[i][i])
    assert rank == 28, rank
    assert trace_square == (F(48), F(0)), trace_square

    # Every nonzero entry changes exterior degree by an odd number.
    for i in range(N):
        for j in range(N):
            if K[i][j] != ZERO:
                assert (i.bit_count() + j.bit_count()) % 2 == 1

    # From K^2's exact eigenspaces and degree-parity anticommutation:
    # chi_K(x) = x^36 (x^2-3)^2 (x^2-1)^6 (x^2-2)^6.
    print("dimension: 64")
    print("rank: 28")
    print("trace(K^2): 48")
    print("K^2 multiplicities: 3:4, 2:12, 1:12, 0:36")
    print("characteristic polynomial: x^36 (x^2-3)^2 (x^2-1)^6 (x^2-2)^6")
    print("self-adjoint: PASS")
    print("total-degree parity anticommutation: PASS")
    print("exact K^2 diagonal audit: PASS")


if __name__ == "__main__":
    main()
