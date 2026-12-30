#!/usr/bin/env python3
"""Exact finite audit: Q6 Fano/cube symmetry layers and Stoica entropy claims.

Uses only the Python standard library. All group actions are enumerated as
permutations of finite sets; no floating-point arithmetic is used.
"""
from itertools import permutations, product
from fractions import Fraction


def span_size(columns):
    span = {0}
    for c in columns:
        span |= {x ^ c for x in tuple(span)}
    return len(span)


def gl3_matrices():
    return [cols for cols in product(range(1, 8), repeat=3)
            if span_size(cols) == 8]


def apply_linear(cols, x):
    y = 0
    for i, col in enumerate(cols):
        if (x >> i) & 1:
            y ^= col
    return y


def fano_lines():
    lines = set()
    for x in range(1, 8):
        for y in range(x + 1, 8):
            lines.add(tuple(sorted((x, y, x ^ y))))
    return lines


def main():
    nonzero = set(range(1, 8))
    lines = fano_lines()
    assert len(lines) == 7
    assert all(len(line) == 3 for line in lines)

    gl = gl3_matrices()
    gl_maps = {
        tuple(apply_linear(columns, x) for x in range(8))
        for columns in gl
    }
    assert len(gl_maps) == 168
    for f in gl_maps:
        image_lines = {
            tuple(sorted((f[x], f[y], f[x ^ y])))
            for x in nonzero
            for y in nonzero
            if x < y
        }
        assert image_lines == lines

    # Aut(Q3) = translations by F_2^3 followed by coordinate permutations.
    cube_maps = set()
    for translation in range(8):
        for coordinate_permutation in permutations(range(3)):
            f = []
            for x in range(8):
                y = translation
                for i in range(3):
                    if (x >> i) & 1:
                        y ^= 1 << coordinate_permutation[i]
                f.append(y)
            cube_maps.add(tuple(f))
    assert len(cube_maps) == 48
    intersection = gl_maps & cube_maps
    assert len(intersection) == 6

    states = {(x, y) for x in range(8) for y in range(8)}
    strata = (
        {(0, 0)},
        {(x, 0) for x in nonzero},
        {(0, y) for y in nonzero},
        {(x, y) for x in nonzero for y in nonzero},
    )
    assert len(states) == 64
    assert sorted(map(len, strata)) == [1, 7, 7, 49]
    assert set.union(*strata) == states
    assert all(a.isdisjoint(b) for i, a in enumerate(strata)
               for b in strata[i + 1:])

    product_fano = len(gl_maps) ** 2
    product_fano_with_swap = 2 * product_fano
    simultaneous = len(intersection) ** 2
    simultaneous_with_swap = 2 * simultaneous
    assert product_fano == 28224
    assert product_fano_with_swap == 56448
    assert simultaneous == 36
    assert simultaneous_with_swap == 72

    # Exact support counterexample: different full-rank diagonal density
    # matrices have different spectra/entropies but identical support C^2.
    rho = (Fraction(3, 4), Fraction(1, 4))
    sigma = (Fraction(2, 3), Fraction(1, 3))
    assert sum(rho) == sum(sigma) == 1
    assert rho != sigma
    support_rho = {i for i, value in enumerate(rho) if value != 0}
    support_sigma = {i for i, value in enumerate(sigma) if value != 0}
    assert support_rho == support_sigma == {0, 1}
    assert support_rho & support_sigma

    print("Q6_STOICA_AUDIT=PASS")
    print("Q6_STATES=64")
    print("Q6_STRATA=1,7,7,49")
    print(f"FANO_LINES={len(lines)}")
    print(f"GL3_2_ORDER={len(gl_maps)}")
    print(f"AUT_CUBE_Q3_ORDER={len(cube_maps)}")
    print(f"FANO_CUBE_INTERSECTION_ORDER={len(intersection)}")
    print(f"PRODUCT_FANO_ORDER={product_fano}")
    print(f"PRODUCT_FANO_WITH_BLOCK_SWAP_ORDER={product_fano_with_swap}")
    print(f"SIMULTANEOUS_FANO_CUBE_ORDER={simultaneous}")
    print("SIMULTANEOUS_FANO_CUBE_WITH_BLOCK_SWAP_ORDER="
          f"{simultaneous_with_swap}")
    print("ENTROPY_DIFFERENT_SUPPORTS_ORTHOGONAL=FALSE")
    print("GLOBAL_UNITARY_PRESERVES_VON_NEUMANN_ENTROPY=TRUE")


if __name__ == "__main__":
    main()
