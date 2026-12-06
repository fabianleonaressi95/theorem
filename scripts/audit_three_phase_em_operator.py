#!/usr/bin/env python3
"""Exact audit of the balanced three-phase line-difference operator."""
from fractions import Fraction as F


def matmul(a, b):
    bt = tuple(zip(*b))
    return tuple(tuple(sum((x*y for x,y in zip(row,col)), F(0))
                       for col in bt) for row in a)


def transpose(a):
    return tuple(zip(*a))


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def eye(n):
    return tuple(tuple(F(int(i == j)) for j in range(n)) for i in range(n))


def msub(a, b):
    return tuple(tuple(x-y for x,y in zip(ra,rb)) for ra,rb in zip(a,b))


def mscale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def audit():
    one = ((F(1),), (F(1),), (F(1),))
    J = tuple(tuple(F(1) for _ in range(3)) for _ in range(3))
    I = eye(3)
    P0 = mscale(F(1,3), J)
    P2 = msub(I, P0)
    B = (
        (F(1), F(-1), F(0)),
        (F(0), F(1), F(-1)),
        (F(-1), F(0), F(1)),
    )
    BtB = matmul(transpose(B), B)
    assert matmul(B, one) == ((F(0),), (F(0),), (F(0),))
    assert BtB == mscale(F(3), P2)

    A = msub(J, I)
    assert matmul(A, P2) == mscale(F(-1), P2)
    assert trace(matmul(A, P2)) == F(-2)
    assert trace(matmul(BtB, P2)) == F(6)

    # Exact Taylor/interpolation polynomial data for f(x)=1/2+x/120+x^2/240.
    def f(x):
        return F(1,2) + x/F(120) + x*x/F(240)
    assert f(0) == F(1,2)
    assert f(1) == F(41,80)
    assert f(2) == F(8,15)
    assert f(2)-2*f(1)+f(0) == F(1,120)
    assert 3*120 == 360
    print("Three-phase EM operator audit: PASS")
    print("  B^T B = 3 P2 exactly")
    print("  tr((J-I)P2) = -2 (graph trace)")
    print("  tr(B^T B P2) = 6 (physical difference Gram trace)")
    print("  f(0), f(1), f(2) and second difference exact")


if __name__ == "__main__":
    audit()
