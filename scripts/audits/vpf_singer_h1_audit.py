#!/usr/bin/env python3
"""Exact, dependency-free audit of the 7-cycle Singer representation on H^1_VPF.

This checks the finite 7x7 incidence/shift matrices, the induced 6x6
quotient representation, and the 13x13 block representation using integers.
It does not check the 64-state cochain maps or the cubical Hodge metric.
"""

from __future__ import annotations


def zeros(n: int, m: int) -> list[list[int]]:
    return [[0 for _ in range(m)] for _ in range(n)]


def identity(n: int) -> list[list[int]]:
    out = zeros(n, n)
    for i in range(n):
        out[i][i] = 1
    return out


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def matadd(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c: int, a: list[list[int]]) -> list[list[int]]:
    return [[c * x for x in row] for row in a]


def matpow(a: list[list[int]], exponent: int) -> list[list[int]]:
    out = identity(len(a))
    base = a
    while exponent:
        if exponent & 1:
            out = matmul(out, base)
        base = matmul(base, base)
        exponent //= 2
    return out


def trace(a: list[list[int]]) -> int:
    return sum(a[i][i] for i in range(len(a)))


def characteristic_polynomial_descending(a: list[list[int]]) -> list[int]:
    """Faddeev-LeVerrier; returns coefficients from t^n down to t^0."""
    n = len(a)
    b = identity(n)
    coefficients = [1]
    for k in range(1, n + 1):
        ab = matmul(a, b)
        numerator = -trace(ab)
        assert numerator % k == 0, "non-integral characteristic coefficient"
        coefficient = numerator // k
        coefficients.append(coefficient)
        b = matadd(ab, scale(coefficient, identity(n)))
    return coefficients


def main() -> None:
    # R e_j = e_(j+1 mod 7), with column-vector convention.
    r = zeros(7, 7)
    for j in range(7):
        r[(j + 1) % 7][j] = 1

    # M has point rows and line columns; L_j = {j, j+1, j+3}.
    m = zeros(7, 7)
    for j in range(7):
        for i in (j, (j + 1) % 7, (j + 3) % 7):
            m[i][j] = 1

    # Quotient basis F_i = [e_i - e_7], i=1,...,6.
    # Columns are coordinates of R(F_i) in this basis.
    r_f = [[-1 for _ in range(6)]]
    r_f.extend([
        [1 if j == i - 1 else 0 for j in range(6)]
        for i in range(1, 6)
    ])

    t_h1 = zeros(13, 13)
    for i in range(6):
        for j in range(6):
            t_h1[i][j] = r_f[i][j]
    for i in range(7):
        for j in range(7):
            t_h1[6 + i][6 + j] = r[i][j]

    assert matpow(r, 7) == identity(7)
    assert matmul(m, r) == matmul(r, m)
    assert matpow(r_f, 7) == identity(6)
    assert matpow(t_h1, 7) == identity(13)

    expected_charpoly = [1, 1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1, -1]
    assert characteristic_polynomial_descending(t_h1) == expected_charpoly
    assert [trace(matpow(t_h1, k)) for k in range(1, 7)] == [-1] * 6

    print("PASS: R^7 = I_7")
    print("PASS: M R = R M")
    print("PASS: R_F^7 = I_6")
    print("PASS: T_H1^7 = I_13")
    print("PASS: characteristic polynomial = (t-1) Phi_7(t)^2")
    print("PASS: trace(T_H1^k) = -1 for k=1,...,6")
    print("LIMIT: no 64-state cubical cochain or Hodge-isometry test is performed")


if __name__ == "__main__":
    main()
