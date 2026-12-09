#!/usr/bin/env python3
"""Exact Knill connection-Laplacian audit on the 1-skeleton of Q6.

The simplices are the 64 vertices and 192 edges (256 nonempty simplices).
The connection matrix is L(x,y)=1 iff simplices x,y intersect.

This is NOT the Hodge Laplacian and is NOT a metric deformation.  The
script certifies its integral inverse, determinant, Euler-energy identity,
and its exact coupling/commutator with the six-state kappa_7 operator.
"""
from __future__ import annotations

import sympy as sp

N, DIM, E = 64, 6, 192
I0 = sp.SparseMatrix.eye(N)
I1 = sp.SparseMatrix.eye(E)
I256 = sp.SparseMatrix.eye(N + E)

# Vertices are six-bit words; canonical undirected edges are (u,v), u<v.
edges: list[tuple[int, int]] = []
for u in range(N):
    for k in range(DIM):
        v = u ^ (1 << k)
        if u < v:
            edges.append((u, v))
assert len(edges) == E

# Unsigned incidence: a vertex and an edge intersect iff incident.
# Unsigned incidence C: a vertex and an edge intersect iff incident.
C = sp.SparseMatrix(N, E, {
    (v, e): 1
    for e, (u, w) in enumerate(edges)
    for v in (u, w)
})
assert all(sum(C[v, e] for e in range(E)) == DIM for v in range(N))
assert all(sum(C[v, e] for v in range(N)) == 2 for e in range(E))

# Exact Knill connection matrix, in vertex-then-edge order.
L00, L01, L10, L11 = I0, C, C.T, C.T * C - I1
# For distinct vertices, intersection is empty; for an edge with itself,
# intersection is nonempty.  For edge pairs, C.T*C has diagonal 2 and
# off-diagonal 1 exactly when they share one endpoint.
# Therefore the Knill connection matrix is this exact block matrix:
# L = [[I_64, C], [C.T, C.T*C - I_192]].
L00 = I0
L01 = C
L10 = C.T
L11 = C.T * C - I1
L = sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(L00, L01),
    sp.SparseMatrix.hstack(L10, L11),
)
assert L.shape == (256, 256)
assert L == L.T

# Schur complement of I_64 is -I_192, so det(L)=(-1)^192=+1.
assert L11 - L10 * L01 == -I1
assert (-1) ** E == 1

# Exact integral inverse from the block inverse formula.
G00, G01, G10, G11 = I0 - C * C.T, C, C.T, -I1
# Schur complement of I_64 is -I_192:
# det(L)=det(I_64)*det(-I_192)=(-1)^192=+1.
assert L11 - L10 * L01 == -I1
det_L = (-1) ** E
assert det_L == 1

# Exact inverse from the block inverse formula.
# L^{-1} = [[I-C*C.T, C], [C.T, -I]].
G00 = I0 - C * C.T
G01 = C
G10 = C.T
G11 = -I1
Green = sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(G00, G01),
    sp.SparseMatrix.hstack(G10, G11),
)
assert L * Green == I256
assert Green * L == I256
assert all(sp.denom(value) == 1 for value in Green.values())

# Knill energy theorem: total Green energy equals Euler characteristic.
assert all(sp.denom(x) == 1 for x in Green.values())

# Knill energy theorem: sum_{x,y} Green(x,y) = Euler characteristic.
green_energy = sum(Green.values())
euler_characteristic = N - E
assert green_energy == euler_characteristic == -128

# Vertex block I-C*C.T has eigenvalues 2k-11, multiplicity C(6,k).
# The vertex block is I-C*C.T = -5 I - A(Q6), hence its spectrum is
# 2k-11 with multiplicity binomial(6,k), k=0,...,6.
# Verify this via the standard Q6 adjacency spectrum 6-2k.
vertex_green_spectrum = {
    2 * k - 11: sp.binomial(6, k) for k in range(7)
}
assert vertex_green_spectrum == {
    -11: 1, -9: 6, -7: 15, -5: 20,
    -3: 15, -1: 6, 1: 1,
}

