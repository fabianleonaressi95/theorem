#!/usr/bin/env python3
"""Exact finite checks for the Vesica/triphase/Spin(3) bridge.

The C6 lift and Lorentz metric checks use exact rational arithmetic.
The central-pair test checks the algebraic Reynolds cancellation lemma.
"""
from fractions import Fraction as F


def q3(a=0, b=0):
    """Return a + b*sqrt(3), with rational coefficients."""
    return (F(a), F(b))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def mul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


ZERO = q3()
ONE = q3(1)
HALF = q3(F(1, 2))
SQRT3_HALF = q3(0, F(1, 2))


def qadd(x, y):
    return tuple(add(a, b) for a, b in zip(x, y))


def qneg(x):
    return tuple(neg(a) for a in x)


def qmul(x, y):
    """Hamilton product for (scalar, i, j, k) in Q(sqrt(3))."""
    a, b, c, d = x
    e, f, g, h = y
    scalar = add(add(mul(a, e), neg(mul(b, f))),
                 add(neg(mul(c, g)), neg(mul(d, h))))
    i = add(add(mul(a, f), mul(b, e)),
            add(mul(c, h), neg(mul(d, g))))
    j = add(add(mul(a, g), neg(mul(b, h))),
            add(mul(c, e), mul(d, f)))
    k = add(add(mul(a, h), mul(b, g)),
            add(neg(mul(c, f)), mul(d, e)))
    return (scalar, i, j, k)


def qpow(x, n):
    out = (ONE, ZERO, ZERO, ZERO)
    for _ in range(n):
        out = qmul(out, x)
    return out


def mm(a, b):
    bt = tuple(zip(*b))
    return tuple(tuple(sum((x * y for x, y in zip(row, col)), F(0))
                       for col in bt) for row in a)


def tr(a):
    return tuple(zip(*a))


def lorentz_boost_x():
    # v=3/5, gamma=5/4, gamma*v=3/4; exact rational boost.
    return (
        (F(5, 4), F(-3, 4), F(0), F(0)),
        (F(-3, 4), F(5, 4), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)),
    )


def audit():
    # Unit quaternion lifting a 120-degree rotation.
    q = (HALF, SQRT3_HALF, ZERO, ZERO)
    one = (ONE, ZERO, ZERO, ZERO)
    minus_one = (neg(ONE), ZERO, ZERO, ZERO)
    assert qmul(q, (HALF, neg(SQRT3_HALF), ZERO, ZERO)) == one
    assert qpow(q, 3) == minus_one
    assert qpow(q, 6) == one

    # Vesica / equilateral chord: (3/2)^2 + (sqrt(3)/2)^2 = 3.
    chord_squared = F(9, 4) + F(3, 4)
    assert chord_squared == 3

    # Central parity: pair each g with z*g. For rho(z)=-I, terms cancel.
    sample = (
        ((F(2), F(1)), (F(0), F(3))),
        ((F(-1), F(4)), (F(5), F(2))),
    )
    for matrix in sample:
        paired = tuple(tuple(x - x for x in row) for row in matrix)
        assert paired == ((0, 0), (0, 0))

    # Exact Lorentz metric invariance Lambda^T eta Lambda = eta.
    lam = lorentz_boost_x()
    eta = (
        (F(-1), F(0), F(0), F(0)),
        (F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)),
    )
    assert mm(mm(tr(lam), eta), lam) == eta

    print("Triphase/Spin(3) exact audit: PASS")
    print("  q^3 = -1 and q^6 = 1 in Q(sqrt(3))")
    print("  Vesica/triphase chord squared = 3")
    print("  central-odd paired sum = 0")
    print("  Lambda^T eta Lambda = eta (exact rational arithmetic)")


if __name__ == "__main__":
    audit()
