#!/usr/bin/env python3
"""Exact quaternion witness for the noncommutative Pappus configuration.

Points are right homogeneous columns, lines are left rows, and incidence
is l1*x + l2*y + l3*z == 0. Only exact integer quaternion arithmetic is used.
"""


class Q:
    def __init__(self, a=0, b=0, c=0, d=0):
        self.v = (a, b, c, d)

    def __add__(self, other):
        return Q(*(x + y for x, y in zip(self.v, other.v)))

    def __neg__(self):
        return Q(*(-x for x in self.v))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b, c, d = self.v
        e, f, g, h = other.v
        return Q(
            a*e - b*f - c*g - d*h,
            a*f + b*e + c*h - d*g,
            a*g - b*h + c*e + d*f,
            a*h + b*g - c*f + d*e,
        )

    def __eq__(self, other):
        return isinstance(other, Q) and self.v == other.v

    def __repr__(self):
        return f"Q{self.v}"


ZERO, ONE = Q(), Q(1)
I, J, K = Q(0, 1), Q(0, 0, 1), Q(0, 0, 0, 1)


def incidence(line, point):
    return line[0]*point[0] + line[1]*point[1] + line[2]*point[2]


def on(line, point):
    return incidence(line, point) == ZERO


def audit():
    a, b = I, J
    ab, ba = a*b, b*a

    A1 = (ONE, ZERO, ZERO)
    A2 = (ZERO, ONE, ZERO)
    A3 = (ZERO, ZERO, ONE)
    B3 = (ONE, ONE, ONE)

    L_A1B3 = (ZERO, ONE, -ONE)
    L_A2B3 = (ONE, ZERO, -ONE)
    L_A3B3 = (ONE, -ONE, ZERO)

    C2 = (a, ONE, ONE)
    C1 = (ONE, b, ONE)

    L_A3C2 = (ONE, -a, ZERO)
    L_A3C1 = (b, -ONE, ZERO)
    L_A1C1 = (ZERO, ONE, -b)
    L_A2C2 = (ONE, ZERO, -a)

    B1 = (ab, b, ONE)
    B2 = (a, ba, ONE)

    L_A1B2 = (ZERO, ONE, -ba)
    L_A2B1 = (ONE, ZERO, -ab)
    C3 = (ab, ba, ONE)

    # Initial frame and chosen points.
    assert on(L_A1B3, A1) and on(L_A1B3, B3) and on(L_A1B3, C2)
    assert on(L_A2B3, A2) and on(L_A2B3, B3) and on(L_A2B3, C1)
    assert on(L_A3B3, A3) and on(L_A3B3, B3)

    # B1 = A1C1 intersect A3C2; B2 = A2C2 intersect A3C1.
    assert on(L_A1C1, A1) and on(L_A1C1, C1) and on(L_A1C1, B1)
    assert on(L_A3C2, A3) and on(L_A3C2, C2) and on(L_A3C2, B1)
    assert on(L_A2C2, A2) and on(L_A2C2, C2) and on(L_A2C2, B2)
    assert on(L_A3C1, A3) and on(L_A3C1, C1) and on(L_A3C1, B2)

    # C3 = A1B2 intersect A2B1.
    assert on(L_A1B2, A1) and on(L_A1B2, B2) and on(L_A1B2, C3)
    assert on(L_A2B1, A2) and on(L_A2B1, B1) and on(L_A2B1, C3)

    residual = incidence(L_A3B3, C3)
    assert ab == K
    assert ba == -K
    assert residual == Q(0, 0, 0, 2)
    assert residual != ZERO
    assert not on(L_A3B3, C3)

    return {
        "ab": ab.v,
        "ba": ba.v,
        "residual_ab_minus_ba": residual.v,
        "all_constructed_incidences": "PASS",
        "pappus_closure": "FAIL as expected over H",
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    print(audit())
