#!/usr/bin/env python3
"""Exact finite checks for T301-A/B/C. Standard library only."""
from collections import Counter
from itertools import product

def chi_m3(n):
    n %= 3
    return 0 if n == 0 else (1 if n == 1 else -1)

def theta_coeff_formula(n):
    return 6 * sum(chi_m3(d) for d in range(1, n + 1) if n % d == 0)

def theta_coeff_bruteforce(n):
    bound = int((2*n)**0.5) + 2
    return sum(
        1 for a in range(-bound, bound+1) for b in range(-bound, bound+1)
        if a*a - a*b + b*b == n
    )

def poly_mul_mod_phi(a, b):
    # Z[X]/(Phi_7), Phi_7=1+X+...+X^6.
    c = [0] * 11
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai*bj
    for k in range(10, 5, -1):
        v = c[k]
        if v:
            for j in range(6):
                c[k-6+j] -= v
            c[k] = 0
    return c[:6]

def chi7(a):
    a %= 7
    return 0 if a == 0 else (1 if a in (1, 2, 4) else -1)

def fano_lines():
    D = (0, 1, 3)
    return [tuple(sorted(((d+k) % 7 for d in D))) for k in range(7)]

def gf8_mul(a, b):
    # Bits encode coefficients 1,u,u^2; u^3=u+1.
    out = 0
    for i in range(3):
        if (b >> i) & 1:
            out ^= a << i
    for k in range(4, 2, -1):
        if (out >> k) & 1:
            out ^= 1 << k
            out ^= 1 << (k-2)
            out ^= 1 << (k-3)
    return out & 7

def gf8_pow(a, n):
    out = 1
    for _ in range(n):
        out = gf8_mul(out, a)
    return out

def apply_gl3(matrix, v):
    out = 0
    for i, row in enumerate(matrix):
        out |= ((row & v).bit_count() & 1) << i
    return out

def main():
    for n in range(1, 41):
        assert theta_coeff_formula(n) == theta_coeff_bruteforce(n), (
            n, theta_coeff_formula(n), theta_coeff_bruteforce(n)
        )

    assert [chi7(a) for a in range(7)] == [0, 1, 1, -1, 1, -1, -1]
    jacobi = sum(chi7(a) * chi7(1-a) for a in range(7))
    assert jacobi == 1

    # G=sum chi(a)X^a; reduce X^6=-1-X-...-X^5.
    G = [0] * 6
    for a in range(1, 7):
        if a < 6:
            G[a] += chi7(a)
        else:
            for j in range(6):
                G[j] -= chi7(a)
    assert poly_mul_mod_phi(G, G) == [-7, 0, 0, 0, 0, 0]

    lines = fano_lines()
    assert len(set(lines)) == 7
    pair_counts = Counter(
        tuple(sorted(pair))
        for line in lines
        for pair in ((line[0], line[1]), (line[0], line[2]), (line[1], line[2]))
    )
    assert len(pair_counts) == 21 and set(pair_counts.values()) == {1}

    powers = [gf8_pow(2, k) for k in range(7)]
    assert powers == [1, 2, 4, 3, 6, 7, 5]
    assert 1 ^ 2 ^ powers[3] == 0

    fibres = Counter(L ^ R for L, R in product(range(8), repeat=2))
    assert fibres == {s: 8 for s in range(8)}
    for L, R in product(range(8), repeat=2):
        assert (L ^ R) == (R ^ L)

    generators = [
        (0b010, 0b001, 0b100),
        (0b001, 0b100, 0b010),
        (0b011, 0b010, 0b100),
        (0b001, 0b110, 0b100),
    ]
    for M in generators:
        assert len({apply_gl3(M, v) for v in range(8)}) == 8
        for L, R in product(range(8), repeat=2):
            assert apply_gl3(M, L ^ R) == (
                apply_gl3(M, L) ^ apply_gl3(M, R)
            )

    print("T301-A/B/C exact audit: PASS")
    print("theta coefficients checked: n=1..40")
    print("quadratic Jacobi sum: 1")
    print("quadratic Gauss sum square in Z[zeta_7]: -7")
    print("Fano: 7 lines; 21 pairs each lie on exactly one line")
    print("Q6 syndrome: 8 states per each of 8 fibres")
    print("channel-swap and diagonal GL(3,2) equivariance: PASS")

if __name__ == "__main__":
    main()
