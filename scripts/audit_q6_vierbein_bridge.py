#!/usr/bin/env python3
"""Small dependency-free checks for the finite-dimensional algebra in Dossier 23.

This does not attempt to numerically model a spacetime vierbein or prove the
open electromagnetic-to-Q6 intertwiner. It checks the C3 augmentation module
and the internal orthogonal complex structure on R^6.
"""
from __future__ import annotations

import math


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def matsub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def matadd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def close_matrix(a, b, tol=1e-12):
    return all(abs(a[i][j] - b[i][j]) <= tol
               for i in range(len(a)) for j in range(len(a[0])))


def c3_augmentation_rotation():
    # In an orthonormal basis of the balanced plane, the 3-cycle is a
    # rotation by 120 degrees (orientation convention fixed here).
    q = math.sqrt(3.0) / 2.0
    return [[-0.5, -q], [q, -0.5]]


def majorana_complex_structure():
    # Ordered basis (g1,g2,g3,g4,g5,g6), J gj=g(j+3), J g(j+3)=-gj.
    j = [[0] * 6 for _ in range(6)]
    for k in range(3):
        j[k + 3][k] = 1
        j[k][k + 3] = -1
    return j


def run():
    i2 = identity(2)
    r = c3_augmentation_rotation()
    r2 = matmul(r, r)
    assert close_matrix(matadd(matadd(r2, r), i2),
                        [[0.0, 0.0], [0.0, 0.0]])
    assert close_matrix(matmul(r2, r), i2)
    j_c3 = [[(2.0 * r[a][b] + i2[a][b]) / math.sqrt(3.0)
             for b in range(2)] for a in range(2)]
    assert close_matrix(matmul(j_c3, j_c3),
                        [[-1.0, 0.0], [0.0, -1.0]])

    jm = majorana_complex_structure()
    assert close_matrix(matmul(jm, jm),
                        [[-x for x in row] for row in identity(6)])
    # Orthogonality: J^T J = I.
    jmt = [list(row) for row in zip(*jm)]
    assert close_matrix(matmul(jmt, jm), identity(6))

    # Two copies of the regular C3 module decompose as two trivial
    # representations plus two copies of the 2D augmentation module:
    # dimension 2 + 2*2 = 6.
    assert 2 * 1 + 2 * 2 == 6

    print("PASS: C3 augmentation rotation, J_C3^2=-I, J_M^2=-I, J_M orthogonal")
    print("OPEN: no spacetime-to-Majorana bundle intertwiner is asserted")


if __name__ == "__main__":
    run()
