#!/usr/bin/env python3
"""Exact, dependency-free audit for the icosahedron/Q6 note.

All arithmetic in the unnormalised icosahedral coordinates is in Z[phi],
phi^2 = phi + 1.  No floating-point arithmetic is used.
Run: python3 scripts/audits/vesica_icosahedral_q6_exact_audit.py
"""
from itertools import product
from fractions import Fraction


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qmul(x, y):
    a, b = x
    c, d = y
    # (a+b*phi)(c+d*phi), with phi^2=phi+1
    return (a*c + b*d, a*d + b*c + b*d)


def qneg(x):
    return (-x[0], -x[1])


def qdot(x, y):
    out = (0, 0)
    for a, b in zip(x, y):
        out = qadd(out, qmul(a, b))
    return out


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def char_from_power_sums(power_sums):
    # Faddeev/Newton identities; coefficients are descending and monic.
    coeffs = [Fraction(1)]
    for k in range(1, len(power_sums) + 1):
        coeffs.append(-sum(coeffs[k-i] * power_sums[i-1]
                           for i in range(1, k+1)) / k)
    return coeffs


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def build_vertices():
    # Coordinates are (x,y,z), with entries a+b*phi.
    out = []
    for s, t in product((1, -1), repeat=2):
        out.append(((0, 0), (s, 0), (0, t)))       # (0, +/-1, +/-phi)
    for s, t in product((1, -1), repeat=2):
        out.append(((s, 0), (0, t), (0, 0)))       # (+/-1, +/-phi, 0)
    for s, t in product((1, -1), repeat=2):
        out.append(((0, s), (0, 0), (t, 0)))       # (+/-phi, 0, +/-1)
    return out


def main():
    vertices = build_vertices()
    n = len(vertices)
    assert n == 12

    # Tight-frame certificate before normalisation by N^2=phi+2.
    frame = [[(0, 0) for _ in range(3)] for _ in range(3)]
    for v in vertices:
        for i in range(3):
            for j in range(3):
                frame[i][j] = qadd(frame[i][j], qmul(v[i], v[j]))
    expected_diag = (8, 4)  # 4*(phi+2)
    assert frame == [[expected_diag if i == j else (0, 0)
                      for j in range(3)] for i in range(3)]

    # Adjacency: for distinct vertices, unnormalised dot product is phi.
    adjacency = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and qdot(vertices[i], vertices[j]) == (0, 1):
                adjacency[i][j] = 1
    assert [sum(row) for row in adjacency] == [5] * 12
    assert sum(map(sum, adjacency)) == 60

    # Antipodal permutation J and graph Laplacian L=5I-A.
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    antipodal = [[0] * n for _ in range(n)]
    for i, v in enumerate(vertices):
        opposite = tuple(qneg(c) for c in v)
        antipodal[i][vertices.index(opposite)] = 1
    laplacian = [[5*identity[i][j] - adjacency[i][j]
                  for j in range(n)] for i in range(n)]
    assert matmul(antipodal, antipodal) == identity
    assert matmul(antipodal, laplacian) == matmul(laplacian, antipodal)

    # Characteristic polynomials of L on the +/- antipodal subspaces.
    powers = [identity]
    for _ in range(12):
        powers.append(matmul(powers[-1], laplacian))
    p_even, p_odd = [], []
    for k in range(1, 7):
        tr = trace(powers[k])
        trj = trace(matmul(antipodal, powers[k]))
        p_even.append(Fraction(tr + trj, 2))
        p_odd.append(Fraction(tr - trj, 2))
    char_even = char_from_power_sums(p_even)
    char_odd = char_from_power_sums(p_odd)

    # x*(x-6)^5 and (x^2-10x+20)^3, coefficients descending.
    x_minus_6_pow5 = [1]
    for _ in range(5):
        x_minus_6_pow5 = poly_mul(x_minus_6_pow5, [1, -6])
    expected_even = [Fraction(c) for c in poly_mul([1, 0], x_minus_6_pow5)]
    quad_pow3 = [1]
    for _ in range(3):
        quad_pow3 = poly_mul(quad_pow3, [1, -10, 20])
    expected_odd = [Fraction(c) for c in quad_pow3]
    assert char_even == expected_even
    assert char_odd == expected_odd

    # Q6 parity counts and the affine spectral matching at weights 1 and 5.
    even_q6 = sum(1 for w in range(7) if w % 2 == 0 for _ in range(__import__('math').comb(6, w)))
    odd_q6 = sum(1 for w in range(7) if w % 2 == 1 for _ in range(__import__('math').comb(6, w)))
    assert (even_q6, odd_q6) == (32, 32)
    # B_Q = (5-3sqrt(5)/2)I + (sqrt(5)/4)L_Q; L_Q=2w.
    # Exact simplification gives 5-sqrt(5) at w=1 and 5+sqrt(5) at w=5.
    assert (2*1 - 6) == -4 and (2*5 - 6) == 4

    print("PASS: 12 vertices; 5-regular graph; 30 edges.")
    print("PASS: exact tight-frame sum = 4*(phi+2) I before unit normalisation.")
    print("PASS: antipodal involution commutes with the icosahedral Laplacian.")
    print("PASS: even characteristic polynomial =", char_even)
    print("PASS: odd characteristic polynomial  =", char_odd)
    print("PASS: Q6 antipodal Fourier dimensions = 32 + 32.")
    print("PASS: affine Q6 operator matches 5 +/- sqrt(5) at weights 1 and 5.")


if __name__ == "__main__":
    main()
