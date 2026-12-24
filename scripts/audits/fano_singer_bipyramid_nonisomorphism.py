#!/usr/bin/env python3
"""Exact finite audit: Fano flag graph vs. heptagonal-bipyramid edge graph.

Uses only the Python standard library. Exit status is zero iff all exact
integer assertions pass. This is a combinatorial graph obstruction; it does
not model Euclidean rays.
"""

N = 7
SHIFTS = (0, 1, 3)
FLAGS = [(i, a) for i in range(N) for a in range(3)]


def flag_point(flag):
    i, a = flag
    return (i + SHIFTS[a]) % N


def zero_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def matmul(left, right):
    rows, inner, cols = len(left), len(right), len(right[0])
    assert len(left[0]) == inner
    return [
        [sum(left[i][k] * right[k][j] for k in range(inner))
         for j in range(cols)]
        for i in range(rows)
    ]


def trace_four(matrix):
    square = matmul(matrix, matrix)
    fourth = matmul(square, square)
    return sum(fourth[i][i] for i in range(len(fourth)))


# Fano point-line incidence matrix: L_i = {i, i+1, i+3}.
H = [
    [int((p - i) % N in SHIFTS) for i in range(N)]
    for p in range(N)
]
assert all(sum(row) == 3 for row in H)
assert all(sum(H[p][i] for p in range(N)) == 3 for i in range(N))
for p in range(N):
    for q in range(N):
        dot = sum(H[p][i] * H[q][i] for i in range(N))
        assert dot == (3 if p == q else 1)

# Flag graph: two distinct flags are adjacent iff they share point or line.
A = zero_matrix(21, 21)
for r, x in enumerate(FLAGS):
    for c, y in enumerate(FLAGS):
        if r != c and (x[0] == y[0] or flag_point(x) == flag_point(y)):
            A[r][c] = 1

assert all(A[i][j] == A[j][i] for i in range(21) for j in range(21))
assert all(A[i][i] == 0 for i in range(21))
assert all(sum(row) == 4 for row in A)
assert sum(map(sum, A)) == 84

# Singer shift on flags: (i,a) -> (i+1,a).
shift = [FLAGS.index(((i + 1) % N, a)) for i, a in FLAGS]
assert sorted(shift) == list(range(21))
for i in range(21):
    j = i
    for _ in range(7):
        j = shift[j]
    assert j == i
for i in range(21):
    for j in range(21):
        assert A[i][j] == A[shift[i]][shift[j]]

# Heptagonal bipyramid face-edge incidence matrix.
# Edge labels: e_i=i, t_i=7+i, b_i=14+i.
B = zero_matrix(14, 21)
for i in range(N):
    B[i][i] = 1
    B[i][7 + i] = 1
    B[i][7 + (i + 1) % N] = 1
    B[7 + i][i] = 1
    B[7 + i][14 + i] = 1
    B[7 + i][14 + (i + 1) % N] = 1

assert all(sum(row) == 3 for row in B)
assert all(sum(B[f][e] for f in range(14)) == 2 for e in range(21))

# Natural edge adjacency: two distinct edges are adjacent iff they lie
# in a common triangular face.
C = [
    [sum(B[f][e] * B[f][g] for f in range(14))
     - (2 if e == g else 0)
     for g in range(21)]
    for e in range(21)
]
assert all(C[i][j] == C[j][i] for i in range(21) for j in range(21))
assert all(C[i][i] == 0 for i in range(21))
assert all(sum(row) == 4 for row in C)
assert sum(map(sum, C)) == 84

# The proposed set bijection flag -> bipyramid edge.
phi = []
for i, a in FLAGS:
    if a == 0:
        phi.append(i)                  # e_i
    elif a == 1:
        phi.append(7 + (i + 1) % N)   # t_(i+1)
    else:
        phi.append(14 + (i + 3) % N)  # b_(i+3)
assert sorted(phi) == list(range(21))

# Transport A along phi and check its overlap with C.
inverse_phi = [phi.index(e) for e in range(21)]
A_B = [
    [A[inverse_phi[e]][inverse_phi[g]] for g in range(21)]
    for e in range(21)
]
assert A_B != C
assert sum(A_B[e][g] != C[e][g]
           for e in range(21) for g in range(21)) == 84
assert sum(A_B[e][g] * C[e][g]
           for e in range(21) for g in range(21)) == 42

# Graph-isomorphism obstruction: trace(A^4) is invariant under permutation
# conjugacy. The unequal exact integer values rule out every graph isomorphism.
tr_A4 = trace_four(A)
tr_C4 = trace_four(C)
assert tr_A4 == 588
assert tr_C4 == 644
assert tr_A4 != tr_C4

print("PASS: Fano incidence matrix and its 21 flags.")
print("PASS: 4-regular Fano flag graph and order-7 Singer action.")
print("PASS: bipyramid face-edge incidence and 4-regular edge graph.")
print("PASS: candidate bijection; overlap = 42, differing entries = 84.")
print(f"PASS: tr(A^4)={tr_A4}, tr(C^4)={tr_C4}.")
print("THEOREM: the two adjacency graphs are not isomorphic.")
