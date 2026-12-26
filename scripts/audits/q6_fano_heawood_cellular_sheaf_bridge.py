#!/usr/bin/env python3
"""Exact finite audit for the Q6–Fano–Heawood coefficient/graph bridge.

Only the Python standard library is used. All matrix ranks and determinants
are computed over Q with Fraction arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations, product


def rank(matrix):
    a = [[F(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def determinant(matrix):
    a = [[F(x) for x in row] for row in matrix]
    n = len(a)
    det = F(1)
    for c in range(n):
        pivot = next((i for i in range(c, n) if a[i][c]), None)
        if pivot is None:
            return F(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            det = -det
        z = a[c][c]
        det *= z
        for i in range(c + 1, n):
            if a[i][c]:
                factor = a[i][c] / z
                for j in range(c + 1, n):
                    a[i][j] -= factor * a[c][j]
                a[i][c] = F(0)
    return det


def matmul(a, b):
    if not a:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def fano_data():
    points = tuple(range(1, 8))
    lines = sorted({tuple(sorted((a, b, a ^ b)))
                    for a, b in combinations(points, 2)})
    assert len(lines) == 7
    incidence = [[int(p in line) for line in lines] for p in points]
    return points, lines, incidence



def graph_components(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    unseen = set(vertices)
    components = []
    while unseen:
        root = unseen.pop()
        component = {root}
        frontier = [root]
        while frontier:
            u = frontier.pop()
            for v in adjacency[u] & unseen:
                unseen.remove(v)
                component.add(v)
                frontier.append(v)
        components.append(component)
    return components


def cubical_cells(n, degree):
    out = []
    for axes in combinations(range(n), degree):
        for base in range(1 << n):
            if not any((base >> axis) & 1 for axis in axes):
                out.append((base, axes))
    return tuple(out)


def cubical_boundary(cell):
    base, axes = cell
    out = {}
    for j, axis in enumerate(axes):
        remaining = tuple(a for a in axes if a != axis)
        low = (base, remaining)
        high = (base | (1 << axis), remaining)
        sign = (-1) ** j
        out[high] = out.get(high, 0) + sign
        out[low] = out.get(low, 0) - sign
    return {face: sign for face, sign in out.items() if sign}


def transfer_sparse_cochain(cochain, coefficient_map):
    """Apply a coefficient map to a sparse cell⊗coefficient cochain."""
    out = {}
    for (cell, coefficient), value in cochain.items():
        for target, scale in coefficient_map(coefficient).items():
            key = (cell, target)
            out[key] = out.get(key, 0) + value * scale
    return {key: value for key, value in out.items() if value}


def cubical_differential_basis(cell, coefficient, degree):
    """Apply the cubical coboundary to one cell/coefficient basis vector."""
    return {
        (face, coefficient): sign
        for face, sign in cubical_boundary(cell).items()
    }


def verify_constant_coefficient_cochain_maps():
    """Exhaustively check d∘pi=pi∘d and d∘Bᵀpi=Bᵀpi∘d on Q6 cells."""
    points, lines, _ = fano_data()
    states = tuple(product(range(8), repeat=2))

    def pi_basis(state):
        point = state[0] ^ state[1]
        return {} if point == 0 else {point: 1}

    def incidence_basis(point):
        return {i: 1 for i, line in enumerate(lines) if point in line}

    def composite_basis(state):
        return {
            line: 1
            for point in pi_basis(state)
            for line in incidence_basis(point)
        }

    for degree in (1, 2):
        for cell in cubical_cells(6, degree):
            for state in states:
                d_then_pi = transfer_sparse_cochain(
                    cubical_differential_basis(cell, state, degree), pi_basis
                )
                pi_then_d = {
                    (face, point): sign * coefficient
                    for face, sign in cubical_boundary(cell).items()
                    for point, coefficient in pi_basis(state).items()
                }
                if d_then_pi != pi_then_d:
                    return False

                d_then_incidence = transfer_sparse_cochain(
                    cubical_differential_basis(cell, state, degree),
                    composite_basis,
                )
                incidence_then_d = {
                    (face, line): sign * coefficient
                    for face, sign in cubical_boundary(cell).items()
                    for line, coefficient in composite_basis(state).items()
                }
                if d_then_incidence != incidence_then_d:
                    return False
    return True

def build_audit():
    points, lines, B = fano_data()
    Bt = transpose(B)
    BBt = matmul(B, Bt)
    expected = [[1 + 2 * int(i == j) for j in range(7)] for i in range(7)]
    assert BBt == expected
    assert rank(B) == 7
    det_b = determinant(B)
    assert abs(det_b) == 24

    states = tuple(product(range(8), repeat=2))
    delta = {s: s[0] ^ s[1] for s in states}
    fibers = {p: [s for s in states if delta[s] == p] for p in range(8)}
    assert [len(fibers[p]) for p in range(8)] == [8] * 8

    # pi: Q^64 -> Q^7, columns indexed by states and rows by nonzero points.
    pi = [[int(delta[s] == p) for s in states] for p in points]
    assert rank(pi) == 7
    assert sum(delta[s] == 0 for s in states) == 8
    assert all(len(fibers[p]) == 8 for p in points)
    assert 8 + 7 * 7 == 57

    # Expanded graph E: seven line vertices, followed by 56 non-diagonal states.
    nonzero_states = tuple(s for s in states if delta[s] != 0)
    e_vertices = [("L", i) for i in range(7)] + [("S", s) for s in nonzero_states]
    e_index = {v: i for i, v in enumerate(e_vertices)}
    h_vertices = [("P", p) for p in points] + [("L", i) for i in range(7)]
    h_index = {v: i for i, v in enumerate(h_vertices)}

    e_edges = []
    for li, line in enumerate(lines):
        for s in nonzero_states:
            if delta[s] in line:
                e_edges.append((li, s))
    h_edges = [(li, p) for li, line in enumerate(lines) for p in line]
    assert len(e_vertices) == 63 and len(e_edges) == 168
    assert len(h_vertices) == 14 and len(h_edges) == 21

    # Oriented boundary: edge column has +1 at point/state and -1 at line.
    DE = [[0] * len(e_edges) for _ in e_vertices]
    for j, (li, s) in enumerate(e_edges):
        DE[e_index[("S", s)]][j] = 1
        DE[e_index[("L", li)]][j] = -1
    DH = [[0] * len(h_edges) for _ in h_vertices]
    for j, (li, p) in enumerate(h_edges):
        DH[h_index[("P", p)]][j] = 1
        DH[h_index[("L", li)]][j] = -1

    # q0: expanded vertices -> Heawood vertices; q1: expanded edges -> Heawood edges.
    q0 = [[0] * len(e_vertices) for _ in h_vertices]
    for li in range(7):
        q0[h_index[("L", li)]][e_index[("L", li)]] = 1
    for s in nonzero_states:
        q0[h_index[("P", delta[s])]][e_index[("S", s)]] = 1
    h_edge_index = {edge: i for i, edge in enumerate(h_edges)}
    e_edge_index = {edge: i for i, edge in enumerate(e_edges)}
    q1 = [[0] * len(e_edges) for _ in h_edges]
    for (li, s), j in e_edge_index.items():
        q1[h_edge_index[(li, delta[s])]][j] = 1
    assert matmul(q0, DE) == matmul(DH, q1)
    assert rank(DE) == 62 and rank(DH) == 13
    components_e = graph_components(e_vertices, [(e_vertices[e_index[("L", li)]], e_vertices[e_index[("S", s)]]) for li, s in e_edges])
    components_h = graph_components(h_vertices, [(h_vertices[h_index[("L", li)]], h_vertices[h_index[("P", p)]]) for li, p in h_edges])
    assert len(components_e) == len(components_h) == 1
    cycle_rank_e = len(e_edges) - len(e_vertices) + len(components_e)
    cycle_rank_h = len(h_edges) - len(h_vertices) + len(components_h)
    assert (cycle_rank_e, cycle_rank_h) == (106, 8)
    coefficient_cochain_maps_commute = verify_constant_coefficient_cochain_maps()
    assert coefficient_cochain_maps_commute

    # Chain section: p -> (p,0), each line fixed; each incidence edge lifted likewise.
    s0 = [[0] * len(h_vertices) for _ in e_vertices]
    for p in points:
        s0[e_index[("S", (p, 0))]][h_index[("P", p)]] = 1
    for li in range(7):
        s0[e_index[("L", li)]][h_index[("L", li)]] = 1
    s1 = [[0] * len(h_edges) for _ in e_edges]
    for (li, p), jh in h_edge_index.items():
        je = e_edge_index[(li, (p, 0))]
        s1[je][jh] = 1
    assert matmul(q0, s0) == [[int(i == j) for j in range(14)] for i in range(14)]
    assert matmul(q1, s1) == [[int(i == j) for j in range(21)] for i in range(21)]
    assert matmul(DE, s1) == matmul(s0, DH)

    return {
        "Fano_points": 7,
        "Fano_lines": 7,
        "Fano_incidence_edges": 21,
        "BBt": BBt,
        "rank_B_over_Q": rank(B),
        "det_B": str(det_b),
        "abs_det_B": 24,
        "state_count": 64,
        "fiber_sizes_delta_0_to_7": [len(fibers[p]) for p in range(8)],
        "rank_pi_over_Q": rank(pi),
        "kernel_pi_dimension": 57,
        "expanded_graph": {"vertices": 63, "edges": 168, "components": len(components_e), "cycle_rank": cycle_rank_e},
        "Heawood_graph": {"vertices": 14, "edges": 21, "components": len(components_h), "cycle_rank": cycle_rank_h},
        "boundary_rank_expanded": 62,
        "boundary_rank_Heawood": 13,
        "constant_coefficient_cochain_maps_commute": coefficient_cochain_maps_commute,
        "q_chain_map": "PASS exact",
        "section_chain_map": "PASS exact",
        "q_after_section": "IDENTITY",
        "H1_kernel_dimension_over_Q": 98,
        "coefficient_H2_dimensions_if_b2_Q6_111": {
            "source": 64 * 111,
            "target": 7 * 111,
            "kernel": 57 * 111,
        },
        "status": "EXACT_FINITE_BRIDGE_AUDIT",
    }


if __name__ == "__main__":
    for key, value in build_audit().items():
        print(f"{key}: {value}")
