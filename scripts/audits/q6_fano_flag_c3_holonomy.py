#!/usr/bin/env python3
"""Exact Fano-flag C3 equilibrium and line-channel holonomy audit.

All angles are encoded as elements of Z/3Z, i.e. multiples of 2*pi/3.
No floating-point arithmetic is used.
"""
from collections import Counter
import json

POINTS = tuple(range(7))
LINES = tuple(range(7))
DIFFERENCE_SET = (0, 1, 3)
PHASE = {0: 0, 1: 1, 3: 2}


def line_points(line):
    return tuple((line + d) % 7 for d in DIFFERENCE_SET)


def incident_lines(point):
    return tuple(i for i in LINES if (point - i) % 7 in DIFFERENCE_SET)


def intersection(i, j):
    if i == j:
        raise ValueError("Distinct lines required")
    found = []
    for d in DIFFERENCE_SET:
        p = (i + d) % 7
        for e in DIFFERENCE_SET:
            if (j + e) % 7 == p:
                found.append((p, d, e))
    assert len(found) == 1, (i, j, found)
    return found[0]


TRANSPORT = {}
for i in LINES:
    for j in LINES:
        if i != j:
            _, d_i, d_j = intersection(i, j)
            TRANSPORT[i, j] = (PHASE[d_j] - PHASE[d_i]) % 3

for i in LINES:
    for j in LINES:
        if i != j:
            assert (TRANSPORT[i, j] + TRANSPORT[j, i]) % 3 == 0

line_balance = {}
for i in LINES:
    points = line_points(i)
    exponents = tuple(PHASE[d] for d in DIFFERENCE_SET)
    assert sorted(exponents) == [0, 1, 2]
    line_balance[i] = {
        "points": points,
        "phase_exponents_mod3": exponents,
        "balanced": True,
    }

point_holonomy = {}
for p in POINTS:
    inc = incident_lines(p)
    assert len(inc) == 3, (p, inc)
    i, j, k = inc
    h = (TRANSPORT[i, j] + TRANSPORT[j, k] + TRANSPORT[k, i]) % 3
    assert h == 0, (p, inc, h)
    point_holonomy[p] = {
        "incident_lines": inc,
        "holonomy_exponent_mod3": h,
    }

triangles = []
for i in LINES:
    for j in range(i + 1, 7):
        for k in range(j + 1, 7):
            h = (
                TRANSPORT[i, j]
                + TRANSPORT[j, k]
                + TRANSPORT[k, i]
            ) % 3
            p_ij = intersection(i, j)[0]
            p_jk = intersection(j, k)[0]
            p_ki = intersection(k, i)[0]
            concurrent = p_ij == p_jk == p_ki
            if concurrent:
                assert h == 0
            triangles.append({
                "lines": (i, j, k),
                "intersection_points": (p_ij, p_jk, p_ki),
                "concurrent": concurrent,
                "holonomy_exponent_mod3": h,
            })

assert len(triangles) == 35
holonomy_counts = Counter(t["holonomy_exponent_mod3"] for t in triangles)
concurrency_counts = Counter(
    (t["concurrent"], t["holonomy_exponent_mod3"]) for t in triangles
)
assert holonomy_counts == Counter({0: 14, 1: 7, 2: 14})
assert concurrency_counts == Counter({
    (True, 0): 7,
    (False, 0): 7,
    (False, 1): 7,
    (False, 2): 14,
})

cycle_rank = 21 - 7 + 1
assert cycle_rank == 15

result = {
    "status": "EXACT_CERTIFICATE",
    "field": "Z/3Z angle exponents; rotations are multiples of 2*pi/3",
    "fano_difference_set": DIFFERENCE_SET,
    "counts": {
        "points": 7,
        "lines": 7,
        "flags": 21,
        "line_intersection_graph_vertices": 7,
        "line_intersection_graph_edges": 21,
        "line_intersection_graph_cycle_rank": cycle_rank,
        "line_local_balances": 7,
        "point_star_holonomies": 7,
        "line_graph_triangles": 35,
    },
    "line_local_balances": line_balance,
    "point_star_holonomies": point_holonomy,
    "triangle_holonomy_exponents_mod3": dict(sorted(holonomy_counts.items())),
    "triangle_class_counts": {
        f"concurrent={c},holonomy={h}": n
        for (c, h), n in sorted(concurrency_counts.items())
    },
    "interpretation": {
        "local_equilibrium": "all seven Fano lines balance exactly as 1+omega+omega^2=0",
        "point_star_transport": "all seven three-line point-star holonomies are identity",
        "global_transport": "the induced connection on the line-intersection K7 is not flat",
        "curvature_caveat": "triangle holonomy is a discrete loop invariant of this chosen line-channel connection, not yet Cartan curvature on Q6 or a physical foam",
    },
}

print(json.dumps(result, indent=2))
