#!/usr/bin/env python3
"""Audit the explicit Singer-cycle chart T ~= P^1(F_7) and its limits.

Uses only the Python standard library. This is a combinatorial audit, not a
claim that the Q3 cube adjacency is translation-invariant over F_7.
"""
from __future__ import annotations

from collections import Counter

F2 = (0, 1)
V0 = (1, 0, 0)
A = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)


def mat_vec_mod2(v: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(sum(A[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def hamming(u: tuple[int, ...], v: tuple[int, ...]) -> int:
    return sum(x != y for x, y in zip(u, v))


def zero_matrix(n: int) -> list[list[int]]:
    return [[0 for _ in range(n)] for _ in range(n)]


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n, m, p = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(m)) for j in range(p)]
            for i in range(n)]


def transpose(a: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*a)]


def max_abs(a: list[list[int]]) -> int:
    return max(abs(x) for row in a for x in row)


def commutator(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    ab, ba = matmul(a, b), matmul(b, a)
    return [[ab[i][j] - ba[i][j] for j in range(len(ab))]
            for i in range(len(ab))]


def permutation_matrix(images: list[int]) -> list[list[int]]:
    n = len(images)
    p = zero_matrix(n)
    for i, j in enumerate(images):
        p[j][i] = 1
    return p


def main() -> None:
    # Singer cycle on the seven nonzero F_2^3 vectors.
    orbit = []
    v = V0
    for _ in range(7):
        orbit.append(v)
        v = mat_vec_mod2(v)
    assert v == V0, "A^7 must fix the initial vector"
    assert len(set(orbit)) == 7, "Singer orbit must contain all seven nonzero vectors"
    assert set(orbit) == {
        (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
        (0, 1, 1), (1, 1, 1), (1, 0, 1),
    }

    # Label orbit[k] by k in F_7 and adjoin the reference trigram as infinity.
    label = {point: k for k, point in enumerate(orbit)}
    assert len(label) == 7
    assert all(label[mat_vec_mod2(point)] == (label[point] + 1) % 7
               for point in orbit)

    # Q3 induced subgraph on nonzero vertices: it is not the 7-cycle.
    adjacency = zero_matrix(7)
    edges = []
    for i, u in enumerate(orbit):
        for j in range(i + 1, 7):
            if hamming(u, orbit[j]) == 1:
                adjacency[i][j] = adjacency[j][i] = 1
                edges.append((i, j))
    degrees = [sum(row) for row in adjacency]
    assert len(edges) == 9
    assert sorted(degrees) == [2, 2, 2, 3, 3, 3, 3]
    assert sum(degrees) == 18

    # Product graph on S x S has 7*9 + 7*9 = 126 internal edges.
    product_adj = zero_matrix(49)
    for x in range(7):
        for y in range(7):
            u = 7 * x + y
            for xx in range(7):
                if adjacency[x][xx]:
                    product_adj[u][7 * xx + y] = 1
            for yy in range(7):
                if adjacency[y][yy]:
                    product_adj[u][7 * x + yy] = 1
    undirected_edges = sum(map(sum, product_adj)) // 2
    assert undirected_edges == 126

    # Translation by 1 in the first affine coordinate.
    shift_x = [(x + 1) % 7 * 7 + y for x in range(7) for y in range(7)]
    shift_y = [x * 7 + (y + 1) % 7 for x in range(7) for y in range(7)]
    tx, ty = permutation_matrix(shift_x), permutation_matrix(shift_y)
    defect_x = max_abs(commutator(product_adj, tx))
    defect_y = max_abs(commutator(product_adj, ty))
    assert defect_x > 0 and defect_y > 0, (
        "The natural cubical adjacency must not be declared affine-translation invariant"
    )

    print("PASS Singer orbit: seven distinct nonzero F_2^3 vectors")
    print("PASS chart: A acts as k -> k+1 mod 7")
    print(f"PASS induced Q3 edges on S: {len(edges)}; degree multiset={sorted(degrees)}")
    print(f"PASS internal Q6 mixed-block edges: {undirected_edges}")
    print(f"CONFIRMED nonzero affine-translation defects: x={defect_x}, y={defect_y}")
    print("The bijection to F_7^2 is exact; it is not a cubical graph isomorphism.")


if __name__ == "__main__":
    main()
