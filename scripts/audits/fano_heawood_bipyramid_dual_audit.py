#!/usr/bin/env python3
"""Exact standard-library audit: Fano/Heawood versus bipyramid dual."""
N = 7
S = (0, 1, 3)

def zeros(m, n):
    return [[0 for _ in range(n)] for _ in range(m)]

def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def trace_power(a, power):
    result = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(power):
        result = matmul(result, a)
    return sum(result[i][i] for i in range(len(a)))

def girth(adj):
    n = len(adj)
    best = None
    for root in range(n):
        dist = [-1] * n
        parent = [-1] * n
        dist[root] = 0
        queue = [root]
        for v in queue:
            for w, edge in enumerate(adj[v]):
                if not edge:
                    continue
                if dist[w] == -1:
                    dist[w] = dist[v] + 1
                    parent[w] = v
                    queue.append(w)
                elif parent[v] != w and parent[w] != v:
                    length = dist[v] + dist[w] + 1
                    if best is None or length < best:
                        best = length
    return best

# Fano point-line incidence matrix, rows points, columns lines.
H = [[int((p - i) % N in S) for i in range(N)] for p in range(N)]
assert all(sum(row) == 3 for row in H)
assert all(sum(H[p][i] for p in range(N)) == 3 for i in range(N))
for p in range(N):
    for q in range(N):
        assert sum(H[p][i] * H[q][i] for i in range(N)) == (3 if p == q else 1)

# Heawood graph adjacency: seven point nodes followed by seven line nodes.
Q = zeros(14, 14)
for p in range(N):
    for i in range(N):
        Q[p][7 + i] = H[p][i]
        Q[7 + i][p] = H[p][i]
assert all(sum(row) == 3 for row in Q)
assert sum(map(sum, Q)) == 42
assert girth(Q) == 6
assert trace_power(Q, 4) == 210

# Bipyramid face-edge incidence. Edges: e_i=0..6, t_i=7..13, b_i=14..20.
# Faces: F_i^+=0..6, F_i^-=7..13.
B = zeros(14, 21)
for i in range(N):
    B[i][i] = 1
    B[i][7 + i] = 1
    B[i][7 + (i + 1) % N] = 1
    B[7 + i][i] = 1
    B[7 + i][14 + i] = 1
    B[7 + i][14 + (i + 1) % N] = 1
assert all(sum(row) == 3 for row in B)
assert all(sum(B[f][e] for f in range(14)) == 2 for e in range(21))

# Face adjacency: two triangular faces are adjacent when they share an edge.
BBt = matmul(B, [[B[f][e] for f in range(14)] for e in range(21)])
D = [[BBt[i][j] - (3 if i == j else 0) for j in range(14)]
     for i in range(14)]
assert all(D[i][i] == 0 for i in range(14))
assert all(D[i][j] == D[j][i] for i in range(14) for j in range(14))
assert all(sum(row) == 3 for row in D)
assert sum(map(sum, D)) == 42
assert girth(D) == 4
assert trace_power(D, 4) == 266

# Explicit prism description: top and bottom 7-cycles, plus seven rungs.
D_prism = zeros(14, 14)
for i in range(N):
    j = (i + 1) % N
    D_prism[i][j] = D_prism[j][i] = 1
    D_prism[7 + i][7 + j] = D_prism[7 + j][7 + i] = 1
    D_prism[i][7 + i] = D_prism[7 + i][i] = 1
assert D == D_prism

# Singer shift on points, lines, faces, and the three edge families.
perm14 = [((i + 1) % N) for i in range(N)] + [7 + ((i + 1) % N) for i in range(N)]
assert all(Q[i][j] == Q[perm14[i]][perm14[j]]
           for i in range(14) for j in range(14))
assert all(D[i][j] == D[perm14[i]][perm14[j]]
           for i in range(14) for j in range(14))
# Face-edge incidence is equivariant under the corresponding shifts.
perm21 = [((i + 1) % N) for i in range(N)]
perm21 += [7 + ((i + 1) % N) for i in range(N)]
perm21 += [14 + ((i + 1) % N) for i in range(N)]
assert all(B[i][e] == B[perm14[i]][perm21[e]]
           for i in range(14) for e in range(21))

print("PASS: Fano incidence H and Heawood graph Q are exact and 3-regular.")
print("PASS: Heawood girth=6; trace(Q^4)=210.")
print("PASS: bipyramid face-edge incidence B has row degree 3, column degree 2.")
print("PASS: face adjacency D = B B^T - 3I is the 7-prism.")
print("PASS: prism girth=4; trace(D^4)=266.")
print("PASS: Singer shift preserves Q, D, and the face-edge incidence B.")
print("CONCLUSION: Heawood and bipyramid dual graphs are not isomorphic.")