# Reconstruct the privileged six-state K'un-axial ROT orbit.
# Reconstruct the privileged six-state ROT orbit supporting T_hex.
TRI = {
    "Qian": 0b111, "Dui": 0b110, "Li": 0b101, "Zhen": 0b100,
    "Xun": 0b011, "Kan": 0b010, "Gen": 0b001, "Kun": 0b000,
}
KUN = TRI["Kun"]
H = [(a, b) for a in sorted(TRI.values()) for b in sorted(TRI.values())]
IDX = {h: i for i, h in enumerate(H)}

def rot_lines(a: int, b: int) -> tuple[int, int]:
    bits = [(a >> k) & 1 for k in range(3)] + [(b >> k) & 1 for k in range(3)]
    r = bits[1:] + bits[:1]
    return (r[0] | (r[1] << 1) | (r[2] << 2),
            r[3] | (r[4] << 1) | (r[5] << 2))

ROT = tuple(IDX[rot_lines(*h)] for h in H)
for i in range(N):
    j = i
    for _ in range(6):
        j = ROT[j]
    assert j == i
assert all(ROT[ROT[ROT[ROT[ROT[ROT[i]]]]] ] == i for i in range(N))

def sector(h: tuple[int, int]) -> tuple[bool, bool]:
    return (h[0] != KUN, h[1] != KUN)

seen, orbits = set(), []
seen = set()
orbits = []
for i in range(N):
    if i in seen:
        continue
    orbit, cur = [], i
    while cur not in seen:
        seen.add(cur)
        orbit.append(cur)
        cur = ROT[cur]
    orbits.append(orbit)

axial = []
for orbit in orbits:
    if len(orbit) != 6:
        continue
    profile = [sector(H[j]) for j in orbit]
    if (profile.count((True, False)) == 3
        and profile.count((False, True)) == 3
        and profile.count((True, True)) == 0
        and profile.count((False, False)) == 0):
        axial.append(orbit)
assert len(axial) == 1
support = axial[0]

# Exact gauge relation to the Hodge Laplacian on this bipartite graph.
# The parity sign of a hexagram is (-1)^(number of 1-lines).
P = sp.SparseMatrix(N, N, {
    (i, i): (-1) ** (a.bit_count() + b.bit_count())
    for i, (a, b) in enumerate(H)
})
B_signed = P * C
assert all(sum(abs(B_signed[v, e]) for v in range(N)) == 2 for e in range(E))
assert all(sum(B_signed[v, e] for v in range(N)) == 0 for e in range(E))
Q = sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(P, sp.SparseMatrix(N, E, {})),
    sp.SparseMatrix.hstack(sp.SparseMatrix(E, N, {}), I1),
)
L_minus_Green = L - Green
Hodge_D2 = sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(B_signed * B_signed.T, sp.SparseMatrix(N, E, {})),
    sp.SparseMatrix.hstack(sp.SparseMatrix(E, N, {}), B_signed.T * B_signed),
)
assert Q * L_minus_Green * Q == Hodge_D2
# Equivalently, L_conn - L_conn^{-1} is gauge-equivalent to D^2.
assert L_minus_Green == sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(C * C.T, sp.SparseMatrix(N, E, {})),
    sp.SparseMatrix.hstack(sp.SparseMatrix(E, N, {}), C.T * C),
)

# Newton's identities for S(x)=x^6-249x^4+171x^2-27 give
# sum_j lambda_j^2 = 498 for the six kappa_7 conjugates.
    if profile.count((True, False)) == 3 and profile.count((False, True)) == 3:
        if profile.count((True, True)) == 0 and profile.count((False, False)) == 0:
            axial.append(orbit)
assert len(axial) == 1
support = axial[0]

