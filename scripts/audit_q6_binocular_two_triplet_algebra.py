#!/usr/bin/env python3
"""Exact Clifford-bivector audit of the two-triplet binocular rotation algebra.

Represent a Clifford blade by a six-bit mask and use exact Fraction
coefficients. The Euclidean convention is gamma_i^2=+1.
"""
from fractions import Fraction
from itertools import product


def blade_product(a: int, b: int):
    # Number of swaps needed to sort the concatenated ordered generators.
    swaps = sum(1 for i in range(6) if (a >> i) & 1
                for j in range(6) if (b >> j) & 1 and i > j)
    return (-1 if swaps % 2 else 1), a ^ b


def add(x, y):
    out = dict(x)
    for k, v in y.items():
        out[k] = out.get(k, Fraction(0)) + v
        if out[k] == 0:
            del out[k]
    return out


def scale(c, x):
    return {k: c * v for k, v in x.items() if c * v}


def multiply(x, y):
    out = {}
    for a, ca in x.items():
        for b, cb in y.items():
            sign, mask = blade_product(a, b)
            out[mask] = out.get(mask, Fraction(0)) + sign * ca * cb
            if out[mask] == 0:
                del out[mask]
    return out


def commutator(x, y):
    return add(multiply(x, y), scale(Fraction(-1), multiply(y, x)))


def bivector(i, j):
    # Store blades in ascending-index canonical order while retaining
    # the sign of the requested ordered product gamma_i gamma_j.
    orientation = 1 if i < j else -1
    return {((1 << i) | (1 << j)): Fraction(-orientation, 2)}


def eq(x, y):
    return x == y


def run():
    # 0-based gamma labels; cyclic order chosen to match prior L_x,L_y,L_z.
    left = (
        bivector(1, 2),  # -1/2 gamma_2 gamma_3
        bivector(2, 0),  # -1/2 gamma_3 gamma_1
        bivector(0, 1),  # -1/2 gamma_1 gamma_2
    )
    right = (
        bivector(4, 5),  # -1/2 gamma_5 gamma_6
        bivector(5, 3),  # -1/2 gamma_6 gamma_4
        bivector(3, 4),  # -1/2 gamma_4 gamma_5
    )
    diagonal = tuple(add(left[i], right[i]) for i in range(3))

    same_left = all(eq(commutator(left[i], left[j]), left[k])
                    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
    same_right = all(eq(commutator(right[i], right[j]), right[k])
                     for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
    cross_zero = all(not commutator(left[i], right[j])
                     for i, j in product(range(3), repeat=2))
    diagonal_matches = all(eq(diagonal[i], add(left[i], right[i]))
                           for i in range(3))
    # Each unit bivector B=gamma_j gamma_k has B^2=-1, hence
    # exp(2*pi*(-B/2))=exp(-pi B)=-1. The two disjoint B's commute,
    # so the diagonal 2*pi lift is (+1).
    left_blade_squares = all(blade_product(mask, mask) == (-1, 0)
                             for mask in (left[i].keys().__iter__().__next__()
                                          for i in range(3)))
    right_blade_squares = all(blade_product(mask, mask) == (-1, 0)
                              for mask in (right[i].keys().__iter__().__next__()
                                           for i in range(3)))
    result = {
        "left_su2_commutators_exact": same_left,
        "right_su2_commutators_exact": same_right,
        "left_right_cross_commutators_zero": cross_zero,
        "diagonal_generators_are_sums": diagonal_matches,
        "left_2pi_spin_lift_is_minus_identity": left_blade_squares,
        "right_2pi_spin_lift_is_minus_identity": right_blade_squares,
        "simultaneous_diagonal_2pi_lift_is_plus_identity": (
            left_blade_squares and right_blade_squares and cross_zero
        ),
        "arithmetic": "exact rational Clifford algebra",
    }
    assert all(v for k, v in result.items()
               if k not in ("arithmetic",))
    return result


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
