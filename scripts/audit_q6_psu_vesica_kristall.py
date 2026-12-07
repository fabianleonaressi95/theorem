#!/usr/bin/env python3
"""Exact algebraic audit for the Q6–PSU central/relative bridge.

This checks identities only. It does not identify FEEC eigenspaces with
physical PSU fields, nor establish a Lorentzian solution.
"""
from fractions import Fraction
from itertools import product
from math import isclose, sqrt


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def close_vec(x, y, tol=1e-12):
    return all(isclose(float(a), float(b), abs_tol=tol) for a, b in zip(x, y))


def audit_hadamard_q6():
    states = list(product((-1, 1), repeat=6))
    assert len(states) == 64
    for s in states:
        a, b = s[:3], s[3:]
        c = scale(1 / sqrt(2), add(a, b))
        r = scale(1 / sqrt(2), sub(a, b))
        assert isclose(dot(a, a) + dot(b, b), 6.0)
        assert isclose(dot(c, c) + dot(r, r), 6.0)
        a_back = scale(1 / sqrt(2), add(c, r))
        b_back = scale(1 / sqrt(2), sub(c, r))
        assert close_vec(a_back, a) and close_vec(b_back, b)
    return len(states)


def audit_psu_linear_law():
    # A1 = A2 + A3 is preserved by central/relative sum and difference.
    samples = [
        ((Fraction(3), Fraction(2), Fraction(1)),
         (Fraction(5), Fraction(3), Fraction(2))),
        ((Fraction(7, 3), Fraction(4, 3), Fraction(1)),
         (Fraction(11, 5), Fraction(6, 5), Fraction(1))),
    ]
    for ac, ar in samples:
        assert ac[0] == ac[1] + ac[2]
        assert ar[0] == ar[1] + ar[2]
        plus, minus = add(ac, ar), sub(ac, ar)
        assert plus[0] == plus[1] + plus[2]
        assert minus[0] == minus[1] + minus[2]
        # Inverse transform also preserves the two linear constraints.
        ac_back = scale(Fraction(1, 2), add(plus, minus))
        ar_back = scale(Fraction(1, 2), sub(plus, minus))
        assert ac_back == ac and ar_back == ar
    return len(samples)


def audit_toroidal_triplet():
    # Exact classical Vesica parameter R/r = 1/2.
    r = Fraction(2)
    R = Fraction(1)
    A1 = 1 / r
    A2 = 1 / (R + r)
    A3 = R / (r * (R + r))
    assert A1 == A2 + A3
    assert (A1 / A3, A2 / A3, A3 / A3) == (Fraction(3), Fraction(2), Fraction(1))
    assert R < r
    return A1, A2, A3


def audit_silver_recurrence():
    # Companion matrix [[2,1],[1,0]] has characteristic polynomial
    # lambda^2 - 2 lambda - 1; positive root 1+sqrt(2).
    delta = 1 + sqrt(2)
    assert isclose(delta * delta, 2 * delta + 1, rel_tol=1e-14)
    return delta


def main():
    n = audit_hadamard_q6()
    m = audit_psu_linear_law()
    triplet = audit_toroidal_triplet()
    delta = audit_silver_recurrence()
    print(f"PASS: Q6 states audited = {n}")
    print(f"PASS: PSU central/relative linear-law samples = {m}")
    print(f"PASS: toroidal triplet (A1,A2,A3) = {triplet}")
    print(f"PASS: silver recurrence root = {delta:.12f}")
    print("SCOPE: exact algebraic identities; no physical identification claimed")


if __name__ == "__main__":
    main()
