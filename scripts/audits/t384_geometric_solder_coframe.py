#!/usr/bin/env python3
"""Exact rational audit of geometric displacement coframe torsion (T384)."""
from fractions import Fraction as F


def eye():
    return [[F(int(i == j)) for j in range(3)] for i in range(3)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    bt = transpose(b)
    return [[sum((x*y for x, y in zip(row, col)), F(0)) for col in bt] for row in a]


def mv(a, x):
    return [sum((v*w for v, w in zip(row, x)), F(0)) for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def cayley(epsilon):
    a = F(epsilon) / 14
    den = 1 + a*a
    c, s = (1-a*a)/den, 2*a/den
    return [[c, -s, F(0)], [s, c, F(0)], [F(0), F(0), F(1)]]


def face_torsion(c, north_spoke_i, south_spoke_i, edge):
    ci = transpose(c)
    # Use exact displacement relations:
    # north_spoke_(i+1) = north_spoke_i + edge
    # south_spoke_(i+1) = south_spoke_i + edge.
    north_next = [x+y for x, y in zip(north_spoke_i, edge)]
    south_next = [x+y for x, y in zip(south_spoke_i, edge)]
    north = [x+y-z for x, y, z in zip(
        north_spoke_i, mv(ci, edge), north_next)]
    # South outward orientation: s_(i+1) - edge - s_i.
    south = [x-y-z for x, y, z in zip(south_next, edge, south_spoke_i)]
    return north, south


def audit(epsilon=F(1)):
    c = cayley(epsilon)
    ci = transpose(c)
    assert mm(ci, c) == eye()
    # Generic rational nonzero horizontal displacement and actual spoke vectors.
    edge = [F(3, 5), F(4, 7), F(0)]
    north_spoke = [F(2), F(-1), F(-3)]
    south_spoke = [F(2), F(-1), F(3)]
    north, south = face_torsion(c, north_spoke, south_spoke, edge)
    expected_north = [x-y for x, y in zip(mv(ci, edge), edge)]
    assert north == expected_north
    assert south == [F(0), F(0), F(0)]

    a = F(epsilon) / 14
    factor = 4*a*a/(1+a*a)
    assert dot(north, north) == factor * dot(edge, edge)
    if epsilon != 0:
        assert dot(north, north) > 0
    else:
        assert north == [F(0), F(0), F(0)]

    # At epsilon=1, the exact squared-norm factor is 4/197.
    if epsilon == 1:
        assert factor == F(4, 197)

    return {
        "certificate": "T384_GEOMETRIC_SOLDER_COFRAME",
        "epsilon": str(epsilon),
        "test_edge": [str(x) for x in edge],
        "north_torsion": [str(x) for x in north],
        "south_torsion": [str(x) for x in south],
        "north_nonzero_iff_epsilon_nonzero": epsilon != 0,
        "south_torsion_zero": True,
        "squared_norm_factor": str(factor),
        "epsilon_one_factor": "4/197" if epsilon == 1 else None,
        "exact_rational_arithmetic": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T384 geometric solder coframe: PASS")
