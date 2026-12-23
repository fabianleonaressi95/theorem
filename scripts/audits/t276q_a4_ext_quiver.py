#!/usr/bin/env python3
"""Exact GF(2) computation of Ext^1_{A4}(S_i,S_j) by normalized-free 1-cocycles.

A4 is represented as V4 semidirect C3.  The two simple modules over GF(2)
are S1 (trivial, dimension 1) and S2 (dimension 2, inflated from C3).
For finite-dimensional modules, Ext^1_G(U,V) = H^1(G, Hom(U,V)).
All ranks below are computed by exact Gaussian elimination over GF(2).
"""
from itertools import product

# A4 = V4 ⋊ C3; C3 cyclically permutes the three nonzero elements of V4.
ELEMENTS = [(v, t) for t in range(3) for v in range(4)]
INDEX = {g: i for i, g in enumerate(ELEMENTS)}
IDENTITY = (0, 0)


def v_action(v, t):
    cycle = {0: 0, 1: 2, 2: 3, 3: 1}
    for _ in range(t):
        v = cycle[v]
    return v


def multiply(g, h):
    v, t = g
    w, s = h
    return (v ^ v_action(w, t), (t + s) % 3)


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
              for j in range(len(b[0])))
        for i in range(len(a))
    )


I2 = ((1, 0), (0, 1))
C3 = ((0, 1), (1, 1))


def power_c3(n):
    out = I2
    for _ in range(n % 3):
        out = matmul(out, C3)
    return out


def representation(g, dim):
    if dim == 1:
        return ((1,),)
    if dim == 2:
        return power_c3(g[1])
    raise ValueError("Only the two GF(2) simple A4-modules are supported")


def hom_action(g, source_dim, target_dim):
    """Matrix of X |-> rho_target(g) X rho_source(g)^(-1)."""
    rs = representation(g, source_dim)
    rt = representation(g, target_dim)
    rs_inv = ((1,),) if source_dim == 1 else power_c3(-g[1])
    n = source_dim * target_dim
    columns = []
    for q in range(n):
        x = tuple(tuple(1 if i * source_dim + j == q else 0
                        for j in range(source_dim))
                  for i in range(target_dim))
        y = matmul(matmul(rt, x), rs_inv)
        columns.append(tuple(bit for row in y for bit in row))
    return tuple(tuple(columns[j][i] for j in range(n)) for i in range(n))


def rank_gf2(rows, ncols):
    """Exact row rank over GF(2), using integer bitsets."""
    a = []
    for row in rows:
        bits = 0
        for j, value in enumerate(row):
            if value & 1:
                bits |= 1 << j
        a.append(bits)
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, len(a))
                      if (a[r] >> col) & 1), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        for r in range(len(a)):
            if r != pivot_row and ((a[r] >> col) & 1):
                a[r] ^= a[pivot_row]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def h1_data(source_dim, target_dim):
    """Return (dim H1, dim Z1, dim B1, rank differential_1)."""
    n = source_dim * target_dim
    ng = len(ELEMENTS)
    rows_d1 = []
    for g in ELEMENTS:
        for h in ELEMENTS:
            gh = multiply(g, h)
            action = hom_action(g, source_dim, target_dim)
            for k in range(n):
                row = [0] * (ng * n)
                row[INDEX[gh] * n + k] ^= 1
                row[INDEX[g] * n + k] ^= 1
                for ell in range(n):
                    row[INDEX[h] * n + ell] ^= action[k][ell]
                rows_d1.append(row)

    rank_d1 = rank_gf2(rows_d1, ng * n)
    z1_dim = ng * n - rank_d1

    rows_d0 = []
    for g in ELEMENTS:
        action = hom_action(g, source_dim, target_dim)
        for k in range(n):
            row = [action[k][ell] ^ (1 if k == ell else 0)
                   for ell in range(n)]
            rows_d0.append(row)
    b1_dim = rank_gf2(rows_d0, n)
    assert b1_dim <= z1_dim
    return z1_dim - b1_dim, z1_dim, b1_dim, rank_d1


def main():
    # Rows/columns are indexed by S1 (dimension 1), S2 (dimension 2).
    table = {}
    for i, source_dim in enumerate((1, 2), start=1):
        for j, target_dim in enumerate((1, 2), start=1):
            table[(i, j)] = h1_data(source_dim, target_dim)
    expected = {
        (1, 1): (0, 0, 0, 12),
        (1, 2): (2, 4, 2, 20),
        (2, 1): (2, 4, 2, 20),
        (2, 2): (2, 4, 2, 44),
    }
    # The ranks are part of the certificate, not just the quotient dimensions.
    assert table == expected, (table, expected)
    print("A4 order:", len(ELEMENTS))
    for key in ((1, 1), (1, 2), (2, 1), (2, 2)):
        h, z, b, r = table[key]
        print(f"Ext1(S{key[0]},S{key[1]}): dim_F2={h}; "
              f"dim Z1={z}; dim B1={b}; rank d1={r}")
    print("PASS_T276Q_A4_EXT1_QUIVER")


if __name__ == "__main__":
    main()
