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



def hodge_em(field):
    """Hodge star on (E,B) for signature (+---), orientation 0123."""
    e, b = field[:3], field[3:]
    return b + [-x for x in e]


def phi_observer(field):
    """Observer-adapted map Phi_u(E,B)=(E,-B) to the Majorana pair basis."""
    return field[:3] + [-x for x in field[3:]]


def majorana_j(field):
    """J_M(a,b)=(-b,a) in the paired six-dimensional basis."""
    a, b = field[:3], field[3:]
    return [-x for x in b] + a


def split_bivector_norm(field):
    e, b = field[:3], field[3:]
    return sum(x*x for x in b) - sum(x*x for x in e)


def euclidean_norm(field):
    return sum(x*x for x in field)


def boost_x_em(field, beta):
    """Active boost along x in one standard convention; c=1."""
    if not (abs(beta) < 1.0):
        raise ValueError("A physical boost requires |beta|<1")
    e, b = field[:3], field[3:]
    gamma = 1.0 / math.sqrt(1.0 - beta*beta)
    ep = [e[0],
          gamma*(e[1] - beta*b[2]),
          gamma*(e[2] + beta*b[1])]
    bp = [b[0],
          gamma*(b[1] + beta*e[2]),
          gamma*(b[2] - beta*e[1])]
    return ep + bp


def audit_observer_intertwiner():
    f = [1.0, -2.0, 0.5, 3.0, 0.25, -1.5]
    assert all(abs(x-y) < 1e-12
               for x, y in zip(phi_observer(hodge_em(f)),
                               majorana_j(phi_observer(f))))

    beta = 0.6
    f0 = [0.0, 1.0, 0.0, 0.0, 0.0, 0.0]
    f1 = boost_x_em(f0, beta)
    assert abs(split_bivector_norm(f1) - split_bivector_norm(f0)) < 1e-12
    assert euclidean_norm(f1) > euclidean_norm(f0)

    jmf = majorana_j(phi_observer(f))
    assert abs(euclidean_norm(jmf) - euclidean_norm(phi_observer(f))) < 1e-12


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

    audit_observer_intertwiner()

    print("PASS: C3 augmentation, J_C3, J_M, observer Hodge-Majorana intertwiner")
    print("PASS: boost preserves split bivector norm but not observer Euclidean norm")
    print("OPEN: Q6 realization of observer SO(3) and connection transport")


if __name__ == "__main__":
    run()
