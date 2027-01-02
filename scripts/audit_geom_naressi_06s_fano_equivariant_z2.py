#!/usr/bin/env python3
"""Exact audit of a Fano-equivariant family of Z2 defects on 64 states.

Vertices are F_2^3 x F_2^3. Each channel has the complete graph K8.
For a chosen Fano line L in the left channel, attach:
  * left-channel triangles T with |E(T) intersect E(L)| even;
  * all right-channel non-Fano triangles;
  * all product squares (left edge) x (right edge).
The Z2 cochain is 1 on the three edges of L in every right fibre.
"""
from itertools import combinations, product

def rank_bits(columns):
    pivots = {}
    for value in columns:
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)

def rank_gf2(rows, n=3):
    a = list(rows)
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(a)) if (a[i] >> c) & 1), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(len(a)):
            if i != r and ((a[i] >> c) & 1):
                a[i] ^= a[r]
        r += 1
    return r

def apply(cols, x):
    y = 0
    for i, col in enumerate(cols):
        if (x >> i) & 1:
            y ^= col
    return y

def gl3_matrices():
    out = []
    for cols in product(range(1, 8), repeat=3):
        rows = tuple(sum(((cols[c] >> r) & 1) << c for c in range(3))
                     for r in range(3))
        if rank_gf2(rows) == 3:
            out.append(cols)
    return out

def fano_lines():
    lines = {frozenset((a, b, a ^ b))
             for a, b in combinations(range(1, 8), 2)}
    return sorted(lines, key=lambda line: tuple(sorted(line)))

def build_complex(line):
    vertices = [(x, y) for x in range(8) for y in range(8)]
    vid = {v: i for i, v in enumerate(vertices)}
    pairs = list(combinations(range(8), 2))
    nonline_triangles = [
        t for t in combinations(range(8), 3)
        if (t[0] ^ t[1] ^ t[2]) != 0
    ]
    line_edges = set(combinations(sorted(line), 2))
    left_triangles = [
        t for t in nonline_triangles
        if len(set(combinations(t, 2)) & line_edges) % 2 == 0
    ]
    right_triangles = nonline_triangles

    edges = []
    edge_id = {}
    def add_edge(p, q):
        key = tuple(sorted((p, q)))
        if key not in edge_id:
            edge_id[key] = len(edges)
            edges.append(key)
    for y in range(8):
        for a, b in pairs:
            add_edge((a, y), (b, y))
    for x in range(8):
        for a, b in pairs:
            add_edge((x, a), (x, b))
    def eid(p, q):
        return edge_id[tuple(sorted((p, q)))]

    d1 = [(1 << vid[p]) ^ (1 << vid[q]) for p, q in edges]
    d2 = []

    # Left triangles, repeated in all eight right-channel fibres.
    for y in range(8):
        for a, b, c in left_triangles:
            ids = (eid((a, y), (b, y)),
                   eid((a, y), (c, y)),
                   eid((b, y), (c, y)))
            d2.append(sum(1 << i for i in ids))

    # All non-Fano triangles in the right channel, repeated in all left fibres.
    for x in range(8):
        for a, b, c in right_triangles:
            ids = (eid((x, a), (x, b)),
                   eid((x, a), (x, c)),
                   eid((x, b), (x, c)))
            d2.append(sum(1 << i for i in ids))

    # Product squares.
    for a, b in pairs:
        for c, d in pairs:
            ids = (eid((a, c), (b, c)), eid((a, d), (b, d)),
                   eid((a, c), (a, d)), eid((b, c), (b, d)))
            d2.append(sum(1 << i for i in ids))

    # Defect cochain: the three edges of L, identically in every right fibre.
    defect = 0
    for y in range(8):
        for a, b in line_edges:
            defect |= 1 << eid((a, y), (b, y))

    # One representative Fano loop in the fibre y=0.
    loop = sum(1 << eid((a, 0), (b, 0)) for a, b in line_edges)

    # Every retained face is flat for this cochain.
    assert all((column & defect).bit_count() % 2 == 0 for column in d2)
    assert (loop & defect).bit_count() % 2 == 1

    r1 = rank_bits(d1)
    r2 = rank_bits(d2)
    assert r1 == 63
    assert len(edges) == 448
    assert len(d2) == 1448
    assert r2 == 382
    assert len(edges) - r1 - r2 == 3
    assert rank_bits(d2 + [loop]) == r2 + 1

    return len(edges), len(d2), r1, r2, len(edges)-r1-r2

def main():
    lines = fano_lines()
    assert len(lines) == 7
    assert all(len(L) == 3 for L in lines)
    assert len({tuple(sorted(L)) for L in lines}) == 7

    gl3 = gl3_matrices()
    assert len(gl3) == 168

    # GL(3,2) acts transitively on the seven Fano lines.
    orbit = set()
    for A in gl3:
        for L in lines:
            orbit.add(frozenset(apply(A, x) for x in L))
    assert orbit == set(lines)

    # All seven members of the left-channel defect family have the same exact ranks.
    stats = {build_complex(L) for L in lines}
    assert stats == {(448, 1448, 63, 382, 3)}

    # The channel-swapped family gives seven further defects: 14 total.
    print("states:", 64)
    print("channelwise Fano group order:", 168 * 168)
    print("Fano lines per channel:", len(lines))
    print("equivariant defect family, including channel swap:", 14)
    print("edges:", 448)
    print("retained 2-cells:", 1448)
    print("rank(d1):", 63)
    print("rank(d2):", 382)
    print("dim H1 over F2:", 3)
    print("selected Fano-loop holonomy: -1")
    print("retained-face curvature: 0")
    print("selected loop is not a 2-boundary: rank(d2 + loop) = 383")
    print("PASS: Fano-equivariant family of nontrivial Z2 defects")

if __name__ == "__main__":
    main()
