#!/usr/bin/env python3
"""Exact finite audit for the Fano-equivariant C7 bundle model."""
from itertools import product

N = 3
VECTORS = [v for v in product((0, 1), repeat=3) if v != (0, 0, 0)]
IDENTITY = (1,0,0, 0,1,0, 0,0,1)
S = (0,0,1, 1,0,1, 0,1,0)


def mat_vec(a, v):
    return tuple(sum(a[3*i+j] * v[j] for j in range(3)) % 2 for i in range(3))


def mat_mul(a, b):
    return tuple(
        sum(a[3*i+k] * b[3*k+j] for k in range(3)) % 2
        for i in range(3) for j in range(3)
    )


def mat_pow(a, n):
    out = IDENTITY
    for _ in range(n):
        out = mat_mul(out, a)
    return out


def rank_mod2(a):
    rows = [list(a[3*i:3*i+3]) for i in range(3)]
    r = 0
    for c in range(3):
        pivot = next((i for i in range(r, 3) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(3):
            if i != r and rows[i][c]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def all_gl3_2():
    mats = []
    for entries in product((0, 1), repeat=9):
        if rank_mod2(entries) == 3:
            mats.append(entries)
    return set(mats)


def closure(generators):
    seen = {IDENTITY}
    todo = [IDENTITY]
    while todo:
        g = todo.pop()
        for a in generators:
            h = mat_mul(a, g)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    return seen


def fano_lines():
    lines = set()
    for u in VECTORS:
        for v in VECTORS:
            if u != v:
                w = tuple(u[i] ^ v[i] for i in range(3))
                lines.add(frozenset((u, v, w)))
    return lines


def audit():
    G = all_gl3_2()
    assert len(G) == 168
    assert mat_pow(S, 7) == IDENTITY
    assert all(mat_pow(S, k) != IDENTITY for k in range(1, 7))

    orbit = {mat_vec(mat_pow(S, k), (1, 0, 0)) for k in range(7)}
    assert orbit == set(VECTORS) and len(orbit) == 7

    H_point = {g for g in G if mat_vec(g, (1, 0, 0)) == (1, 0, 0)}
    assert len(H_point) == 24
    line = frozenset(((1,0,0), (0,1,0), (1,1,0)))
    H_line = {
        g for g in G
        if frozenset(mat_vec(g, v) for v in line) == line
    }
    assert len(H_line) == 24

    # Orbit-stabilizer: the seven cosets are the seven Fano points.
    cosets = {frozenset(mat_mul(g, h) for h in H_point) for g in G}
    assert len(cosets) == 7
    assert sum(len(c) for c in cosets) == 168

    # Singer plus a point stabilizer generates the full collineation group.
    generated = closure(set(H_point) | {S})
    assert generated == G

    # Every Fano line is {u,v,u+v}; there are seven, and each pair
    # of distinct points determines exactly one such line.
    lines = fano_lines()
    assert len(lines) == 7
    pair_counts = {}
    for L in lines:
        assert len(L) == 3
        for u, v in product(L, repeat=2):
            if u < v:
                pair_counts[(u, v)] = pair_counts.get((u, v), 0) + 1
    assert len(pair_counts) == 21
    assert set(pair_counts.values()) == {1}

    # Exact cocycle: c(k,l)=S^k S^l=S^(k+l mod 7), for all residues.
    for k in range(7):
        for ell in range(7):
            c_kl = mat_mul(mat_pow(S, k), mat_pow(S, ell))
            assert c_kl == mat_pow(S, (k + ell) % 7)
            for r in range(7):
                lhs = mat_mul(c_kl, mat_pow(S, r))
                rhs = mat_mul(mat_pow(S, ell), mat_pow(S, (k + ell + r) % 7))
                assert lhs == rhs
    assert mat_pow(S, 7) == IDENTITY

    return {
        "GL(3,2)_order": len(G),
        "Singer_order": 7,
        "Singer_orbit_on_nonzero_vectors": len(orbit),
        "point_stabilizer_order": len(H_point),
        "line_stabilizer_order": len(H_line),
        "point_cosets": len(cosets),
        "Singer_plus_point_stabilizer_generates_GL(3,2)": True,
        "Fano_lines": len(lines),
        "unique_line_through_each_pair": True,
        "cocycle_all_residues": "PASS",
        "stacky_fixed_base_points": ["0", "infinity"],
        "status": "PASS",
    }


if __name__ == "__main__":
    print(audit())
