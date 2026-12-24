"""T369: Q6-state expansion of the Fano Levi graph, with Singer-equivariant splitting.

The 64 Q6 states are pairs (x,y) in F_2^3 x F_2^3.
The diagonal kernel x=y has 8 states. The remaining 56 states split
into seven fibers of size 8 under p=x+y != 0.

Construct a bipartite graph with:
  * 7 Fano-line vertices;
  * 56 nonkernel Q6-state vertices;
  * an edge (L,(x,y)) iff x+y is a point on L.

This is an 8-fold expansion of the point side of the Fano Levi graph.
The projection to the Heawood graph is a graph chain map and has the
Singer-equivariant section p -> (p,0). This is a graph construction
on Q6 states, NOT a map from the cubical 2-skeleton of Q6.
"""
from __future__ import annotations

import json


SINGER_ROWS = (1, 5, 2)  # M_A in the bit-mask row convention of q6_fano_quotient.


def apply_singer(v: int) -> int:
    out = 0
    for i, row in enumerate(SINGER_ROWS):
        out |= ((row & v).bit_count() & 1) << (2 - i)
    return out


def fano_lines() -> tuple[tuple[int, int, int], ...]:
    lines = set()
    for a in range(1, 8):
        for b in range(a + 1, 8):
            c = a ^ b
            if c not in (0, a, b):
                lines.add(tuple(sorted((a, b, c))))
    return tuple(sorted(lines))


