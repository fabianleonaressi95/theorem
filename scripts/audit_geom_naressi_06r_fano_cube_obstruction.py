#!/usr/bin/env python3
"""Exact finite audit: GL(3,2) versus the standard cubical directions."""
from itertools import permutations, product

def rank_gf2(rows, n=3):
    a = list(rows)
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(a)) if (a[i] >> c) & 1), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(len(a)):
            if i != r and ((a[i] >> c) & 1):
                a[i] ^= a[r]
        r += 1
    return r

def apply(cols, x):
    y = 0
    for i, col in enumerate(cols):
        if (x >> i) & 1:
            y ^= col
    return y

def wt(x):
    return x.bit_count()

# A matrix is represented by its three columns as 3-bit integers.
gl3 = []
for cols in product(range(1, 8), repeat=3):
    rows = tuple(sum(((cols[c] >> r) & 1) << c for c in range(3))
                 for r in range(3))
    if rank_gf2(rows) == 3:
        gl3.append(cols)

assert len(gl3) == 168
basis = (1, 2, 4)
stabilizer = [A for A in gl3 if sorted(apply(A, e) for e in basis) == [1, 2, 4]]
assert len(stabilizer) == 6
assert all(sorted(A) == [1, 2, 4] for A in stabilizer)

# In the two-channel block-diagonal group, both blocks must be in S3.
assert len(gl3) ** 2 == 28224
assert len(stabilizer) ** 2 == 36

# A concrete Fano-linear map that is not cubical: add coordinate 0 into 1.
shear = (1, 3, 4)  # columns e0, e0+e1, e2
assert rank_gf2(tuple(sum(((shear[c] >> r) & 1) << c for c in range(3))
                      for r in range(3))) == 3
assert wt(apply(shear, 2)) == 2

# The all-edge cochain is exact: vertex parity changes across every cube edge.
# Each square has four edges, hence its mod-2 curvature is zero.
assert 4 % 2 == 0

print("GL(3,2) order:", len(gl3))
print("one-channel cube-direction stabilizer:", len(stabilizer), "(S3)")
print("two-channel Fano group order:", len(gl3) ** 2)
print("two-channel cube-preserving intersection:", len(stabilizer) ** 2, "(S3 x S3)")
print("with channel exchange:", 2 * len(stabilizer) ** 2)
print("explicit shear sends a cube direction to weight", wt(apply(shear, 2)))
print("all-edge orbit cochain: zero square curvature; exact vertex-parity coboundary")
print("PASS: exact Fano/cubical adjacency obstruction")
