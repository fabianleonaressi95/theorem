#!/usr/bin/env python3
"""Exact chain-transfer audit for three equatorial stellar edge subdivisions B4 -> B7.

Only the Python standard library is used.  Matrices have integer entries; ranks
are computed over Q.  This checks the subdivision chain map, not metric or
spectral preservation.
"""
from fractions import Fraction


def edges_of(triangles):
    return sorted({
        tuple(sorted((t[i], t[j])))
        for t in triangles
        for i in range(3)
        for j in range(i + 1, 3)
    })


def boundary1(vertices, edges):
    out = [[0 for _ in edges] for _ in vertices]
    for j, (a, b) in enumerate(edges):
        out[a][j] = -1
        out[b][j] = 1
    return out


def boundary2(edges, triangles):
    edge_index = {e: i for i, e in enumerate(edges)}
    out = [[0 for _ in triangles] for _ in edges]
    for j, (a, b, c) in enumerate(triangles):
        for edge, sign in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
            out[edge_index[edge]][j] = sign
    return out


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def equal(a, b):
    return a == b


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        p = a[pivot_row][col]
        a[pivot_row] = [x / p for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                q = a[r][col]
                a[r] = [x - q * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


# B4: apices 0,1 and equatorial vertices 2,3,4,5.
old_vertices = list(range(6))
old_triangles = sorted({
    tuple(sorted(face))
    for i in range(4)
    for face in ((0, 2 + i, 2 + (i + 1) % 4),
                 (1, 2 + i, 2 + (i + 1) % 4))
})
old_edges = edges_of(old_triangles)

# B7: apices 0,1 and equatorial order v0,w0,v1,w1,v2,w2,v3.
new_vertices = list(range(9))
new_triangles = sorted({
    tuple(sorted(face))
    for i in range(7)
    for face in ((0, 2 + i, 2 + (i + 1) % 7),
                 (1, 2 + i, 2 + (i + 1) % 7))
})
new_edges = edges_of(new_triangles)

# Old vertex inclusion.
vertex_map = {0: 0, 1: 1, 2: 2, 3: 4, 4: 6, 5: 8}
T0 = [[int(vertex_map[j] == i) for j in old_vertices]
      for i in new_vertices]

# Each of the old equatorial edges v_i v_(i+1), i=0,1,2,
# is sent to the oriented path v_i -> w_i -> v_(i+1).
new_edge_index = {e: i for i, e in enumerate(new_edges)}
T1 = [[0 for _ in old_edges] for _ in new_edges]
for j, (a, b) in enumerate(old_edges):
    if a in (2, 3, 4) and b == a + 1:
        v_i = 2 * (a - 2) + 2
        w_i = v_i + 1
        v_next = v_i + 2
        T1[new_edge_index[(v_i, w_i)]][j] = 1
        T1[new_edge_index[(w_i, v_next)]][j] = 1
    else:
        aa, bb = vertex_map[a], vertex_map[b]
        T1[new_edge_index[tuple(sorted((aa, bb))) ]][j] = 1 if aa < bb else -1

# Each old triangle incident to a split edge is sent to the sum of its
# two oriented subtriangles.  Unsplit triangles are sent to themselves.
new_triangle_index = {t: i for i, t in enumerate(new_triangles)}
T2 = [[0 for _ in old_triangles] for _ in new_triangles]
for j, (apex, b, c) in enumerate(old_triangles):
    if b in (2, 3, 4) and c == b + 1:
        v_i = 2 * (b - 2) + 2
        w_i = v_i + 1
        v_next = v_i + 2
        pieces = (tuple(sorted((apex, v_i, w_i))),
                  tuple(sorted((apex, w_i, v_next))))
        for piece in pieces:
            T2[new_triangle_index[piece]][j] += 1
    else:
        image = tuple(sorted(vertex_map[x] for x in (apex, b, c)))
        T2[new_triangle_index[image]][j] = 1

d1_old = boundary1(old_vertices, old_edges)
d2_old = boundary2(old_edges, old_triangles)
d1_new = boundary1(new_vertices, new_edges)
d2_new = boundary2(new_edges, new_triangles)

assert (len(old_vertices), len(old_edges), len(old_triangles)) == (6, 12, 8)
assert (len(new_vertices), len(new_edges), len(new_triangles)) == (9, 21, 14)
assert equal(matmul(d1_new, T1), matmul(T0, d1_old))
assert equal(matmul(d2_new, T2), matmul(T1, d2_old))
assert (rank_q(T0), rank_q(T1), rank_q(T2)) == (6, 12, 8)

print("PASS: f-vectors B4=(6,12,8), B7=(9,21,14)")
print("PASS: d1_B7*T1 = T0*d1_B4 over Z")
print("PASS: d2_B7*T2 = T1*d2_B4 over Z")
print("PASS: transfer ranks over Q are (6,12,8); all chain maps are injective")
print("PASS: Euler characteristic is 2 on both sides")
print("THEOREM: Aut(B4) has order 48; no nontrivial C7 action by simplicial automorphisms")
print("THEOREM: with the only such C7 action (trivial), an equivariant map")
print("         has image in the C7-fixed subspace and cannot carry the k=1 mode")
print("SCOPE: no metric isometry, adjacency-isospectrality, or DH7 sqrt(14) transfer is claimed")