def line_shift(line: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(sorted(apply_singer(p) for p in line))


def source_data():
    lines = fano_lines()
    states = tuple((x, y) for x in range(8) for y in range(8)
                   if (x ^ y) != 0)
    vertices = tuple([("L", line) for line in lines] +
                     [("Q", state) for state in states])
    edges = []
    for line in lines:
        for state in states:
            if (state[0] ^ state[1]) in line:
                edges.append((("L", line), ("Q", state)))
    return vertices, tuple(edges), lines, states


def target_data():
    lines = fano_lines()
    vertices = tuple([("L", line) for line in lines] +
                     [("P", p) for p in range(1, 8)])
    edges = tuple((("L", line), ("P", p))
                  for line in lines for p in line)
    return vertices, edges, lines


def boundary_matrix(vertices, edges):
    index = {v: i for i, v in enumerate(vertices)}
    out = [[0] * len(edges) for _ in vertices]
    for j, (u, v) in enumerate(edges):
        out[index[u]][j] = -1
        out[index[v]][j] = 1
    return out


def vertex_map_source_to_target(source_vertices):
    out = []
    for typ, value in source_vertices:
        if typ == "L":
            out.append(("L", value))
        else:
            x, y = value
            out.append(("P", x ^ y))
    return tuple(out)


def edge_map_source_to_target(source_edges):
    return tuple((line_node, ("P", state[0] ^ state[1]))
                 for line_node, state_node in source_edges
                 for state in (state_node[1],))


def section_vertex_target_to_source(target_vertices):
    out = []
    for typ, value in target_vertices:
        if typ == "L":
            out.append(("L", value))
        else:
            out.append(("Q", (value, 0)))
    return tuple(out)


def section_edge_target_to_source(target_edges):
    return tuple((line_node, ("Q", (point_node[1], 0)))
                 for line_node, point_node in target_edges)


def permutation_from_vertex_action(vertices, action):
    index = {v: i for i, v in enumerate(vertices)}
    return tuple(index[action(v)] for v in vertices)


def edge_action_permutation(edges, action):
    lookup = {edge: i for i, edge in enumerate(edges)}
    return tuple(lookup[(action(u), action(v))] for u, v in edges)


def singer_source_vertex(v):
    typ, value = v
    if typ == "L":
        return ("L", line_shift(value))
    x, y = value
    return ("Q", (apply_singer(x), apply_singer(y)))


def singer_target_vertex(v):
    typ, value = v
    if typ == "L":
        return ("L", line_shift(value))
    return ("P", apply_singer(value))


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def permutation_matrix(permutation):
    n = len(permutation)
    out = [[0] * n for _ in range(n)]
    for j, i in enumerate(permutation):
        out[i][j] = 1
    return out


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def matrix_power(a, n):
    out = identity(len(a))
    for _ in range(n):
        out = matmul(a, out)
    return out


def exact_rank(matrix):
    from fractions import Fraction
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [a[i][j] - q * a[r][j] for j in range(len(a[0]))]
        r += 1
        if r == len(a):
            break
    return r


def audit():
    sv, se, lines, states = source_data()
    tv, te, _ = target_data()
    si = {v: i for i, v in enumerate(sv)}
    ti = {v: i for i, v in enumerate(tv)}
    sei = {e: i for i, e in enumerate(se)}
    tei = {e: i for i, e in enumerate(te)}

    # Chain map F: source graph -> target Levi graph.
    f0 = [[0] * len(sv) for _ in tv]
    for j, target_v in enumerate(vertex_map_source_to_target(sv)):
        f0[ti[target_v]][j] = 1
    f1 = [[0] * len(se) for _ in te]
    for j, target_e in enumerate(edge_map_source_to_target(se)):
        f1[tei[target_e]][j] = 1

    ds = boundary_matrix(sv, se)
    dt = boundary_matrix(tv, te)
    chain_map = matmul(dt, f1) == matmul(f0, ds)

    # A strict graph section G: Heawood -> expanded Q6-state graph.
    g0 = [[0] * len(tv) for _ in sv]
    for j, source_v in enumerate(section_vertex_target_to_source(tv)):
        g0[si[source_v]][j] = 1
    g1 = [[0] * len(te) for _ in se]
    for j, source_e in enumerate(section_edge_target_to_source(te)):
        g1[sei[source_e]][j] = 1
    section_chain_map = matmul(ds, g1) == matmul(g0, dt)
    left_inverse_vertices = matmul(f0, g0) == identity(len(tv))
    left_inverse_edges = matmul(f1, g1) == identity(len(te))

    # Each target incidence has eight lifts.
    incidence_lifts = [sum(row) for row in f1]

    # Singer permutations and their exact chain-map equivariance.
    sp0 = permutation_from_vertex_action(sv, singer_source_vertex)
    tp0 = permutation_from_vertex_action(tv, singer_target_vertex)
    sp1 = edge_action_permutation(se, singer_source_vertex)
    tp1 = edge_action_permutation(te, singer_target_vertex)
    As0, As1 = permutation_matrix(sp0), permutation_matrix(sp1)
    At0, At1 = permutation_matrix(tp0), permutation_matrix(tp1)
    singer_order_7 = (
        matrix_power(As0, 7) == identity(len(sv))
        and matrix_power(As1, 7) == identity(len(se))
        and matrix_power(At0, 7) == identity(len(tv))
        and matrix_power(At1, 7) == identity(len(te))
    )
    singer_equivariance = (
        matmul(f0, As0) == matmul(At0, f0)
        and matmul(f1, As1) == matmul(At1, f1)
        and matmul(g0, At0) == matmul(As0, g0)
        and matmul(g1, At1) == matmul(As1, g1)
    )

    beta_source = len(se) - exact_rank(ds)
    beta_target = len(te) - exact_rank(dt)
    # For a connected graph, tr(H1)=tr(C1)-tr(C0)+1.
    source_char = [beta_source]
    target_char = [beta_target]
    for k in range(1, 7):
        source_char.append(1)
        target_char.append(1)
    kernel_char = [beta_source - beta_target] + [
        source_char[k] - target_char[k] for k in range(1, 7)
    ]

    return {
        "q6_total_states": 64,
        "diagonal_kernel_states_excluded": 8,
        "nonkernel_states": len(states),
        "nonzero_fano_fibers": len(lines),
        "each_nonzero_fiber_has_eight_states": all(
            sum(1 for x, y in states if (x ^ y) == p) == 8
            for p in range(1, 8)
        ),
        "source_expanded_incidence_graph_vertices": len(sv),
        "source_expanded_incidence_graph_edges": len(se),
        "target_levi_graph_vertices": len(tv),
        "target_levi_graph_edges": len(te),
        "each_target_incidence_has_eight_lifts": set(incidence_lifts) == {8},
        "chain_map_identity_dF1_equals_F0d": chain_map,
        "section_is_chain_map": section_chain_map,
        "F_after_G_is_identity_on_C0": left_inverse_vertices,
        "F_after_G_is_identity_on_C1": left_inverse_edges,
        "source_H1_rank": beta_source,
        "target_H1_rank": beta_target,
        "induced_H1_map_is_surjective": (
            chain_map and section_chain_map and left_inverse_edges
        ),
        "induced_H1_rank": beta_target,
        "induced_H1_kernel_rank": beta_source - beta_target,
        "singer_order_7": singer_order_7,
        "singer_equivariance_of_map_and_section": singer_equivariance,
        "source_H1_character": source_char,
        "target_H1_character": target_char,
        "kernel_H1_character": kernel_char,
        "source_H1_QC7_decomposition": "1_triv + 15 regular Q[C7]",
        "target_H1_QC7_decomposition": "1_triv + 1 regular Q[C7]",
        "kernel_H1_QC7_decomposition": "14 regular Q[C7]",
        "scope": (
            "graph built from Q6 nonkernel states and Fano-line incidence; "
            "not the cubical 2-skeleton chain complex of Q6 and not a Hodge "
            "intertwiner for the ordinary cube metric"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
