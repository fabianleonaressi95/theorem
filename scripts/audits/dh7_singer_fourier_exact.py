#!/usr/bin/env python3
"""Exact cyclotomic audit for the period-7 DH/Singer/Fano Fourier bridge.

Uses only the Python standard library.  Elements of Z[zeta_7] are represented
by six integer coefficients in the basis 1,z,...,z^5, reduced modulo
Phi_7(z)=1+z+...+z^6.
"""

from __future__ import annotations


def trim(poly: list[int]) -> list[int]:
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def reduce_phi7(poly: list[int]) -> list[int]:
    p = list(poly)
    if not p:
        p = [0]
    while len(p) > 6:
        d = len(p) - 1
        c = p[d]
        if c:
            # z^6 = -(1+z+...+z^5), hence z^d is reduced.
            for j in range(6):
                p[d - 6 + j] -= c
        p.pop()
    p += [0] * (6 - len(p))
    return p


def add(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    p = [(a[i] if i < len(a) else 0) +
         (b[i] if i < len(b) else 0) for i in range(n)]
    return reduce_phi7(p)


def scale(c: int, a: list[int]) -> list[int]:
    return reduce_phi7([c * x for x in a])


def mul(a: list[int], b: list[int]) -> list[int]:
    p = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            p[i + j] += x * y
    return reduce_phi7(p)


def zpow(n: int) -> list[int]:
    n %= 7
    p = [0] * (n + 1)
    p[n] = 1
    return reduce_phi7(p)


def conjugate(a: list[int]) -> list[int]:
    out = [0] * 6
    for j, c in enumerate(a):
        out = add(out, scale(c, zpow(-j)))
    return out


def assert_eq(actual: list[int], expected: list[int], label: str) -> None:
    if reduce_phi7(actual) != reduce_phi7(expected):
        raise AssertionError(
            f"{label}: got {reduce_phi7(actual)}, expected {reduce_phi7(expected)}"
        )


ONE = [1, 0, 0, 0, 0, 0]
ZERO = [0, 0, 0, 0, 0, 0]

# alpha = (z + z^-1)^-1 = -1-z^3-z^4 in Q(zeta_7).
alpha = [-1, 0, 0, -1, -1, 0]
assert_eq(mul(add(zpow(1), zpow(-1)), alpha), ONE, "alpha inverse")
alpha2 = mul(alpha, alpha)
alpha3 = mul(alpha2, alpha)
minimal_poly = add(add(add(alpha3, scale(2, alpha2)), scale(-1, alpha)), scale(-1, ONE))
assert_eq(minimal_poly, ZERO, "alpha minimal polynomial")

# a_0,...,a_6 = 0,1,-1-alpha,-alpha,alpha,1+alpha,-1.
a = [
    ZERO,
    ONE,
    scale(-1, add(ONE, alpha)),
    scale(-1, alpha),
    alpha,
    add(ONE, alpha),
    scale(-1, ONE),
]

# Additive Fourier mode k=1: sum_r a_r zeta^(-r).
ahat1 = ZERO
for r, coeff in enumerate(a):
    ahat1 = add(ahat1, mul(coeff, zpow(-r)))

# Exact reduced form: 1 + 2z + 2z^2 + 2z^4, with square -7.
assert_eq(ahat1, [1, 2, 2, 0, 2, 0], "Fourier mode k=1")
assert_eq(mul(ahat1, ahat1), [-7, 0, 0, 0, 0, 0], "ahat(1)^2 = -7")

# Fano Singer symbol b_1=1+z+z^3 and its conjugate norm is 2.
b1 = add(add(ONE, zpow(1)), zpow(3))
assert_eq(mul(b1, conjugate(b1)), [2, 0, 0, 0, 0, 0], "|b_1|^2 = 2")

# Composite symbol has squared modulus 14.
composite = mul(ahat1, b1)
assert_eq(
    mul(composite, conjugate(composite)),
    [14, 0, 0, 0, 0, 0],
    "|ahat(1)b_1|^2 = 14",
)

# Oddness and zero mean of the period-7 coefficient vector.
assert_eq(add(a[1], a[6]), ZERO, "a_6=-a_1")
assert_eq(add(a[2], a[5]), ZERO, "a_5=-a_2")
assert_eq(add(a[3], a[4]), ZERO, "a_4=-a_3")
total = ZERO
for coeff in a:
    total = add(total, coeff)
assert_eq(total, ZERO, "zero mean")

print("PASS: alpha in Q(zeta_7), minimal polynomial, Fourier mode, Fano norm,")
print("      composite sqrt(14) spectral scale, oddness, and zero mean.")
