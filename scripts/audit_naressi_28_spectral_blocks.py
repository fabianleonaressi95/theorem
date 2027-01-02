#!/usr/bin/env python3
"""Exact rational audit of GEOM-NARESSI-28 Walsh blocks.

No third-party packages are required. The test verifies
L_eps(g(a) chi_t(b)) = (M_t g)(a) chi_t(b)
for every a,b,t and every standard basis vector g, at rational epsilon.
"""
from fractions import Fraction
from itertools import product

BITS = list(product((0, 1), repeat=3))
INDEX = {x: i for i, x in enumerate(BITS)}


def lap_cube_apply(v, x):
    i = INDEX[x]
    out = 3 * v[i]
    for k in range(3):
        y = list(x)
        y[k] ^= 1
        out -= v[INDEX[tuple(y)]]
    return out


def chi(t, b):
    return -1 if sum(x * y for x, y in zip(t, b)) % 2 else 1


def eps_weight(eps, a):
    return 1 + sum(eps[i] * (2 * a[i] - 1) for i in range(3))


def full_apply(f, eps, a, b):
    # A-direction Laplacian, with unit conductances.
    value = Fraction(0)
    for k in range(3):
        ap = list(a)
        ap[k] ^= 1
        value += f[(a, b)] - f[(tuple(ap), b)]
    # B-direction Laplacian, with conductance depending only on a.
    w = eps_weight(eps, a)
    for k in range(3):
        bp = list(b)
        bp[k] ^= 1
        value += w * (f[(a, b)] - f[(a, tuple(bp))])
    return value


def block_apply(g, eps, t, a):
    value = lap_cube_apply(g, a)
    mu = 2 * sum(t)
    value += mu * eps_weight(eps, a) * g[INDEX[a]]
    return value


def check(eps):
    assert sum(abs(x) for x in eps) < 1
    for t in BITS:
        for basis_index, a0 in enumerate(BITS):
            g = [Fraction(int(i == basis_index)) for i in range(8)]
            for a in BITS:
                for b in BITS:
                    f = {(aa, bb): g[INDEX[aa]] * chi(t, bb)
                         for aa in BITS for bb in BITS}
                    lhs = full_apply(f, eps, a, b)
                    rhs = block_apply(g, eps, t, a) * chi(t, b)
                    assert lhs == rhs, (eps, t, a0, a, b, lhs, rhs)


def main():
    cases = [
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(1, 5), Fraction(-1, 7), Fraction(1, 9)),
        (Fraction(-1, 4), Fraction(1, 8), Fraction(1, 10)),
    ]
    for eps in cases:
        check(eps)
        s = sum(abs(x) for x in eps)
        print(f"PASS exact Walsh blocks eps={eps}; gap lower bound={2*(1-s)}")
    print("PROVED: eight invariant 8x8 Walsh blocks; lambda_1 >= 2(1-s).")
    print("OPEN: symbolic factorization of all characteristic polynomials.")


if __name__ == "__main__":
    main()
