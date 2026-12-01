#!/usr/bin/env python3
"""Exact no-go audit for an equivariant 7-point quotient of the Z4^3 action.

The 64 binary hexagrams are encoded as Z4^3 by pairing bits.  The abstract
permutations A,B,C are those used in rgs_prism_rubik_z4_exact_audit.py.
This file does NOT identify them with legal moves of a physical Rubik cube.
"""
from collections import Counter, deque
from itertools import product

STATES = list(product(range(4), repeat=3))
INDEX = {s: i for i, s in enumerate(STATES)}
N = len(STATES)
ID = tuple(range(N))


def perm_from_map(f):
    return tuple(INDEX[f(*s)] for s in STATES)


def compose(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(N))


def inverse(p):
    out = [0] * N
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def order(p):
    q = ID
    for n in range(1, 10000):
        q = compose(p, q)
        if q == ID:
            return n
    raise AssertionError("order search bound exceeded")


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(N):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        lengths.append(length)
    return dict(sorted(Counter(lengths).items()))


A = perm_from_map(lambda x, y, z: (y, z, x))
B = perm_from_map(lambda x, y, z: ((-x) % 4, y, z))
C = perm_from_map(lambda x, y, z: ((x + 1) % 4, y, z))
gens = (A, B, C, inverse(A), inverse(B), inverse(C))

assert (order(A), order(B), order(C)) == (3, 2, 4)

# Exact closure of <A,B,C>.
group = {ID}
queue = deque([ID])
while queue:
    p = queue.popleft()
    for g in gens:
        h = compose(g, p)
        if h not in group:
            group.add(h)
            queue.append(h)

group_order = len(group)
assert group_order == 1536

# The action on Z4^3 is transitive.
orbit = {INDEX[(0, 0, 0)]}
frontier = deque(orbit)
while frontier:
    i = frontier.popleft()
    for g in gens:
        j = g[i]
        if j not in orbit:
            orbit.add(j)
            frontier.append(j)
assert len(orbit) == 64

# Equivariant image of a transitive G-set is a transitive G-set.
# A transitive action on 7 points would have orbit size 7, hence 7 | |G|.
# But 1536 = 2^9 * 3, so this is impossible.
assert group_order % 7 != 0

# The commutator [A,B] = A B A^-1 B^-1 is an involution.
comm = compose(compose(compose(A, B), inverse(A)), inverse(B))
comm_expected = perm_from_map(
    lambda x, y, z: ((-x) % 4, y, (-z) % 4)
)
assert comm == comm_expected
assert order(comm) == 2
assert cycle_type(comm) == {1: 16, 2: 24}

# For a permutation involution, each fixed point contributes one +1
# eigenvector and each transposition contributes one +1 and one -1.
# Thus on R^64: mult(+1)=16+24=40, mult(-1)=24.
# The constant vector lies in the +1 eigenspace, so on 1^perp:
assert 40 - 1 == 39

print("PASS: |<A,B,C>| =", group_order)
print("PASS: action on 64 states is transitive")
print("PASS: 7 does not divide group order; no equivariant surjection")
print("      from the 64-state action to a transitive 7-point G-set")
print("commutator [A,B] cycle type:", cycle_type(comm))
print("spec([A,B] on R^64): (+1)^40 (-1)^24")
print("spec([A,B] on 1^perp): (+1)^39 (-1)^24")
print("LIMIT: this does not rule out a 6D invariant subspace of 1^perp")
print("       or a non-equivariant compression; neither is constructed here.")
