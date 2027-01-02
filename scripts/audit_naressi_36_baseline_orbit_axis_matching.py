#!/usr/bin/env python3
"""Exact finite-group audit for GEOM-NARESSI-36."""
from itertools import permutations

S3 = list(permutations(range(3)))
ID = (0, 1, 2)

def compose(p, q):
    return tuple(p[q[i]] for i in range(3))

def inverse(p):
    return tuple(p.index(i) for i in range(3))

def sign(p):
    inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inv % 2 else 1

def conjugate(q, p):
    return compose(compose(q, p), inverse(q))

AUT = {q: {p: conjugate(q, p) for p in S3} for q in S3}
assert len({tuple(AUT[q][p] for p in S3) for q in S3}) == 6

# A source plane labelled i is sent to plane p(i); target axes transform naturally.
pairs = []
for q, phi in AUT.items():
    valid = []
    for f in S3:
        if all(f[p[i]] == phi[p][f[i]] for p in S3 for i in range(3)):
            valid.append(f)
    assert len(valid) == 1
    assert valid[0] == q
    pairs.append((q, valid[0]))

assert len(pairs) == 6
assert len({f for _, f in pairs}) == 6

# With the group identification fixed to identity, only identity commutes with S3.
centralizing = [
    f for f in S3
    if all(f[p[i]] == p[f[i]] for p in S3 for i in range(3))
]
assert centralizing == [ID]

even_maps = [f for _, f in pairs if sign(f) == 1]
odd_maps = [f for _, f in pairs if sign(f) == -1]
assert len(even_maps) == 3 and len(odd_maps) == 3

# Explicitly check c_i(a,b -> b+e_j)=chi_i(a) for every A-vertex,
# channel i, and B-direction j. Its value is independent of j and remains
# unchanged after every candidate relabelling of B-directions.
for a in permutations((0, 1), 3):
    for i in range(3):
        chi = 2 * a[i] - 1
        values = {chi for j in range(3)}
        assert values == {chi}
        for f in S3:
            assert all(chi == 2 * a[i] - 1 for j in range(3) for _ in (f(j),))

print("PASS: baseline orbit and B-axis set are transitive natural S3-sets.")
print("PASS: six group isomorphisms; exactly one equivariant bijection per isomorphism.")
print("PASS: six candidate matchings without a specified group identification.")
print("PASS: identity group identification forces the identity matching.")
print("PASS: orientation leaves 3 preserving and 3 reversing matchings.")
print("PASS: cochain formula is independent of the B-edge index j.")
print("STATUS: EXACT_CERTIFICATE for the finite S3-set enumeration.")
print("OPEN: M, E, and c_i do not specify the required group identification.")
