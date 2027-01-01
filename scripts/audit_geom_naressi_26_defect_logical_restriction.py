#!/usr/bin/env python3
"""Exact restriction of PR #2014 Q6 Z2 edge cocycle to PR #2013 logical fibre.

Coordinate order: (x1,x2,x3,x4,x5,x0).
Active Majorana occupations: (x4,x5,x0).
"""
from itertools import product

ZERO = (0, 0, 0, 0, 0, 0)
DEFECT_EDGE = (ZERO, (1, 0, 0, 0, 0, 0))
SPECTATOR_LOOP = (
    (0, 0, 0), (1, 0, 0), (1, 1, 0),
    (1, 1, 1), (0, 1, 1), (0, 0, 1), (0, 0, 0),
)


def parity_pf(v):
    """Eigenvalue of Pf=i^3 gamma_1...gamma_6=-Z4 Z5 Z0."""
    return -1 if sum(v[3:6]) % 2 == 0 else 1


def edge_key(u, v):
    return tuple(sorted((u, v)))


def edge_sign(u, v):
    return -1 if edge_key(u, v) == edge_key(*DEFECT_EDGE) else 1


def translated_cycle(active):
    assert len(active) == 3
    return tuple(s + active for s in SPECTATOR_LOOP)


def wilson(cycle):
    out = 1
    for u, v in zip(cycle, cycle[1:]):
        assert sum(a != b for a, b in zip(u, v)) == 1
        out *= edge_sign(u, v)
    return out


def audit():
    active_states = list(product((0, 1), repeat=3))
    pf_plus = [q for q in active_states if -1 if False else True]
    # Explicit parity convention: Pf=+1 iff active occupation is odd.
    pf_plus = [q for q in active_states if sum(q) % 2 == 1]
    assert len(pf_plus) == 4

    # All spectator edges in the selected parity sector avoid the sole defect edge.
    for q in pf_plus:
        cycle = translated_cycle(q)
        assert all(parity_pf(v) == 1 for v in cycle)
        assert wilson(cycle) == 1

    # PR #2013 logical fibre: x4=0, Pf=+1 -> active states 010 and 001.
    logical_basis = ((0, 1, 0), (0, 0, 1))
    logical_holonomies = tuple(wilson(translated_cycle(q)) for q in logical_basis)
    assert logical_holonomies == (1, 1)
    U_log = ((logical_holonomies[0], 0), (0, logical_holonomies[1]))
    assert U_log == ((1, 0), (0, 1))

    # Opposite parity, x4=0: active states 000 and 011.
    opposite_basis = ((0, 0, 0), (0, 1, 1))
    opposite_holonomies = tuple(wilson(translated_cycle(q)) for q in opposite_basis)
    assert opposite_holonomies == (-1, 1)
    U_opposite = ((-1, 0), (0, 1))

    # The defect edge itself lies entirely outside Pf=+1.
    assert parity_pf(DEFECT_EDGE[0]) == -1
    assert parity_pf(DEFECT_EDGE[1]) == -1

    print("GEOM-NARESSI-26 EXACT_RESTRICTION PASS")
    print("Pf=+1 active configurations:", pf_plus)
    print("x4=0 logical basis (010,001) Wilson:", logical_holonomies)
    print("U_log =", U_log)
    print("X_M -> X_M; Z_M -> Z_M")
    print("opposite-parity x4=0 basis (000,011) Wilson:", opposite_holonomies)
    print("U_opposite =", U_opposite)
    print("defect edge is outside Pf=+1 logical sector")
    print("No physical Pin/Spin or Möbiuson identification is claimed")


if __name__ == "__main__":
    audit()
