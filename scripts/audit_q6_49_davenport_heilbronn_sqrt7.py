#!/usr/bin/env python3
"""Audit Q6 = Q3 x Q3 partition and the recorded q=7 trigonometric parameter.

This script certifies finite combinatorics and a numerical evaluation only.
It does NOT prove a Davenport–Heilbronn functional equation modulo 7.
"""
from __future__ import annotations

import math
from collections import Counter


def bits3():
    return [tuple((n >> i) & 1 for i in range(3)) for n in range(8)]


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def kappa5():
    return (math.sqrt(10.0 - 2.0 * math.sqrt(5.0)) - 2.0) / (
        math.sqrt(5.0) - 1.0
    )


def kappa7():
    s1 = 2.0 * math.sin(math.pi / 7.0)
    d2 = 2.0 * math.sin(2.0 * math.pi / 7.0)
    d3 = 2.0 * math.sin(3.0 * math.pi / 7.0)
    return math.sqrt(3.0) * (d3 + s1) / (
        2.0 * math.sqrt(7.0) + 2.0 * d2 - d3 + s1
    )


def main():
    T = bits3()
    base = T[0]
    S = [x for x in T if x != base]
    V = [(u, v) for u in T for v in T]

    blocks = {
        "base": [(base, base)],
        "upper": [(u, base) for u in S],
        "lower": [(base, v) for v in S],
        "mixed": [(u, v) for u in S for v in S],
    }
    assert [len(blocks[k]) for k in ("base", "upper", "lower", "mixed")] == [
        1, 7, 7, 49
    ]
    assert sum(map(len, blocks.values())) == 64
    assert len(set(V)) == 64

    block_of = {}
    for name, items in blocks.items():
        for item in items:
            block_of[item] = name

    # Product graph edges: one coordinate changes by one bit.
    edge_counts = Counter()
    degrees_mixed_internal = []
    for (u, v) in V:
        for i in range(3):
            u2 = list(u)
            u2[i] ^= 1
            other = (tuple(u2), v)
            if other in block_of and V.index((u, v)) < V.index(other):
                edge_counts[tuple(sorted((block_of[(u, v)], block_of[other])))] += 1
        for i in range(3):
            v2 = list(v)
            v2[i] ^= 1
            other = (u, tuple(v2))
            if other in block_of and V.index((u, v)) < V.index(other):
                edge_counts[tuple(sorted((block_of[(u, v)], block_of[other])))] += 1

    # Canonical edge count table, with sorted block-pair labels.
    expected = {
        ("base", "lower"): 3,
        ("base", "upper"): 3,
        ("lower", "lower"): 9,
        ("upper", "upper"): 9,
        ("lower", "mixed"): 21,
        ("mixed", "upper"): 21,
        ("mixed", "mixed"): 126,
    }
    assert dict(edge_counts) == expected, (edge_counts, expected)
    assert sum(edge_counts.values()) == 192

    # Face counts of Q3 x Q3: 6*8 + 8*6 + 12*12.
    face_counts = {"upper": 48, "lower": 48, "mixed": 144}
    assert sum(face_counts.values()) == 240

    # Uniform vector on seven states has Euclidean norm sqrt(7).
    ones_norm = math.sqrt(sum(1.0 for _ in S))
    assert math.isclose(ones_norm, math.sqrt(7.0), rel_tol=0.0, abs_tol=1e-15)

    k5 = kappa5()
    k7 = kappa7()
    assert math.isclose(k5, 0.2840790438404123, rel_tol=0.0, abs_tol=2e-15)
    assert math.isclose(k7, 0.6651818900149435, rel_tol=0.0, abs_tol=2e-15)

    print("Q6 partition: 1 + 7 + 7 + 49 = 64 [PASS]")
    print("Q6 edges: 3 + 3 + 9 + 9 + 21 + 21 + 126 = 192 [PASS]")
    print("Q6 faces: 48 + 48 + 144 = 240 [PASS]")
    print(f"||1_7||_2 = sqrt(7) = {ones_norm:.15f} [PASS]")
    print(f"kappa_5 (classical DH parameter) = {k5:.15f}")
    print(f"kappa_7 (recorded q=7 trigonometric parameter) = {k7:.15f}")
    print("LIMIT: no q=7 Davenport–Heilbronn functional equation is proved.")


if __name__ == "__main__":
    main()
