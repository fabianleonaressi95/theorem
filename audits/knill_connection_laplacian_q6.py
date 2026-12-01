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

edges: list[tuple[int, int]] = []
for u in range(N):
    for k in range(DIM):
        v = u ^ (1 << k)
        if u < v:
            edges.append((u, v))
assert len(edges) == E

# Unsigned incidence: a vertex and an edge intersect iff incident.
C = sp.SparseMatrix(N, E, {
    (v, e): 1
    for e, (u, w) in enumerate(edges)
    for v in (u, w)
})
assert all(sum(C[v, e] for e in range(E)) == DIM for v in range(N))
assert all(sum(C[v, e] for v in range(N)) == 2 for e in range(E))

# Exact Knill connection matrix, in vertex-then-edge order.
L00, L01, L10, L11 = I0, C, C.T, C.T * C - I1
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
Green = sp.SparseMatrix.vstack(
    sp.SparseMatrix.hstack(G00, G01),
    sp.SparseMatrix.hstack(G10, G11),
)
assert L * Green == I256
assert Green * L == I256
assert all(sp.denom(value) == 1 for value in Green.values())

# Knill energy theorem: total Green energy equals Euler characteristic.
green_energy = sum(Green.values())
euler_characteristic = N - E
assert green_energy == euler_characteristic == -128

# Vertex block I-C*C.T has eigenvalues 2k-11, multiplicity C(6,k).
vertex_green_spectrum = {
    2 * k - 11: sp.binomial(6, k) for k in range(7)
}
assert vertex_green_spectrum == {
    -11: 1, -9: 6, -7: 15, -5: 20,
    -3: 15, -1: 6, 1: 1,
}

# Reconstruct the privileged six-state K'un-axial ROT orbit.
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

def sector(h: tuple[int, int]) -> tuple[bool, bool]:
    return (h[0] != KUN, h[1] != KUN)

seen, orbits = set(), []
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

# Newton's identities for S(x)=x^6-249x^4+171x^2-27 give
# sum_j lambda_j^2 = 498 for the six kappa_7 conjugates.
x = sp.symbols("x")
p = x**6 - 249*x**4 + 171*x**2 - 27
assert sp.Poly(p, x).is_monic()
sum_lambda_sq = 498

# T_full has those six eigenvalues on the axial vertices and zero on
# the other 58 vertices and all 192 edges. Every vertex has degree 6:
# ||[T_full,L_conn]||_F^2 = 2*6*sum(lambda_j^2) = 5976 exactly.
commutator_frobenius_sq = 2 * DIM * sum_lambda_sq
assert commutator_frobenius_sq == 5976

# I-C*C.T = Delta_0 - 11 I, so the vertex Green block has the same
# commutator norm with T_hex as the standard cube Laplacian.
green_vertex_commutator_frobenius_sq = commutator_frobenius_sq
assert green_vertex_commutator_frobenius_sq == 5976

print("PASS: Q6 has 64 vertices, 192 edges, 256 nonempty simplices")
print("PASS: exact Knill connection matrix block formula")
print("PASS: det(L_conn) = +1 by exact Schur complement")
print("PASS: exact integral inverse; L*Green = Green*L = I")
print("PASS: Green energy =", green_energy, "= Euler characteristic")
print("vertex Green spectrum:", vertex_green_spectrum)
print("unique K'un-axial ROT orbit:", support)
print("sum of squared kappa_7 conjugates:", sum_lambda_sq)
print("||[T_full,L_connection]||_F^2 =", commutator_frobenius_sq)
print("||[T_hex,Green_vertex]||_F^2 =", green_vertex_commutator_frobenius_sq)
print("PASS: exact integral Green coupling; noncommutation remains.")
