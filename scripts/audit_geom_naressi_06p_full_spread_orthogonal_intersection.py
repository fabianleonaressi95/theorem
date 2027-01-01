#!/usr/bin/env python3
"""Exact full intersection GammaL(4,8) cap O(q_poly).

The Desarguesian GF(8)-spread of GF(2^12) is represented using
GF(2^12)=GF(8)[alpha], basis (1,alpha,alpha^2,alpha^3), where
gamma=alpha^585 generates GF(8) and gamma^3+gamma+1=0.

Every element of GammaL(4,8) has a unique form M o sigma_s,
where M is GF(8)-linear and sigma_s applies Frobenius a -> a^(2^s)
coordinatewise, s=0,1,2.

For each of the three s, this script enumerates all possible four
columns u_i of M. It imposes q equality on each of the 12 binary
basis vectors gamma^k e_i and equality of the polar form on every
pair of distinct basis vectors. These 12+66 conditions are necessary
and sufficient for preservation of a binary quadratic form.

All arithmetic and comparisons are exact over GF(2) / GF(2^12).
No random sampling or external packages are used.
"""
from __future__ import annotations
import json
from itertools import combinations

P12 = 0x1053
MASK12 = 0xFFF
GAMMA = 0x3A9
E = (0x001, 0x002, 0x004, 0x008)  # 1, alpha, alpha^2, alpha^3
GF8_BASIS = (1, 2, 4)              # 1, gamma, gamma^2 in polynomial GF(8) basis


