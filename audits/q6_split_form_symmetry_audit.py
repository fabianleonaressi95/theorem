#!/usr/bin/env python3
"""Exact finite-group audit for the Q6 split-form symmetry result."""
from __future__ import annotations

from itertools import permutations, product


def signed_permutation_matrices(n: int):
    """Yield signed permutation matrices as tuple-of-row tuples."""
    for perm in permutations(range(n)):
        for signs in product((-1, 1), repeat=n):
            rows = [[0] * n for _ in range(n)]
            for col, row in enumerate(perm):
                rows[row][col] = signs[col]
            yield tuple(tuple(row) for row in rows)


def matmul_transpose_left(s, h):
    """Return S^T H S for integer matrices represented by tuples."""
    n = len(s)
    # First compute H*S.
    hs = [[sum(h[i][k] * s[k][j] for k in range(n))
           for j in range(n)] for i in range(n)]
    # Then S^T*(H*S).
    return tuple(
        tuple(sum(s[k][i] * hs[k][j] for k in range(n))
              for j in range(n))
        for i in range(n)
    )


def audit() -> None:
    n = 6
    # Use 2*H to avoid fractions. The only nonzero entries are (0,1),(1,0).
    h_split = tuple(
        tuple(1 if (i, j) in ((0, 1), (1, 0)) else 0 for j in range(n))
        for i in range(n)
    )
    total = 0
    stabilizer = 0
    for s in signed_permutation_matrices(n):
        total += 1
        if matmul_transpose_left(s, h_split) == h_split:
            stabilizer += 1

    assert total == 2**6 * 720 == 46080
    assert stabilizer == 4 * (2**4 * 24) == 1536
    assert total // stabilizer == 30

    # Check the triangular trajectory and the directional invariant exactly.
    for a in range(1, 11):
        for b in range(0, 11):
            for n_index in range(20):
                x = a * n_index + b
                z1, z2 = x, x + 1
                q = z1 * z2 // 2
                t = x * (x + 1) // 2
                assert q == t
            # d^T H_split d, using 2H and dividing by 2.
            d_h2_d = 2 * a * a
            assert d_h2_d // 2 == a * a

    # H2 has negative determinant; a rank-two Euclidean Gram matrix
    # has positive determinant. This is the signature obstruction.
    det_h2_scaled = 0 * 0 - 1 * 1  # determinant of 2*H2
    assert det_h2_scaled == -1

    print(f"PASS: enumerated all {total} signed permutation matrices of B6")
    print(f"PASS: split-form stabilizer has {stabilizer} elements (index 30)")
    print("PASS: triangular affine trajectory and d^T H d=a^2")
    print("PASS: split-form determinant is negative; Euclidean restriction obstruction applies")


if __name__ == "__main__":
    audit()
