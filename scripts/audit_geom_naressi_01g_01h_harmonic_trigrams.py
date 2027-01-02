#!/usr/bin/env python3
"""Exact finite audit for GEOM-NARESSI-01G/01H trigram actions.

Uses only the Python standard library. It certifies the combinatorial V4,
the two regular orbits, and the A4/S4 permutation groups on each tetrad.
It does not attempt to certify projective incidence or Pappus.
"""
from itertools import permutations

T = tuple((a, b, c) for a in range(2) for b in range(2) for c in range(2))
H = {(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)}
T0 = {(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)}
T1 = {(1, 1, 1), (0, 0, 1), (0, 1, 0), (1, 0, 0)}


def xor(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def rotate(b):
    """U(b1,b2,b3) = (b3,b1,b2)."""
    return (b[2], b[0], b[1])


def swap12(b):
    """Swap the first two bit positions."""
    return (b[1], b[0], b[2])


def compose(p, q):
    """Permutation composition p after q, both tuples of image indices."""
    return tuple(p[q[i]] for i in range(len(p)))


def generated_group(generators, degree):
    identity = tuple(range(degree))
    group = {identity}
    frontier = [identity]
    while frontier:
        g = frontier.pop()
        for s in generators:
            h = compose(g, s)
            if h not in group:
                group.add(h)
                frontier.append(h)
    return group


def induced_permutation(points, action):
    ordered = tuple(sorted(points))
    index = {x: i for i, x in enumerate(ordered)}
    return tuple(index[action(x)] for x in ordered)


def audit_tetrad(orbit):
    translations = [
        induced_permutation(orbit, lambda x, h=h: xor(x, h))
        for h in sorted(H)
    ]
    rot = induced_permutation(orbit, rotate)
    transposition = induced_permutation(orbit, swap12)
    a4 = generated_group(translations + [rot], len(orbit))
    s4 = generated_group(translations + [rot, transposition], len(orbit))
    assert len(a4) == 12, len(a4)
    assert len(s4) == 24, len(s4)
    return len(a4), len(s4)


def run():
    assert len(T) == 8
    assert len(H) == 4
    assert all(xor(a, b) in H for a in H for b in H)
    assert all(xor(a, a) == (0, 0, 0) for a in H)

    # Each nonzero element of H is a double-bit flip and has order two.
    assert {sum(h) for h in H} == {0, 2}
    assert all(xor(h, h) == (0, 0, 0) for h in H)

    # The H-action has exactly two free, transitive orbits.
    for orbit in (T0, T1):
        assert len(orbit) == 4
        for x in orbit:
            assert {xor(x, h) for h in H} == orbit
            assert len({xor(x, h) for h in H}) == 4
    assert T0.isdisjoint(T1)
    assert T0 | T1 == set(T)

    # Exact rotation orientation under U(b1,b2,b3)=(b3,b1,b2).
    assert rotate((1, 1, 0)) == (0, 1, 1)
    assert rotate((0, 1, 1)) == (1, 0, 1)
    assert rotate((1, 0, 1)) == (1, 1, 0)
    assert rotate(rotate(rotate((1, 0, 0)))) == (1, 0, 0)
    assert {rotate(h) for h in H} == H

    groups = [audit_tetrad(T0), audit_tetrad(T1)]
    assert groups == [(12, 24), (12, 24)]
    return {
        "trigrams": 8,
        "V4_order": 4,
        "regular_orbits": 2,
        "orbit_size": 4,
        "A4_order_on_each_orbit": 12,
        "S4_order_on_each_orbit": 24,
        "rotation_cycle": "110 -> 011 -> 101 -> 110",
        "status": "PASS",
    }


if __name__ == "__main__":
    print(run())
