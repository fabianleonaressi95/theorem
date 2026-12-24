"""Explicit integral cycle bases and Singer matrices for T366/T367 (T368)."""
from __future__ import annotations

import json
from fractions import Fraction
from math import gcd


def source_data():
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
    edges = [(vi[("L", i)], vi[("P", j)])
             for i in range(7)
             for j in (i, (i + 1) % 7, (i + 3) % 7)]
    return vertices, edges


def spanning_tree_cycle_basis(vertices, edges):
    parent = list(range(len(vertices)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree = []
    non_tree = []
    for k, (u, v) in enumerate(edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            tree.append(k)
        else:
            non_tree.append(k)

    adjacency = [[] for _ in vertices]
    for k in tree:
        u, v = edges[k]
        adjacency[u].append((v, k))
        adjacency[v].append((u, k))

    basis = []
    for chord in non_tree:
        u, v = edges[chord]
        # Find the unique tree path from v back to u.
        stack = [(v, -1, [])]
        path = None
        seen = {v}
        while stack:
            node, prev, route = stack.pop()
            if node == u:
                path = route
                break
            for nxt, edge_index in adjacency[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, node, route + [(node, nxt, edge_index)]))
        assert path is not None
        cycle = [0] * len(edges)
        cycle[chord] = 1
        for a, b, edge_index in path:
            eu, ev = edges[edge_index]
            cycle[edge_index] += 1 if (eu, ev) == (a, b) else -1
        basis.append(cycle)
    return tree, non_tree, basis


def shift_vertex_labels(vertices, power):
    index = {v: i for i, v in enumerate(vertices)}
    return [index[(typ, (i + power) % 7)] for typ, i in vertices]


def edge_permutation(edges, vertex_perm):
    lookup = {edge: i for i, edge in enumerate(edges)}
    return [lookup[(vertex_perm[u], vertex_perm[v])]
            for u, v in edges]


def permute_vector(vector, permutation):
    out = [0] * len(vector)
    for i, value in enumerate(vector):
        out[permutation[i]] += value
    return out


def coordinates_in_cycle_basis(cycle, non_tree_edges):
    return [cycle[i] for i in non_tree_edges]


def singer_matrix(vertices, edges, non_tree, basis, power=1):
    vp = shift_vertex_labels(vertices, power)
    ep = edge_permutation(edges, vp)
    columns = []
    for cycle in basis:
        shifted = permute_vector(cycle, ep)
        columns.append(coordinates_in_cycle_basis(shifted, non_tree))
    return [[columns[j][i] for j in range(len(columns))]
            for i in range(len(columns))]


def incidence_map_edge_indices():
    sv, se = source_data()
    tv, te = target_data()
    target_lookup = {edge: i for i, edge in enumerate(te)}
    target_vertex_index = {v: i for i, v in enumerate(tv)}
    mapped = []
    for face, edge in se:
        ftyp, fi = sv[face]
        etyp, ei = sv[edge]
        point = (ei + 3) % 7 if etyp == "e" else ei
        mapped.append(target_lookup[
            (target_vertex_index[("L", fi)],
             target_vertex_index[("P", point)])
        ])
    return mapped


def induced_h1_matrix(source_basis, source_non_tree,
                      target_basis, target_non_tree, edge_map):
    columns = []
    for cycle in source_basis:
        image = [0] * len(target_basis[0])
        for source_edge, coefficient in enumerate(cycle):
            if coefficient:
                image[edge_map[source_edge]] += coefficient
        columns.append(coordinates_in_cycle_basis(image, target_non_tree))
    return [[columns[j][i] for j in range(len(columns))]
            for i in range(len(columns))]


def rref(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0]) if a else 0
    pivots = []
    row = 0
    for col in range(n):
        pivot = next((i for i in range(row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        q = a[row][col]
        a[row] = [x / q for x in a[row]]
        for i in range(m):
            if i != row and a[i][col]:
                q = a[i][col]
                a[i] = [a[i][j] - q * a[row][j] for j in range(n)]
        pivots.append(col)
        row += 1
        if row == m:
            break
    return a, pivots


def rank_q(matrix):
    return len(rref(matrix)[1])


def integer_kernel_basis(matrix):
    rr, pivots = rref(matrix)
    n = len(matrix[0])
    free = [j for j in range(n) if j not in pivots]
    out = []
    for f in free:
        v = [Fraction(0) for _ in range(n)]
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = -rr[i][f]
        den = 1
        for x in v:
            den = den * x.denominator // gcd(den, x.denominator)
        z = [int(x * den) for x in v]
        common = 0
        for x in z:
            common = gcd(common, abs(x))
        if common:
            z = [x // common for x in z]
        out.append(z)
    return out


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matrix_power(a, n):
    out = identity(len(a))
    for _ in range(n):
        out = matmul(a, out)
    return out


def determinant_int(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    total = 0
    for j, value in enumerate(matrix[0]):
        minor = [row[:j] + row[j + 1:] for row in matrix[1:]]
        total += (-1 if j % 2 else 1) * value * determinant_int(minor)
    return total


def kernel_saturation_index(kernel_basis):
    """GCD of maximal minors; 1 iff the generated rank-7 lattice is saturated."""
    minors = []
    for omitted_coordinate in range(8):
        square = [
            [vector[j] for vector in kernel_basis]
            for j in range(8) if j != omitted_coordinate
        ]
        minors.append(determinant_int(square))
    index = 0
    for minor in minors:
        index = gcd(index, abs(minor))
    return index, minors


def certificate():
    sv, se = source_data()
    tv, te = target_data()
    st, sn, sb = spanning_tree_cycle_basis(sv, se)
    tt, tn, tb = spanning_tree_cycle_basis(tv, te)
    assert len(sb) == len(tb) == 8
    As = singer_matrix(sv, se, sn, sb)
    At = singer_matrix(tv, te, tn, tb)
    edge_map = incidence_map_edge_indices()
    M = induced_h1_matrix(sb, sn, tb, tn, edge_map)
    K = integer_kernel_basis(M)
    saturation_index, kernel_maximal_minors = kernel_saturation_index(K)
    # A basis column of the image is selected from any nonzero column.
    image = next(([M[i][j] for i in range(8)]
                  for j in range(8) if any(M[i][j] for i in range(8))), [0] * 8)
    return {
        "source_tree_edge_indices": st,
        "source_chord_edge_indices": sn,
        "source_fundamental_cycle_basis": sb,
        "target_tree_edge_indices": tt,
        "target_chord_edge_indices": tn,
        "target_fundamental_cycle_basis": tb,
        "source_singer_matrix": As,
        "target_singer_matrix": At,
        "induced_H1_matrix": M,
        "induced_H1_rank": rank_q(M),
        "kernel_basis": K,
        "kernel_basis_count": len(K),
        "kernel_annihilated": all(
            all(sum(M[i][j] * v[j] for j in range(8)) == 0 for i in range(8))
            for v in K
        ),
        "kernel_basis_rank": rank_q([[K[j][i] for j in range(len(K))]
                                     for i in range(8)]),
        "kernel_saturation_index": saturation_index,\n        "kernel_maximal_minors": kernel_maximal_minors,\n        "kernel_is_saturated": saturation_index == 1,\n        "image_generator_coordinates": image,
        "source_singer_order_7": matrix_power(As, 7) == identity(8),
        "target_singer_order_7": matrix_power(At, 7) == identity(8),
        "equivariance_on_H1": matmul(At, M) == matmul(M, As),
        "source_H1_character": [8] + [1] * 6,
        "target_H1_character": [8] + [1] * 6,
        "scope": "explicit integral fundamental-cycle coordinates for the incidence-graph H1 map; not the original bipyramid 2-complex or Q6",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
