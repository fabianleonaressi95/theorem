"""Exact incidence-graph chain map: heptagonal bipyramid -> Fano Levi graph.

Source graph: bipyramid face-edge incidence graph (35 vertices, 42 edges).
Target graph: Fano line-point incidence graph / Heawood graph (14 vertices, 21 edges).
All edges are oriented face->edge and line->point respectively.
"""
from __future__ import annotations

import json
from fractions import Fraction


def rref_nullspace(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0]) if a else 0
    pivots = []
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [a[i][j] - q * a[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for f in free:
        v = [Fraction(0) for _ in range(n)]
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = -a[i][f]
        basis.append(v)
    return basis


def rank_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [a[i][j] - q * a[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def source_data():
    # Vertex order: N-faces, S-faces, equatorial edges, north spokes, south spokes.
    vertices = ([("N", i) for i in range(7)] +
                [("S", i) for i in range(7)] +
                [("e", i) for i in range(7)] +
                [("n", i) for i in range(7)] +
                [("s", i) for i in range(7)])
    vi = {v: i for i, v in enumerate(vertices)}
    edges = []
    for pole, spoke in (("N", "n"), ("S", "s")):
        for i in range(7):
            face = vi[(pole, i)]
            for edge in (("e", i), (spoke, i), (spoke, (i + 1) % 7)):
                edges.append((face, vi[edge]))
    return vertices, edges


def target_data():
    vertices = ([("L", i) for i in range(7)] +
                [("P", i) for i in range(7)])
    vi = {v: i for i, v in enumerate(vertices)}
    edges = [(i, j) for i in range(7)
             for j in (i, (i + 1) % 7, (i + 3) % 7)]
    return vertices, vi, edges


def matrices():
    sv, se = source_data()
    tv, ti, te = target_data()
    tei = {edge: i for i, edge in enumerate(te)}
    f0 = [[0] * len(sv) for _ in tv]
    vertex_target = []
    for v in sv:
        typ, i = v
        if typ in ("N", "S"):
            target = ti[("L", i)]
        elif typ == "e":
            target = ti[("P", (i + 3) % 7)]
        else:
            target = ti[("P", i)]
        vertex_target.append(target)
    for j, i in enumerate(vertex_target):
        f0[i][j] = 1

    ds = [[0] * len(se) for _ in sv]
    f1 = [[0] * len(se) for _ in te]
    dt = [[0] * len(te) for _ in tv]
    for k, (a, b) in enumerate(se):
        ds[b][k] = 1
        ds[a][k] = -1
        face = sv[a]
        edge = sv[b]
        line_i = face[1]
        point_i = (edge[1] + 3) % 7 if edge[0] == "e" else edge[1]
        target_edge = tei[(line_i, point_i)]
        f1[target_edge][k] = 1
    for k, (line_i, point_i) in enumerate(te):
        dt[ti[("P", point_i)]][k] = 1
        dt[ti[("L", line_i)]][k] = -1
    return sv, se, tv, te, ds, dt, f0, f1


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def certificate():
    sv, se, tv, te, ds, dt, f0, f1 = matrices()
    chain_left = matmul(dt, f1)
    chain_right = matmul(f0, ds)
    cycles = rref_nullspace(ds)
    image_columns = []
    for cycle in cycles:
        image_columns.append([
            sum(Fraction(f1[i][j]) * cycle[j] for j in range(len(se)))
            for i in range(len(te))
        ])
    image_matrix = [[image_columns[j][i] for j in range(len(cycles))]
                    for i in range(len(te))]
    source_beta1 = len(se) - rank_q(ds)
    target_beta1 = len(te) - rank_q(dt)
    image_rank = rank_q(image_matrix)
    # Every target incidence has exactly two source-incidence preimages.
    incidence_fibres = [sum(1 for x in f1 if x[k]) for k in range(len(te))]
    return {
        "source_vertices": len(sv), "source_edges": len(se),
        "target_vertices": len(tv), "target_edges": len(te),
        "chain_map_identity": chain_left == chain_right,
        "source_cycle_rank": source_beta1,
        "target_cycle_rank": target_beta1,
        "induced_H1_rank_over_Q": image_rank,
        "induced_H1_kernel_dimension_over_Q": source_beta1 - image_rank,
        "each_target_incidence_has_two_preimages": set(incidence_fibres) == {2},
        "face_map": "N_i,S_i -> L_i",
        "edge_map": "e_i -> P_(i+3); n_i,s_i -> P_i (indices mod 7)",
        "scope": ("chain map of the two incidence graphs; not a map of "
                  "the original simplicial complexes or their 2-dimensional "
                  "cellular chain complexes"),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
