#!/usr/bin/env python3
"""Edge-geometry audit for the explicit Q6 -> S^2 sampling map.

All incidence, dot-product, and squared-cosine data are exact integers or
fractions. Central angles are reported numerically via acos only at output.
"""
from itertools import product
from fractions import Fraction
from math import acos, sqrt, pi

SIGNS = list(product((-1, 1), repeat=6))
COLUMNS = (
    (1, -2, 1), (-1, -2, -1), (-3, 0, -3),
    (-2, 1, 1), (1, 1, 1), (-3, -1, 3),
)

def image(s):
    return tuple(sum(s[i] * COLUMNS[i][j] for i in range(6))
                 for j in range(3))

V = [image(s) for s in SIGNS]
assert all(v != (0, 0, 0) for v in V)
index = {s: i for i, s in enumerate(SIGNS)}
by_direction = {i: [] for i in range(6)}

for i, s in enumerate(SIGNS):
    for k in range(6):
        if s[k] == -1:  # count each undirected Q6 edge exactly once
            t = list(s)
            t[k] = 1
            j = index[tuple(t)]
            a, b = V[i], V[j]
            dot = sum(x*y for x, y in zip(a, b))
            na = sum(x*x for x in a)
            nb = sum(x*x for x in b)
            cos2 = Fraction(dot*dot, na*nb)
            by_direction[k].append((dot, na, nb, cos2))

assert sum(map(len, by_direction.values())) == 192
assert all(len(by_direction[k]) == 32 for k in range(6))

print("PASS: exactly 192 undirected Q6 edges, 32 in each coordinate direction.")
for k in range(6):
    rows = by_direction[k]
    angles = [acos(max(-1.0, min(1.0, d/sqrt(na*nb))))
              for d, na, nb, _ in rows]
    print(
        f"direction {k}: min={min(angles):.12f} rad, "
        f"max={max(angles):.12f} rad, "
        f"distinct exact cos^2={len({r[3] for r in rows})}"
    )

all_angles = [
    acos(max(-1.0, min(1.0, d/sqrt(na*nb))))
    for rows in by_direction.values()
    for d, na, nb, _ in rows
]
print(f"overall: min={min(all_angles):.12f} rad, max={max(all_angles):.12f} rad")
print("Interpretation: the explicit antipodal sample is not an edge-length-preserving Q6 embedding.")
