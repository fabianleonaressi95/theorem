#!/usr/bin/env python3
"""Exact reconstruction of Example 5.3 on the heptagonal bipyramid.

Requires SymPy. This script uses exact integers/rational rank; no floating point.
"""
import sympy as sp

q = [1, 6, 11, 8, 11, 6, 1]
qA = qB = 3
# Vertex columns: A, B, v0,...,v6
# Edge rows/columns: e0..e6, a0..a6, b0..b6
D0 = sp.zeros(21, 9)
for i in range(7):
    j = (i + 1) % 7
    # e_i = [v_i,v_{i+1}]
    D0[i, 2 + i] = -q[j]
    D0[i, 2 + j] = q[i]
    # a_i = [A,v_i], b_i = [B,v_i]
    D0[7 + i, 0] = -q[i]
    D0[7 + i, 2 + i] = qA
    D0[14 + i, 1] = -q[i]
    D0[14 + i, 2 + i] = qB

# Face rows: U0..U6, L0..L6
D1 = sp.zeros(14, 21)
for i in range(7):
    j = (i + 1) % 7
    # U_i = [A,v_i,v_{i+1}], boundary e_i + a_i - a_{i+1}
    D1[i, i] = qA
    D1[i, 7 + i] = q[j]
    D1[i, 7 + j] = -q[i]
    # L_i = [B,v_{i+1},v_i], boundary -e_i - b_i + b_{i+1}
    D1[7 + i, i] = -qB
    D1[7 + i, 14 + i] = -q[j]
    D1[7 + i, 14 + j] = q[i]

assert D0.shape == (21, 9)
assert D1.shape == (14, 21)
assert D1 * D0 == sp.zeros(14, 9)
r0 = D0.rank()
r1 = D1.rank()
betti = (9 - r0, 21 - r0 - r1, 14 - r1)
assert (r0, r1) == (8, 13)
assert betti == (1, 0, 1)

print("shape(D0), shape(D1):", D0.shape, D1.shape)
print("D1*D0 = 0: exact")
print("ranks:", r0, r1)
print("Betti dimensions:", betti)
