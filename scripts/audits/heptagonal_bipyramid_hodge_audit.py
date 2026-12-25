#!/usr/bin/env python3
"""Matrix audit for the vesica heptagonal bipyramid. Requires Python 3 + NumPy.

Chain identities/ranks use exact integer/rational arithmetic. Spectral and
weighted-Hodge checks are floating-point cross-checks at a=1, not proofs.
"""
from fractions import Fraction
import math
import numpy as np

N, S = 0, 1
V = lambda k: 2 + k % 7
EDGES = ([(V(k), V(k+1)) for k in range(7)]
         + [(N, V(k)) for k in range(7)]
         + [(S, V(k)) for k in range(7)])
FACES = ([(N, V(k), V(k+1)) for k in range(7)]
         + [(S, V(k+1), V(k)) for k in range(7)])


def zeros(m, n):
    return [[0]*n for _ in range(m)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def mm(A, B):
    BT = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in BT] for row in A]


def rank_q(A):
    M = [[Fraction(x) for x in row] for row in A]
    if not M:
        return 0
    m, n, r = len(M), len(M[0]), 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        q = M[r][c]
        M[r] = [x/q for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                q = M[i][c]
                M[i] = [x-q*y for x, y in zip(M[i], M[r])]
        r += 1
        if r == m:
            break
    return r


def edge_index(e):
    for j, (a, b) in enumerate(EDGES):
        if e == (a, b):
            return j, 1
        if e == (b, a):
            return j, -1
    raise AssertionError(f"missing edge {e}")


def face_index(f):
    for j, (a, b, c) in enumerate(FACES):
        if f in ((a,b,c), (b,c,a), (c,a,b)):
            return j, 1
        if f in ((a,c,b), (c,b,a), (b,a,c)):
            return j, -1
    raise AssertionError(f"missing face {f}")


def boundaries():
    d1 = zeros(9, 21)
    for j, (u, v) in enumerate(EDGES):
        d1[u][j], d1[v][j] = -1, 1
    d2 = zeros(21, 14)
    for j, (a, b, c) in enumerate(FACES):
        for e, coeff in (((b,c),1), ((a,c),-1), ((a,b),1)):
            i, sign = edge_index(e)
            d2[i][j] += coeff*sign
    return d1, d2


def signed_perm(items, image, index):
    P = zeros(len(items), len(items))
    for old, item in enumerate(items):
        new, sign = index(image(item))
        P[new][old] = sign
    return P


def check_zero(M, label):
    assert all(x == 0 for row in M for x in row), label


def main():
    d1, d2 = boundaries()
    check_zero(mm(d1, d2), "d1*d2 != 0")
    assert rank_q(d1) == 8
    assert rank_q(d2) == 13
    check_zero(mm(d2, [[1] for _ in range(14)]),
               "sum of oriented faces is not a cycle")

    # Exact sign regression: D_k=[S,V_(k+1),V_k].
    for k in range(7):
        got = {i:d2[i][7+k] for i in range(21) if d2[i][7+k]}
        want = {k:-1, 14+k:-1, 14+(k+1)%7:1}
        assert got == want, (k, got, want)

    def singer_v(v):
        return v if v < 2 else V(v-1+1)
    # V indices are 2,...,8, so rotate k -> k+1.
    def singer_v(v):
        return v if v < 2 else V((v-2)+1)
    p0 = signed_perm(list(range(9)), singer_v, lambda v:(v,1))
    p1 = signed_perm(EDGES, lambda e:(singer_v(e[0]),singer_v(e[1])),
                     edge_index)
    p2 = signed_perm(FACES, lambda f:tuple(singer_v(v) for v in f),
                     face_index)
    assert mm(d1,p1) == mm(p0,d1)
    assert mm(d2,p2) == mm(p1,d2)

    def ns_v(v):
        return S if v == N else N if v == S else v
    q0 = signed_perm(list(range(9)), ns_v, lambda v:(v,1))
    q1 = signed_perm(EDGES, lambda e:(ns_v(e[0]),ns_v(e[1])), edge_index)
    q2 = signed_perm(FACES, lambda f:tuple(ns_v(v) for v in f), face_index)
    assert mm(d1,q1) == mm(q0,d1)
    assert mm(d2,q2) == mm(q1,d2)

    d1n, d2n = np.array(d1,float), np.array(d2,float)
    ce = 1/(4*math.sin(math.pi/7)**2)
    cn = 4/7
    ginv = np.diag([ce]*7+[cn]*14)
    g = np.diag([1/ce]*7+[1/cn]*14)
    L0 = d1n @ ginv @ d1n.T
    got = np.linalg.eigvalsh(L0)
    want = sorted([0,7*cn,9*cn] + [
        2*ce*(1-math.cos(2*math.pi*m/7))+2*cn
        for m in (1,2,3) for _ in range(2)])
    err_l0 = float(np.max(np.abs(got-want)))
    assert err_l0 < 1e-10

    A = np.zeros((9,21))
    for j,(u,v) in enumerate(EDGES):
        A[u,j] = A[v,j] = 1
    got = np.linalg.eigvalsh(A @ A.T)
    want = sorted([7,(13-math.sqrt(57))/2,(13+math.sqrt(57))/2] + [
        4+2*math.cos(2*math.pi*m/7)
        for m in (1,2,3) for _ in range(2)])
    err_gram = float(np.max(np.abs(got-want)))
    assert err_gram < 1e-10

    delta1 = d1n.T @ d1n @ ginv + g @ d2n @ d2n.T
    defect = float(np.max(np.abs(ginv @ delta1-delta1.T @ ginv)))
    assert defect < 1e-10
    hodge_eigs = np.linalg.eigvalsh(ginv @ delta1)
    assert hodge_eigs[0] > 1e-9

    print("PASS d1*d2=0; exact integer arithmetic")
    print("PASS ranks 8 and 13; exact rational arithmetic")
    print("PASS sum of all 14 oriented faces is a 2-cycle")
    print("PASS lower-face sign: -e_k-s_k+s_(k+1)")
    print("PASS Singer C7 equivariance in dimensions 0,1,2")
    print("PASS north-south exchange is a signed chain map")
    print(f"PASS L0 spectrum; max error {err_l0:.3e}")
    print(f"PASS incidence Gram spectrum; max error {err_gram:.3e}")
    print(f"PASS H1-self-adjoint Delta1; defect {defect:.3e}")
    print(f"PASS Delta1 numerical positive definiteness; min {hodge_eigs[0]:.12g}")
    print("NOTE spectral checks are floating-point at a=1")


if __name__ == "__main__":
    main()
