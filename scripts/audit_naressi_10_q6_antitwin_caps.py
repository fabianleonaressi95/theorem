#!/usr/bin/env python3
"""Exact finite audit for the Q6 J(g)=g xor 7 involution and cap-level warnings."""
from itertools import product

N = 64
J_MASK = 7
SUPPORT = {0, 1, 2}

def J(g: int) -> int:
    return g ^ J_MASK

def neighbors(g: int) -> set[int]:
    return {g ^ (1 << i) for i in range(6)}

# Vertex involution and graph automorphism.
assert all(0 <= g < N and J(J(g)) == g and J(g) != g for g in range(N))
assert all({J(h) for h in neighbors(g)} == neighbors(J(g)) for g in range(N))
orbits = {tuple(sorted((g, J(g)))) for g in range(N)}
assert len(orbits) == 32

# Ordinary-graph anti-twin condition fails: the two degree-six
# neighbourhoods cannot cover the 62 other vertices exactly once.
g, h = 0, J(0)
assert len(neighbors(g)) == len(neighbors(h)) == 6
assert len(neighbors(g) | neighbors(h)) <= 12 < 62
assert any(w not in (g, h) and w not in neighbors(g) and w not in neighbors(h)
           for w in range(N))

# Cubical cells are encoded by (free-coordinate mask, fixed-coordinate values).
# A cell is setwise preserved iff every flipped coordinate is free.
fixed_cells = []
for free_mask in range(1 << 6):
    fixed_positions = [i for i in range(6) if not (free_mask >> i) & 1]
    for values in product((0, 1), repeat=len(fixed_positions)):
        fixed = dict(zip(fixed_positions, values))
        preserved = all((free_mask >> i) & 1 for i in SUPPORT)
        if preserved:
            fixed_cells.append((free_mask, fixed))

# There are 2^3 = 8 invariant 3-cubes, one for each assignment
# of the remaining three fixed coordinates. Reflection in all three
# free coordinates fixes the geometric centre of each such cube.
invariant_3_cubes = [c for c in fixed_cells if c[0].bit_count() == 3]
assert len(invariant_3_cubes) == 8

print("PASS: J is a fixed-point-free involution on 64 vertices (32 pairs).")
print("PASS: J preserves all Q6 edges.")
print("PASS: ordinary-graph anti-twin condition fails (degree/union obstruction).")
print("PASS: 8 setwise invariant 3-cubes contain geometric fixed centres.")
print("OPEN: signed anti-twin equations and equivariant extension over the three cap systems.")