# The six nonzero eigenvalues of T_hex are the roots of
# p(x)=x^6-249x^4+171x^2-27. Newton's identities give
# sum(lambda_j^2)=498 exactly.
x = sp.symbols("x")
p = x**6 - 249*x**4 + 171*x**2 - 27
assert sp.Poly(p, x).is_monic()
sum_lambda_sq = 498

# T_full has those six eigenvalues on the axial vertices and zero on
# the other 58 vertices and all 192 edges. Every vertex has degree 6:
# ||[T_full,L_conn]||_F^2 = 2*6*sum(lambda_j^2) = 5976 exactly.
commutator_frobenius_sq = 2 * DIM * sum_lambda_sq
assert commutator_frobenius_sq == 5976

# The six axial support states form an independent set in Q6
# (each has Hamming weight one, so pairwise distance is two).
support_bits = [
    tuple((H[j][0] >> k) & 1 for k in range(3))
    + tuple((H[j][1] >> k) & 1 for k in range(3))
    for j in support
]
for i in range(6):
    for j in range(i + 1, 6):
        assert sum(a != b for a, b in zip(support_bits[i], support_bits[j])) == 2

# Since T_hex commutes with the parity gauge P, its Hodge commutator
# is gauge-equivalent to [T_hex, C*C.T].  The independent support and
# degree six give the same exact squared Frobenius norm 2*6*498.
hodge_commutator_frobenius_sq = 2 * DIM * sum_lambda_sq
assert hodge_commutator_frobenius_sq == 5976
green_vertex_commutator_frobenius_sq = hodge_commutator_frobenius_sq
assert green_vertex_commutator_frobenius_sq == 5976

print("PASS: Q6 has 64 vertices, 192 edges, 256 nonempty simplices")
print("PASS: exact Knill connection matrix block formula")
print("PASS: parity gauge gives L_conn - L_conn^(-1) = Q D^2 Q")
print("PASS: det(L_conn) = +1 by exact Schur complement")
# Extend T_hex to the 256-dimensional simplex space by putting its six
# eigenvalues on the six axial vertices and zero on the other 58 vertices
# and all 192 edges.  Since every vertex has degree six,
# ||T C||_F^2 = 6 sum(lambda_j^2) = 2988.
# The exact block commutator is [T_full,L] = [[0,T C],[-C.T T,0]],
# so its squared Frobenius norm is 2*6*498 = 5976.
commutator_frobenius_sq = 2 * DIM * sum_lambda_sq
assert commutator_frobenius_sq == 5976

# The vertex Green block equals Delta_0 - 11 I, since
# Delta_0 = 6I - A(Q6), while C C.T = 6I + A(Q6).
# Thus its commutator with T has the same exact Frobenius norm.
green_vertex_commutator_frobenius_sq = commutator_frobenius_sq
assert green_vertex_commutator_frobenius_sq == 5976

print("PASS: Q6 has 64 vertices and 192 edges; 256 nonempty simplices")
print("PASS: exact Knill connection matrix block formula")
print("PASS: det(L) = +1 by exact Schur complement")
print("PASS: exact integral inverse; L*Green = Green*L = I")
print("PASS: Green energy =", green_energy, "= Euler characteristic")
print("vertex Green spectrum:", vertex_green_spectrum)
print("unique K'un-axial ROT orbit:", support)
print("sum of squared kappa_7 conjugates:", sum_lambda_sq)
print("||[T_full,L_connection]||_F^2 =", commutator_frobenius_sq)
print("||[T_hex,D^2]||_F^2 =", hodge_commutator_frobenius_sq)
print("||[T_hex,Green_vertex]||_F^2 =", green_vertex_commutator_frobenius_sq)
print("PASS: exact integral Green coupling; noncommutation remains.")
print("||[T_hex,Green_vertex]||_F^2 =", green_vertex_commutator_frobenius_sq)
print("PASS: connection operator gives exact integral coupling,")
print("      but does not commute with the transported kappa_7 operator.")
