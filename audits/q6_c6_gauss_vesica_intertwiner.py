#!/usr/bin/env python3
"""Audit the C6 phase action, the heptagon/vesica chord identity, and Q6.

This is deliberately an audit, not a claim that Q6 canonically generates the
Davenport--Heilbronn character.  It checks three separate statements:

1. The q=7 order-six character gives the stated unit root W7 and kappa7.
2. Eliminating W7 yields the direct chord formula involving the heptagon
   side/diagonals and the vesica height sqrt(3).
3. The regular C6 action on six phase labels is intertwined with the cyclic
   permutation of the six coordinate-direction classes of Q6.

The intertwiner in (3) is the obvious basis identification.  It proves
representation equivalence, not a canonical arithmetic-to-geometric map.
"""

from __future__ import annotations

import itertools
import math

import mpmath as mp


mp.mp.dps = 100
Q = 7
ORDER = 6
GENERATOR = 3
TOL = mp.mpf("1e-80")


def character_table():
    """Return powers and chi(a), for chi(3)=exp(2*pi*i/6) mod 7."""
    powers = {}
    a = 1
    for j in range(Q - 1):
        powers[a] = j
        a = (a * GENERATOR) % Q
    assert len(powers) == Q - 1
    chi = {
        a: mp.e ** (2j * mp.pi * powers[a] / ORDER)
        for a in powers
    }
    assert abs(chi[Q - 1] + 1) < TOL  # odd character
    return powers, chi


def gauss_phase():
    _, chi = character_table()
    w = 2 / mp.sqrt(Q) * sum(
        chi[a] * mp.sin(2 * mp.pi * a / Q)
        for a in range(1, (Q - 1) // 2 + 1)
    )
    assert abs(abs(w) - 1) < TOL
    kappa = mp.im(w) / (1 + mp.re(w))
    return w, kappa


def chord_formula():
    """Unit circumradius: side s1 and diagonals d2,d3 of the regular heptagon."""
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    vesica_height = mp.sqrt(3)  # two unit circles, centre distance 1
    numerator = vesica_height * (d3 + s1)
    denominator = 2 * mp.sqrt(7) + 2 * d2 - d3 + s1
    return numerator / denominator, (s1, d2, d3)


def cycle_matrix(n=6):
    """Permutation matrix for e_j -> e_(j+1 mod n), acting on column vectors."""
    m = [[0] * n for _ in range(n)]
    for j in range(n):
        m[(j + 1) % n][j] = 1
    return m


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a):
    return [list(row) for row in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def apply_coordinate_cycle(vertex):
    """Cyclically move bit in coordinate j to coordinate j+1."""
    out = [0] * 6
    for j, bit in enumerate(vertex):
        out[(j + 1) % 6] = bit
    return tuple(out)


def q6_intertwiner_audit():
    # Phase-label basis and the six Q6 edge-direction classes.
    rho_phase = cycle_matrix()
    rho_directions = cycle_matrix()
    u = identity(6)  # explicit label matching: phase j <-> Q6 direction j
    assert matmul(u, rho_phase) == matmul(rho_directions, u)

    # The same cyclic coordinate permutation is an automorphism of the
    # 6-cube: it preserves Hamming distance and hence all 192 edges.
    vertices = list(itertools.product((0, 1), repeat=6))
    image = [apply_coordinate_cycle(v) for v in vertices]
    assert len(set(image)) == 64
    vertex_set = set(vertices)
    assert set(image) == vertex_set

    edges = []
    for v in vertices:
        for j in range(6):
            w = list(v)
            w[j] ^= 1
            w = tuple(w)
            if v < w:
                edges.append((v, w, j))
    assert len(edges) == 192

    # Each coordinate direction occurs on 32 edges; the C6 action cycles
    # the six direction classes and maps every edge to an edge.
    counts = [sum(direction == j for _, _, direction in edges) for j in range(6)]
    assert counts == [32] * 6
    for v, w, _ in edges:
        vv, ww = apply_coordinate_cycle(v), apply_coordinate_cycle(w)
        assert sum(x != y for x, y in zip(vv, ww)) == 1

    # C6 representation invariants on the six-dimensional direction space.
    # Character of the regular representation: 6 at identity, 0 otherwise.
    traces = []
    p = identity(6)
    for _ in range(6):
        traces.append(sum(p[i][i] for i in range(6)))
        p = matmul(rho_directions, p)
    assert traces == [6, 0, 0, 0, 0, 0]
    assert matmul(rho_directions, rho_directions) != identity(6)
    p6 = identity(6)
    for _ in range(6):
        p6 = matmul(rho_directions, p6)
    assert p6 == identity(6)
    return counts, traces


def main():
    w, kappa = gauss_phase()
    kappa_chord, (s1, d2, d3) = chord_formula()

    assert abs(kappa - kappa_chord) < TOL
    # Previously reported minimal polynomial; this is a residual check,
    # not by itself a proof of irreducibility/minimality.
    polynomial_residual = (
        kappa**6 - 249 * kappa**4 + 171 * kappa**2 - 27
    )
    assert abs(polynomial_residual) < mp.mpf("1e-75")

    counts, traces = q6_intertwiner_audit()

    print("q=7, chi(3)=exp(2*pi*i/6)")
    print("W7 =", mp.nstr(mp.re(w), 40), "+", mp.nstr(mp.im(w), 40), "i")
    print("abs(W7)-1 =", mp.nstr(abs(abs(w) - 1), 8))
    print("kappa7 from W7 =", mp.nstr(kappa, 50))
    print("s1,d2,d3 =", *(mp.nstr(x, 30) for x in (s1, d2, d3)))
    print("kappa7 from chord/vesica formula =", mp.nstr(kappa_chord, 50))
    print("difference =", mp.nstr(abs(kappa - kappa_chord), 8))
    print("degree-6 polynomial residual =", mp.nstr(abs(polynomial_residual), 8))
    print("Q6 direction-class edge counts =", counts)
    print("C6 character on six directions =", traces)
    print("Q6 vertices/edges =", 64, 192)
    print("RESULT: exact-formula checks and C6/Q6 permutation intertwiner PASS")
    print("SCOPE: the intertwiner is a label-dependent representation equivalence;")
    print("       canonical arithmetic-geometric identification remains OPEN.")


if __name__ == "__main__":
    main()
