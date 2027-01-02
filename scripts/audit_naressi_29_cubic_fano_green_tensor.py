#!/usr/bin/env python3
"""Exact cubic Green-response tensor audit for GEOM-NARESSI-29."""
from fractions import Fraction as F
from itertools import product
from math import comb

VTX = list(product((0, 1), repeat=6))
IDX = {x: i for i, x in enumerate(VTX)}
SHIFT = (1, 1, 1, 0, 0, 0)


def J(x):
    return tuple(a ^ b for a, b in zip(x, SHIFT))


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def Krawtchouk(k, d):
    return sum((-1)**j * comb(d, j) * comb(6-d, k-j)
               for j in range(k+1) if j <= d and k-j <= 6-d)


gdist = [
    sum((F(Krawtchouk(k, d), 128*k) for k in range(1, 7)), F(0))
    for d in range(7)
]
G = [[gdist[dist(x, y)] for y in VTX] for x in VTX]


def matvec(A, v):
    return [sum((A[i][j] * v[j] for j in range(64)), F(0))
            for i in range(64)]


VOPS = []
for i in range(3):
    rows = [[] for _ in range(64)]
    for x in VTX:
        for axis in (3, 4, 5):
            if x[axis] == 0:
                y = list(x)
                y[axis] = 1
                y = tuple(y)
                ix, iy = IDX[x], IDX[y]
                w = F(2*x[i] - 1)
                rows[ix].extend(((ix, w), (iy, -w)))
                rows[iy].extend(((iy, w), (ix, -w)))
    VOPS.append(rows)


def apply_sparse(rows, v):
    return [sum((w*v[j] for j, w in entries), F(0))
            for entries in rows]


PAIRS = []
seen = set()
for x in VTX:
    if x not in seen:
        y = J(x)
        seen.update((x, y))
        p = x if sum(x[:3]) % 2 == 0 else y
        q = J(p)
        assert sum(p[:3]) % 2 == 0
        PAIRS.append((p, q))
assert len(PAIRS) == 32


def tensor_for_pair(p, q):
    rp = [F(int(x == p) + int(x == q)) - F(1, 32) for x in VTX]
    rm = [F(int(x == p) - int(x == q)) for x in VTX]
    grm = matvec(G, rm)
    tensor = {}
    for i, j, k in product(range(3), repeat=3):
        v = apply_sparse(VOPS[k], grm)
        v = matvec(G, v)
        v = apply_sparse(VOPS[j], v)
        v = matvec(G, v)
        v = apply_sparse(VOPS[i], v)
        v = matvec(G, v)
        tensor[i, j, k] = -sum(
            (rp[n] * v[n] for n in range(64)), F(0)
        )
    return tensor


def polynomial_coefficients(T):
    out = {}
    for i, j, k in product(range(3), repeat=3):
        alpha = tuple(sum(r == q for r in (i, j, k)) for q in range(3))
        out[alpha] = out.get(alpha, F(0)) + T[i, j, k]
    return out


def main():
    reference = None
    for p, q in PAIRS:
        T = tensor_for_pair(p, q)
        s = tuple(1 if bit == 0 else -1 for bit in p[:3])
        if p[:3] == (0, 0, 0):
            reference = T
        if reference is not None:
            for i, j, k in product(range(3), repeat=3):
                assert T[i, j, k] == reference[i, j, k] * s[i] * s[j] * s[k]
        coeffs = polynomial_coefficients(T)
        expected = {}
        for i in range(3):
            alpha = tuple(3 if r == i else 0 for r in range(3))
            expected[alpha] = F(47, 640) * s[i]
        for i in range(3):
            for j in range(3):
                if i != j:
                    alpha = tuple(2 if r == i else (1 if r == j else 0)
                                  for r in range(3))
                    expected[alpha] = F(147, 800) * s[i]**2 * s[j]
        expected[(1, 1, 1)] = F(3, 10) * s[0]*s[1]*s[2]
        assert coeffs == expected, (p, coeffs, expected)

    print("PASS: exact rational cubic tensor computed for all 32 J-pairs.")
    print("PASS: tensor is independent of the B-triple coordinates.")
    print("PASS: all pair tensors are obtained by eta_i=(-1)^p_i epsilon_i.")
    print("PASS: cubic polynomial is S3-invariant in eta.")
    print("C3 = (47/640) sum_i eta_i^3 + (147/800) sum_{i!=j} eta_i^2 eta_j + (3/10) eta_0 eta_1 eta_2.")
    print("STATUS: EXACT_CERTIFICATE for the cubic coefficient;")
    print("OPEN: convergence/radius of the full perturbation series.")


if __name__ == "__main__":
    main()
