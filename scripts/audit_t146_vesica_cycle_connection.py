#!/usr/bin/env python3
"""Exact combinatorial audit of the Vesica C6 order and Q6 edge overlap."""

CIRCULAR_SUPPORT = (3, 14, 5, 4, 9, 2)
Q6_SUPPORT_EDGES = {(3, 2), (5, 4)}


def adjacent(g: int, h: int) -> bool:
    x = g ^ h
    return x != 0 and (x & (x - 1)) == 0 and x < 64


def cycle_edges():
    return {
        tuple(sorted((CIRCULAR_SUPPORT[j], CIRCULAR_SUPPORT[(j + 1) % 6])))
        for j in range(6)
    }


def q6_induced_edges():
    return {
        tuple(sorted((CIRCULAR_SUPPORT[i], CIRCULAR_SUPPORT[j])))
        for i in range(6)
        for j in range(i + 1, 6)
        if adjacent(CIRCULAR_SUPPORT[i], CIRCULAR_SUPPORT[j])
    }


def cycle_laplacian():
    matrix = [[0] * 6 for _ in range(6)]
    for j in range(6):
        matrix[j][j] = 2
        matrix[j][(j + 1) % 6] = -1
        matrix[(j + 1) % 6][j] = -1
    return matrix


def reordered_q6_compression():
    return [
        [
            6 if i == j else (-1 if adjacent(CIRCULAR_SUPPORT[i], CIRCULAR_SUPPORT[j]) else 0)
            for j in range(6)
        ]
        for i in range(6)
    ]


def main():
    c_edges = cycle_edges()
    q_edges = q6_induced_edges()
    overlap = c_edges & q_edges
    assert c_edges == {
        (3, 14), (5, 14), (4, 5), (4, 9), (2, 9), (2, 3)
    }
    assert q_edges == {(2, 3), (4, 5)}
    assert overlap == q_edges
    assert len(overlap) == 2 and len(c_edges) == 6

    cycle = cycle_laplacian()
    expected_cycle = [
        [2, -1, 0, 0, 0, -1],
        [-1, 2, -1, 0, 0, 0],
        [0, -1, 2, -1, 0, 0],
        [0, 0, -1, 2, -1, 0],
        [0, 0, 0, -1, 2, -1],
        [-1, 0, 0, 0, -1, 2],
    ]
    assert cycle == expected_cycle

    compressed = reordered_q6_compression()
    expected_compressed = [
        [6, 0, 0, 0, 0, -1],
        [0, 6, 0, 0, 0, 0],
        [0, 0, 6, -1, 0, 0],
        [0, 0, -1, 6, 0, 0],
        [0, 0, 0, 0, 6, 0],
        [-1, 0, 0, 0, 0, 6],
    ]
    assert compressed == expected_compressed

    print({
        "circular_support": CIRCULAR_SUPPORT,
        "cycle_edges": sorted(c_edges),
        "q6_induced_edges": sorted(q_edges),
        "overlap_edges": sorted(overlap),
        "overlap_fraction": "2/6",
        "cycle_laplacian": cycle,
        "reordered_q6_compression": compressed,
        "cycle_spectrum": [0, 1, 1, 3, 3, 4],
        "classification": "EXACT_CERTIFICATE",
    })


if __name__ == "__main__":
    main()
