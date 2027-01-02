#!/usr/bin/env python3
"""GEOM-NARESSI-06Y: deterministic B7 dual-graph cycle basis.

The edge-angle values below are orbit-level rounded values from T386.5.
They are NUMERIC inputs, not exact algebraic certificates.
"""
from math import pi

# Edge order: e0..e6, a0..a6, b0..b6.
N = 21
def unit(i):
    x = [0] * N
    x[i] = 1
    return x

E = [unit(i) for i in range(7)]
A = [unit(7+i) for i in range(7)]
B = [unit(14+i) for i in range(7)]

# Spanning tree: e0..e6 and a1..a6.
tree = [*range(7), *range(8, 14)]
chords = [7, *range(15, 21), 14]
assert len(tree) == 13 and len(set(tree)) == 13
assert len(chords) == 8 and not (set(tree) & set(chords))

def add(*vectors):
    return [sum(v[j] for v in vectors) for j in range(N)]

def neg(v):
    return [-x for x in v]

cycles = []
# gamma_A = a0 + a1 + ... + a6
cycles.append(add(*A))
# gamma_i = b_i + e_(i-1) + a_i - e_i, i=1,...,6
for i in range(1, 7):
    cycles.append(add(B[i], E[i-1], A[i], neg(E[i])))
# gamma_0 = b0 + e6 - (a1+...+a6) - e0
cycles.append(add(B[0], E[6], *[neg(A[i]) for i in range(1,7)], neg(E[0])))

assert len(cycles) == 8
# Every fundamental cycle contains its own unique chord with coefficient +1.
for j, chord in enumerate(chords):
    assert cycles[j][chord] == 1
    assert all(cycles[k][chord] == 0 for k in range(8) if k != j)

# Approximate orbit-level angles in radians, in the documented orientation.
alpha = [pi] * 7 + [-0.7504774294866516] * 7 + [-0.7504774294866516] * 7
omegas = [sum(c[i] * alpha[i] for i in range(N)) for c in cycles]

print("vertices=14 edges=21 tree_edges=13 chords=8 cycle_rank=8")
print("edge_order=e0..e6,a0..a6,b0..b6")
for name, vec, omega in zip(
    ["gamma_A"] + [f"gamma_{i}" for i in range(1,7)] + ["gamma_0"],
    cycles, omegas
):
    support = [i for i, x in enumerate(vec) if x]
    print(f"{name}: support={support} omega_rad={omega:.12f}")

assert abs(omegas[0] - 7*(-0.7504774294866516)) < 1e-10
for value in omegas[1:7]:
    assert abs(value - 2*(-0.7504774294866516)) < 1e-10
assert abs(omegas[7] - (-0.7504774294866516 - 6*(-0.7504774294866516))) < 1e-10
print("RESULT: GRAPH_CYCLE_BASIS_EXACT; HOLONOMY_ANGLES_NUMERIC")