def mul12(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000:
            a ^= P12
    return out & MASK12


def q_poly(x: int) -> int:
    return (((x & 0x3F) & ((x >> 6) & 0x3F)).bit_count()) & 1


def polar(x: int, y: int) -> int:
    return q_poly(x ^ y) ^ q_poly(x) ^ q_poly(y)


def gf8_mul(a: int, b: int) -> int:
    """GF(8) in polynomial basis with gamma^3+gamma+1=0."""
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x8:
            a ^= 0xB
    return out & 0x7


def gf8_frob(a: int, power: int) -> int:
    for _ in range(power):
        a = gf8_mul(a, a)
    return a


def build_gf8_embedding() -> tuple[int, ...]:
    embedded = [0] * 8
    powers = (1, GAMMA, mul12(GAMMA, GAMMA))
    for a in range(8):
        for k in range(3):
            if (a >> k) & 1:
                embedded[a] ^= powers[k]
    return tuple(embedded)


GF8 = build_gf8_embedding()


def scalar_mul(a: int, x: int) -> int:
    return mul12(GF8[a], x)


def binary_rank(vectors: list[int]) -> int:
    pivots = [0] * 12
    rank = 0
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivots[pivot]:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                rank += 1
                break
    return rank


def solve_for_frobenius(power: int) -> dict:
    # If T=M o sigma_power, then sigma sends gamma^k e_i to
    # gamma^(2^power*k) e_i before M acts.
    source_scalars = tuple(gf8_frob(a, power) for a in GF8_BASIS)

    candidates: list[list[int]] = []
    for i, basis_vector in enumerate(E):
        target_q = [q_poly(scalar_mul(a, basis_vector)) for a in GF8_BASIS]
        column_candidates = []
        for u in range(1 << 12):
            images = [scalar_mul(a, u) for a in source_scalars]
            if [q_poly(v) for v in images] != target_q:
                continue
            # The three basis vectors inside this GF(8)-coordinate block.
            if any(
                polar(images[k], images[l])
                != polar(
                    scalar_mul(GF8_BASIS[k], basis_vector),
                    scalar_mul(GF8_BASIS[l], basis_vector),
                )
                for k in range(3) for l in range(k + 1, 3)
            ):
                continue
            column_candidates.append(u)
        candidates.append(column_candidates)

    pair_adjacency: dict[tuple[int, int], dict[int, set[int]]] = {}
    pair_edge_counts = {}
    for i, j in combinations(range(4), 2):
        target = {
            (k, l): polar(
                scalar_mul(GF8_BASIS[k], E[i]),
                scalar_mul(GF8_BASIS[l], E[j]),
            )
            for k in range(3) for l in range(3)
        }
        adjacency: dict[int, set[int]] = {}
        for u in candidates[i]:
            u_images = [scalar_mul(a, u) for a in source_scalars]
            compatible = set()
            for v in candidates[j]:
                v_images = [scalar_mul(a, v) for a in source_scalars]
                if all(
                    polar(u_images[k], v_images[l]) == target[k, l]
                    for k in range(3) for l in range(3)
                ):
                    compatible.add(v)
            if compatible:
                adjacency[u] = compatible
        pair_adjacency[(i, j)] = adjacency
        pair_edge_counts[f"{i}{j}"] = sum(map(len, adjacency.values()))

    def adjacent(i: int, j: int, u: int, v: int) -> bool:
        return v in pair_adjacency[(i, j)].get(u, set())

    compatible_tuples = 0
    invertible_tuples = []
    for u0 in candidates[0]:
        for u1 in pair_adjacency[(0, 1)].get(u0, set()):
            for u2 in pair_adjacency[(0, 2)].get(u0, set()):
                if not adjacent(1, 2, u1, u2):
                    continue
                for u3 in pair_adjacency[(0, 3)].get(u0, set()):
                    if not adjacent(1, 3, u1, u3):
                        continue
                    if not adjacent(2, 3, u2, u3):
                        continue
                    compatible_tuples += 1
                    columns = (u0, u1, u2, u3)
                    binary_images = [
                        scalar_mul(a, col)
                        for col in columns
                        for a in source_scalars
                    ]
                    if binary_rank(binary_images) == 12:
                        invertible_tuples.append(columns)

    return {
        "frobenius_power": power,
        "column_candidate_counts": [len(c) for c in candidates],
        "pair_compatibility_edges": pair_edge_counts,
        "compatible_column_tuples": compatible_tuples,
        "invertible_matrices": [list(x) for x in invertible_tuples],
        "invertible_count": len(invertible_tuples),
    }


def audit() -> dict:
    results = [solve_for_frobenius(s) for s in range(3)]
    total = sum(r["invertible_count"] for r in results)
    return {
        "field_modulus": hex(P12),
        "subfield_generator": hex(GAMMA),
        "GF8_minimal_polynomial": "t^3+t+1",
        "GF8_basis_over_GF2": list(GF8_BASIS),
        "GF4096_basis_over_GF8": [hex(x) for x in E],
        "quadratic_form": "sum_{j=0}^5 x_j*x_{j+6}",
        "group": "GammaL(4,8) = GL(4,8) semidirect Gal(GF(8)/GF(2))",
        "semilinear_components": results,
        "full_intersection_order": total,
        "full_intersection_elements": [
            {"frobenius_power": r["frobenius_power"], "columns": [hex(x) for x in cols]}
            for r in results for cols in r["invertible_matrices"]
        ],
        "claim": "GammaL(4,8) intersect O(q_poly) is the identity subgroup",
    }


def self_test() -> None:
    assert mul12(mul12(GAMMA, GAMMA), GAMMA) == (GAMMA ^ 1)
    assert mul12(1, 1) == 1
    # The four GF(8)-coordinate basis vectors span all 4096 binary words.
    words = set()
    for a in range(8):
        for b_ in range(8):
            for c in range(8):
                for d in range(8):
                    words.add(
                        scalar_mul(a, E[0]) ^ scalar_mul(b_, E[1])
                        ^ scalar_mul(c, E[2]) ^ scalar_mul(d, E[3])
                    )
    assert len(words) == 4096
    result = audit()
    assert result["full_intersection_order"] == 1, result
    assert result["full_intersection_elements"] == [
        {"frobenius_power": 0, "columns": ["0x1", "0x2", "0x4", "0x8"]}
    ], result
    assert [r["compatible_column_tuples"] for r in result["semilinear_components"]] == [1, 0, 0]
    print("SELF_TEST PASS: full GammaL(4,8) intersection is exactly {I}")


if __name__ == "__main__":
    self_test()
    print(json.dumps(audit(), indent=2))
