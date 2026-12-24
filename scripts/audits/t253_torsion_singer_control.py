#!/usr/bin/env python3
"""Exact control experiment: Singer anisotropy need not come from torsion.

Work over F_2^3 with the Singer companion matrix of X^3 + X + 1.
The standard flat affine connection has zero torsion.  The Singer
transformation preserves the Fano incidence structure and has order 7,
but it does not preserve the coordinate/Hamming quadratic weight.
This isolates metric anisotropy from any torsion contribution.
"""

from itertools import product

M = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)


def mat_vec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) % 2 for j in range(3))
        for i in range(3)
    )


def identity():
    return tuple(tuple(int(i == j) for j in range(3)) for i in range(3))


def hamming(v):
    return sum(v)


def mat_pow(a, n):
    out = identity()
    for _ in range(n):
        out = mat_mul(out, a)
    return out


def main():
    points = [v for v in product((0, 1), repeat=3) if v != (0, 0, 0)]
    assert mat_pow(M, 7) == identity()
    assert len({mat_vec(M, v) for v in points}) == 7

    # A concrete weight-changing vector: e_3 -> e_1 + e_2.
    e3 = (0, 0, 1)
    image = mat_vec(M, e3)
    assert image == (1, 1, 0)
    assert hamming(e3) == 1
    assert hamming(image) == 2

    # Exhaustive finite-state certificate on all 8 vectors.
    changed = [(v, mat_vec(M, v)) for v in product((0, 1), repeat=3)
               if hamming(v) != hamming(mat_vec(M, v))]
    assert changed

    print("PASS: Singer matrix has order 7 over F_2")
    print("PASS: permutes all seven nonzero Fano points")
    print(f"PASS: e3 -> {image}; Hamming weight 1 -> 2")
    print(f"PASS: exhaustive anisotropy witnesses = {len(changed)}")
    print("GEOMETRIC CONTROL: standard affine connection has T = 0")
    print("CONCLUSION: Singer/Hamming anisotropy can occur with zero torsion")


if __name__ == "__main__":
    main()
