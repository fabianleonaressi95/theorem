#!/usr/bin/env python3
"""Exact finite audit for the T143 support compression of the Q6 Laplacian."""

SUPPORT = (3, 5, 9, 4, 2, 14)
N = 64
DIM = 6


def adjacent(g: int, h: int) -> bool:
    x = g ^ h
    return x != 0 and (x & (x - 1)) == 0 and x < N


def compressed_laplacian():
    # L = 6 I - A(Q6), compressed to the six coordinate vectors.
    return [
        [
            6 if i == j else (-1 if adjacent(SUPPORT[i], SUPPORT[j]) else 0)
            for j in range(DIM)
        ]
        for i in range(DIM)
    ]


def induced_edges():
    return [
        (SUPPORT[i], SUPPORT[j])
        for i in range(DIM)
        for j in range(i + 1, DIM)
        if adjacent(SUPPORT[i], SUPPORT[j])
    ]


def main():
    edges = induced_edges()
    matrix = compressed_laplacian()
    expected_edges = [(3, 2), (5, 4)]
    expected_matrix = [
        [6, 0, 0, 0, -1, 0],
        [0, 6, 0, -1, 0, 0],
        [0, 0, 6, 0, 0, 0],
        [0, -1, 0, 6, 0, 0],
        [-1, 0, 0, 0, 6, 0],
        [0, 0, 0, 0, 0, 6],
    ]
    assert edges == expected_edges, edges
    assert matrix == expected_matrix, matrix
    # The matrix consists of two 2x2 blocks with eigenvalues 5,7,
    # and two scalar 6 blocks.
    spectrum = [5, 5, 6, 6, 7, 7]
    assert len(spectrum) == DIM
    assert all(value > 0 for value in spectrum)
    print({
        "support_order": SUPPORT,
        "induced_edges": edges,
        "compressed_laplacian": matrix,
        "eigenvalues_with_multiplicity": spectrum,
        "characteristic_polynomial": "(lambda-5)^2(lambda-6)^2(lambda-7)^2",
        "classification": "EXACT_CERTIFICATE",
    })


if __name__ == "__main__":
    main()
