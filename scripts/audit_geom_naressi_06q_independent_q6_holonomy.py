#!/usr/bin/env python3
"""Exact independent Z2 connection on the Q6 defect complement.

Standard-library-only certificate. This connection is defined from the
cubical Q6 complex and a selected codimension-two defect, not from QArena
frame matrices H_y or the telescoping arrows H_z^{-1} H_y.
"""
from itertools import product, combinations

N = 6
vertices = list(product((0, 1), repeat=N))
edges = []
edge_index = {}
for v in vertices:
    for axis in range(N):
        if v[axis] == 0:
            w = list(v)
            w[axis] = 1
            edge_index[(v, axis)] = len(edges)
            edges.append((v, tuple(w), axis))
assert len(vertices) == 64 and len(edges) == 192

squares = []
for a, b in combinations(range(N), 2):
    others = [j for j in range(N) if j not in (a, b)]
    for fixed in product((0, 1), repeat=N-2):
        v = [0] * N
        for j, x in zip(others, fixed):
            v[j] = x
        v = tuple(v)
        va, vb = list(v), list(v)
        va[a], vb[b] = 1, 1
        va, vb = tuple(va), tuple(vb)
        squares.append((a, b, v, (
            edge_index[(v, a)], edge_index[(v, b)],
            edge_index[(vb, a)], edge_index[(va, b)]
        )))
assert len(squares) == 240

# Independent Z2 connection: one negative edge on coordinate axis 0.
defect_edge = edge_index[((0,) * N, 0)]
connection = [0] * len(edges)
connection[defect_edge] = 1

def curvature(square, cochain=connection):
    return sum(cochain[e] for e in square[3]) % 2

bad = [q for q in squares if curvature(q)]
flat = [q for q in squares if not curvature(q)]
assert len(bad) == 5 and len(flat) == 235

def rank_f2(supports):
    pivots = {}
    for support in supports:
        x = 0
        for i in support:
            x ^= 1 << i
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)

rank_full = rank_f2([q[3] for q in squares])
rank_flat = rank_f2([q[3] for q in flat])
cycle_rank = len(edges) - len(vertices) + 1
assert (cycle_rank, rank_full, rank_flat) == (129, 129, 128)
assert cycle_rank - rank_flat == 1

# Explicit six-edge cycle, in vertex-coordinate notation.
path = [
    (0,0,0,0,0,0), (1,0,0,0,0,0), (1,1,0,0,0,0),
    (1,1,1,0,0,0), (0,1,1,0,0,0), (0,0,1,0,0,0),
    (0,0,0,0,0,0)
]
loop = []
for u, v in zip(path, path[1:]):
    axes = [j for j in range(N) if u[j] != v[j]]
    assert len(axes) == 1
    axis = axes[0]
    low = tuple(min(u[k], v[k]) for k in range(N))
    loop.append(edge_index[(low, axis)])
assert len(set(loop)) == 6 and defect_edge in loop
wilson_exponent = sum(connection[e] for e in loop) % 2
assert wilson_exponent == 1
assert rank_f2([q[3] for q in flat] + [loop]) == 129

# Gauge covariance: a -> a + delta(lambda).
gauge = {v: sum((j + 1) * v[j] for j in range(N)) % 2 for v in vertices}
gauged = [
    connection[k] ^ gauge[u] ^ gauge[v]
    for k, (u, v, axis) in enumerate(edges)
]
assert sum(gauged[e] for e in loop) % 2 == 1
for q in squares:
    assert curvature(q, gauged) == curvature(q, connection)

# Double cover: (v,t) --e--> (w,t+a(e)).
adj = {(v, t): [] for v in vertices for t in (0, 1)}
for k, (u, v, axis) in enumerate(edges):
    for t in (0, 1):
        adj[(u, t)].append((v, t ^ connection[k]))
        adj[(v, t)].append((u, t ^ connection[k]))
seen, stack = set(), [(vertices[0], 0)]
while stack:
    x = stack.pop()
    if x in seen:
        continue
    seen.add(x)
    stack.extend(y for y in adj[x] if y not in seen)
assert len(seen) == 128

print("PASS: cubical Q6 has V=64, E=192, squares=240")
print("PASS: full square-boundary rank=129; full H1(F2)=0")
print("PASS: defect curvature is supported on exactly 5 squares")
print("PASS: flat complement has 235 squares, rank=128, dim H1=1")
print("PASS: explicit six-edge generator has Wilson holonomy -1")
print("PASS: Wilson holonomy and curvature are gauge invariant")
print("PASS: associated double cover is connected (128 vertices)")
print("SCOPE: independent Q6 defect connection; no QArena-to-Q6 intertwiner claimed")
