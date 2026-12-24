#!/usr/bin/env python3
"""Exact audit of Singer orbits of triples and their VPF Rayleigh energies.

Only the Python standard library is used. All calculations are integral.
The reported energies are Rayleigh quotients on fibre-indicator vectors P x;
they are NOT claimed to be eigenvalues of the full 64x64 VPF operator.
"""

from __future__ import annotations

from itertools import combinations
from collections import Counter


def xor(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x ^ y for x, y in zip(a, b))


def mat_vec_s(x: tuple[int, int, int]) -> tuple[int, int, int]:
    # Multiplication by alpha in F_8 = F_2[alpha]/(alpha^3+alpha+1).
    return (x[2], x[0] ^ x[2], x[1])


def add_points(indices: tuple[int, ...], powers: list[tuple[int, int, int]]) -> tuple[int, int, int]:
    out = (0, 0, 0)
    for i in indices:
        out = xor(out, powers[i])
    return out


def shift_triple(t: tuple[int, ...], k: int) -> tuple[int, ...]:
    return tuple(sorted((i + k) % 7 for i in t))


def dot(x: list[int], y: list[int]) -> int:
    return sum(a * b for a, b in zip(x, y))


def mat_vec(a: list[list[int]], x: list[int]) -> list[int]:
    return [dot(row, x) for row in a]


def main() -> None:
    powers = [(1, 0, 0)]
    for _ in range(6):
        powers.append(mat_vec_s(powers[-1]))
    assert mat_vec_s(powers[-1]) == (1, 0, 0)
    assert len(set(powers)) == 7

    triples = list(combinations(range(7), 3))
    unseen = set(triples)
    orbits: list[list[tuple[int, ...]]] = []
    while unseen:
        seed = min(unseen)
        orbit = sorted({shift_triple(seed, k) for k in range(7)})
        assert len(orbit) == 7
        assert set(orbit) <= unseen
        unseen.difference_update(orbit)
        orbits.append(orbit)
    assert len(orbits) == 5
    assert sum(map(len, orbits)) == 35

    # Seven Fano lines L_k={k,k+1,k+3}; rows=points, columns=lines.
    m_fano = [[0] * 7 for _ in range(7)]
    for k in range(7):
        for i in (k, (k + 1) % 7, (k + 3) % 7):
            m_fano[i][k] = 1
    gram_fano = [
        [sum(m_fano[i][k] * m_fano[j][k] for k in range(7))
         for j in range(7)]
        for i in range(7)
    ]
    assert gram_fano == [
        [3 if i == j else 1 for j in range(7)] for i in range(7)
    ]  # 2I + J

    # Compression G=P^T L_6 P on the seven nonzero A-fibres.
    # Each fibre has 8 vertices; each state has two cube-neighbours
    # in each of the three field-basis directions.
    basis = {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    g = [[0] * 7 for _ in range(7)]
    for i in range(7):
        for j in range(7):
            if i == j:
                g[i][j] = 48
            elif xor(powers[i], powers[j]) in basis:
                g[i][j] = -16

    # Singer shift R e_j=e_(j+1). Its failure to preserve G is exact.
    r_g_r = [[g[(i - 1) % 7][(j - 1) % 7] for j in range(7)]
             for i in range(7)]
    assert r_g_r != g

    # Cycle Laplacian on Z/7Z.
    l7 = [[(2 if i == j else 0)
           - (1 if (i - j) % 7 in (1, 6) else 0)
           for j in range(7)] for i in range(7)]

    records = []
    for orbit in sorted(orbits, key=lambda o: o[0]):
        seed = orbit[0]
        is_fano = all(add_points(t, powers) == (0, 0, 0) for t in orbit)
        assert is_fano == (seed == (0, 1, 3))

        m_values = []
        c_values = []
        for t in orbit:
            x = [int(i in t) for i in range(7)]
            m_pairs = sum(
                xor(powers[i], powers[j]) in basis
                for i, j in combinations(t, 2)
            )
            c_edges = sum(
                (i - j) % 7 in (1, 6) for i, j in combinations(t, 2)
            )
            m_values.append(m_pairs)
            c_values.append(c_edges)

            # Exact quadratic-form identities for f=P x:
            # ||f||^2=24; f^T L6 f=144-32m;
            # f^T (N N^T) f=960; f^T (P L7 P^T) f=64(6-2c).
            assert dot(x, mat_vec(g, x)) == 144 - 32 * m_pairs
            assert dot(x, mat_vec(gram_fano, x)) == 15
            assert dot(x, mat_vec(l7, x)) == 6 - 2 * c_edges

        assert Counter(m_values) == Counter({0: 1, 1: 3, 2: 3})
        assert len(set(c_values)) == 1
        records.append((seed, is_fano, c_values[0]))

    # The Singer lift fails to preserve Hamming adjacency:
    # 0 and (0,0,1;0,0,0) are adjacent, but the latter maps to
    # (1,1,0;0,0,0), at Hamming distance 2 from 0.
    assert mat_vec_s((0, 0, 1)) == (1, 1, 0)
    assert sum(mat_vec_s((0, 0, 1))) == 2

    print("PASS: the 35 triples split into five Singer orbits of size 7")
    print("PASS: exactly one orbit is the seven Fano lines")
    print("PASS: each orbit has Hamming-basis pair-count distribution 1,3,3 for m=0,1,2")
    print("PASS: each orbit has constant cycle-edge count c")
    print("PASS: M M^T = 2I + J, so the Fano-channel quadratic energy is constant")
    print("PASS: Singer shift does not preserve G=P^T L_6 P")
    print("ORBIT DATA (seed; Fano?; cycle edges c):")
    for record in records:
        print(record)
    print("RAYLEIGH FORMULA for f=P x, |x|=3:")
    print("  <f,H_VPF f>/<f,f> = lambda*(6-4m/3) + 40*mu + nu*(16-16c/3)")
    print("  where m counts pairs whose field difference is 1, alpha, or alpha^2.")
    print("LIMIT: these are Rayleigh quotients, not full-operator eigenvalues.")


if __name__ == "__main__":
    main()
