#!/usr/bin/env python3
"""Exact rational SU(2) deck-covariance certificate on Q6.

All matrix entries lie in Q(i), represented as pairs of Fraction values.
No floating-point arithmetic or external numerical package is used.
"""
from fractions import Fraction as F

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
I = (F(0), F(1))
THREE_FIFTHS = (F(3, 5), F(0))
FOUR_FIFTHS_I = (F(0), F(4, 5))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[0], -a[1])


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def mscale(c, a):
    return [[mul(c, x) for x in row] for row in a]


def madd(a, b):
    return [[add(a[i][j], b[i][j]) for j in range(2)] for i in range(2)]


def mmul(a, b):
    return [[add(mul(a[i][0], b[0][j]), mul(a[i][1], b[1][j]))
             for j in range(2)] for i in range(2)]


def adj(a):
    return [[conj(a[j][i]) for j in range(2)] for i in range(2)]


def determinant(a):
    return sub(mul(a[0][0], a[1][1]), mul(a[0][1], a[1][0]))


def is_identity(a):
    return a == [[ONE, ZERO], [ZERO, ONE]]


IDENTITY = [[ONE, ZERO], [ZERO, ONE]]
R = [[ZERO, ONE], [ONE, ZERO]]  # sigma_x
SIGMA_Z = [[ONE, ZERO], [ZERO, neg(ONE)]]
SIGMA_Y = [[ZERO, neg(I)], [I, ZERO]]
AXES = [SIGMA_Z if i % 2 == 0 else SIGMA_Y for i in range(6)]
Q = [madd(mscale(THREE_FIFTHS, IDENTITY),
          mscale(FOUR_FIFTHS_I, axis)) for axis in AXES]


def link(direction, vertex):
    q = Q[direction]
    return q if ((vertex >> direction) & 1) == 0 else adj(q)


def audit():
    # Exact SU(2): Q_i^* Q_i=I and det(Q_i)=1.
    for q in Q:
        assert is_identity(mmul(adj(q), q))
        assert determinant(q) == ONE

    # R Q_i R^{-1}=Q_i^*, with R=R^{-1}=R^*.
    for q in Q:
        assert mmul(mmul(R, q), R) == adj(q)

    # Every oriented link obeys edge reversal and antipodal deck covariance.
    for v in range(64):
        for i in range(6):
            a = link(i, v)
            assert link(i, v ^ (1 << i)) == adj(a)
            assert link(i, v ^ 63) == mmul(mmul(R, a), R)

    # The connection is genuinely non-Abelian: one z-axis and one y-axis
    # generator have a nonzero exact commutator.
    commutator = [
        [sub(mmul(Q[0], Q[1])[r][c], mmul(Q[1], Q[0])[r][c])
         for c in range(2)] for r in range(2)
    ]
    assert any(x != ZERO for row in commutator for x in row)

    return {
        "field": "Q6 rank-two SU(2) links over Q(i)",
        "vertices": 64,
        "directions": 6,
        "oriented_link_checks": 384,
        "SU2_unitarity_and_determinant": "EXACT_PASS",
        "edge_reversal": "EXACT_PASS",
        "deck_covariance_A_i(v+j)=R A_i(v) R^-1": "EXACT_PASS",
        "non_abelian_generators": "EXACT_PASS",
        "deck_involution": "j=(1,1,1,1,1,1), R=sigma_x",
        "arithmetic": "rational pairs; no floating point",
        "operator_consequence": (
            "By the rank-two deck-covariance theorem, [L_A,J_R]=0 exactly."
        ),
    }


if __name__ == "__main__":
    print(audit())
