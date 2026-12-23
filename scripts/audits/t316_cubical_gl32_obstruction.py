#!/usr/bin/env python3
"""Exact order obstruction to a cubical GL(3,2) symmetry of Q6."""
from itertools import permutations

IDENTITY = (1, 2, 4)


def apply_linear(columns, vector):
    out = 0
    for bit, column in enumerate(columns):
        if vector & (1 << bit):
            out ^= column
    return out


def independent(columns):
    a, b, c = columns
    return len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8


def enumerate_gl32():
    return tuple(
        columns
        for columns in __import__("itertools").product(range(1, 8), repeat=3)
        if independent(columns)
    )


def prime_factors(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def build_audit():
    gl = enumerate_gl32()
    assert len(gl) == 168
    assert len(set(gl)) == len(gl)
    assert IDENTITY in gl

    # Every automorphism of the 6-cube is a coordinate permutation
    # followed by a coordinatewise translation.
    cube_automorphism_order = (2 ** 6) * 720
    gl_order = len(gl)
    assert cube_automorphism_order == 46080
    assert gl_order == 168
    assert prime_factors(gl_order) == {2: 3, 3: 1, 7: 1}
    assert prime_factors(cube_automorphism_order) == {2: 10, 3: 2, 5: 1}
    assert cube_automorphism_order % gl_order != 0
    assert cube_automorphism_order % 7 != 0

    # Lagrange: an embedding GL(3,2) -> Aut(Q6) would force
    # 168 to divide 46080, which the exact factorization disproves.
    return {
        "GL(3,2)_order": gl_order,
        "GL(3,2)_prime_factorization": prime_factors(gl_order),
        "Aut(Q6)_structure": "C2^6 semidirect S6",
        "Aut(Q6)_order": cube_automorphism_order,
        "Aut(Q6)_prime_factorization": prime_factors(cube_automorphism_order),
        "7_divides_GL32": True,
        "7_divides_Aut_Q6": False,
        "GL32_embeds_in_Aut_Q6": False,
        "status": "EXACT_LAGRANGE_OBSTRUCTION",
    }


if __name__ == "__main__":
    for key, value in build_audit().items():
        print(f"{key}: {value}")
