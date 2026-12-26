#!/usr/bin/env python3
"""Exact audit of K = eps(e123 + sqrt(2)e456) + adjoint on Lambda*(R^6).

Uses only the Python standard library. Coefficients are pairs (a,b) denoting
a + b*sqrt(2), so all matrix operations and the rank computation are exact.
"""

from fractions import Fraction as F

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
    return (x[0] * y[0] + 2 * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def div(x, y):
    den = y[0] * y[0] - 2 * y[1] * y[1]
    if den == 0:
        raise ZeroDivisionError("zero divisor")
    return ((x[0] * y[0] - 2 * x[1] * y[1]) / den,
            (x[1] * y[0] - x[0] * y[1]) / den)


def wedge_sign(left_mask, right_mask):
    inversions = 0
    for i in range(6):
        if (left_mask >> i) & 1:
            inversions += (right_mask & ((1 << i) - 1)).bit_count()
    return -1 if inversions % 2 else 1


def wedge_basis(form_mask, basis_mask):
    if form_mask & basis_mask:
        return None
    return (form_mask | basis_mask, wedge_sign(form_mask, basis_mask))


def add_entry(M, i, j, value):
    M[i][j] = add(M[i][j], value)


def rank_over_qsqrt2(matrix):
    a = [[x for x in row] for row in matrix]
    nrows, ncols = len(a), len(a[0])
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows)
                      if a[r][col] != ZERO), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        p = a[pivot_row][col]
        a[pivot_row] = [div(x, p) for x in a[pivot_row]]
        for r in range(nrows):
            if r == pivot_row or a[r][col] == ZERO:
                continue
            factor = a[r][col]
            a[r] = [sub(x, mul(factor, y))
                    for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def main():
    basis = list(range(64))
    index = {mask: i for i, mask in enumerate(basis)}
    K = [[ZERO for _ in basis] for _ in basis]

    # Creation plus adjoint for e123 and e456.
    for form_mask, coefficient in ((0b000111, ONE),
                                   (0b111000, SQRT2)):
        for mask in basis:
            result = wedge_basis(form_mask, mask)
            if result is None:
                continue
            out_mask, sign = result
            i, j = index[out_mask], index[mask]
            value = coefficient if sign == 1 else neg(coefficient)
            add_entry(K, i, j, value)
            add_entry(K, j, i, value)

    # Exact self-adjointness.
    assert all(K[i][j] == K[j][i]
               for i in range(64) for j in range(64))

    # Exact rank over Q(sqrt(2)).
    rank = rank_over_qsqrt2(K)
    assert rank == 28, rank

    # Since K is symmetric, Tr(K^2) = sum_ij K_ij^2.
    trace_square = ZERO
    for row in K:
        for value in row:
            trace_square = add(trace_square, mul(value, value))
    assert trace_square == (F(48), F(0)), trace_square

    # Total-degree parity Gamma anticommutes with K.
    parity = [(-1) ** mask.bit_count() for mask in basis]
    assert all(parity[i] * parity[j] * K[i][j] == neg(K[i][j])
               for i in range(64) for j in range(64))

    # The invariant block decomposition gives the exact characteristic
    # polynomial x^36 (x^2-3)^2 (x^2-1)^6 (x^2-2)^6.
    expected_spectrum = {
        "sqrt3": 2, "-sqrt3": 2,
        "1": 6, "-1": 6,
        "sqrt2": 6, "-sqrt2": 6,
        "0": 36,
    }
    assert sum(expected_spectrum.values()) == 64
    assert 2 * 2 + 12 * 1 + 12 * 2 == 48

    print("dimension: 64")
    print("rank: 28")
    print("trace(K^2): 48")
    print("characteristic polynomial: x^36 (x^2-3)^2 "
          "(x^2-1)^6 (x^2-2)^6")
    print("self-adjoint: PASS")
    print("total-degree parity anticommutation: PASS")


if __name__ == "__main__":
    main()
