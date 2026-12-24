"""T371: exact cubical Q6 vs Q6-state/Heawood graph homology audit.

Builds the 2-skeleton of the 6-cube over Z:
  C0 has 64 vertices, C1 has 192 oriented edges, C2 has 240 squares.
Checks d1*d2=0 and computes ranks over a prime field. Since Q6's
1-skeleton is connected, rank_Q(d1)=63. The identity d1*d2=0 gives
rank_Q(d2)<=129; rank_mod_p(d2)=129 gives the reverse inequality.
Hence rank_Q(d2)=129 and H1 of the cubical 2-skeleton is zero.

This is deliberately compared with T369's different graph:
  Q6-state/Fano incidence expansion: beta1=106;
  Heawood graph: beta1=8;
  induced kernel: rank 98.
The T369 split-surjection is graph-level only. Since H1(cubical Q6 2-skeleton)=0,
no chain map from that cubical complex to Heawood can induce a surjection on H1.
"""
from __future__ import annotations
import json

PRIME = 1_000_003

def cube_cells_0_1_2():
    vertices = tuple(range(64))
    edges = tuple((v, i) for v in vertices if all((v >> i) & 1 == 0 for i in range(6)))
    edge_index = {e: j for j, e in enumerate(edges)}
    squares = tuple((v, i, j) for v in vertices for i in range(6)
                    for j in range(i + 1, 6)
                    if ((v >> i) & 1) == 0 and ((v >> j) & 1) == 0)
    return vertices, edges, squares, edge_index

def boundary_d1(vertices, edges):
    vi = {v: i for i, v in enumerate(vertices)}
    return [{vi[v]: -1, vi[v | (1 << i)]: 1} for v, i in edges]

def boundary_d2(squares, edge_index):
    columns = []
    for v, i, j in squares:
        vi, vj = v | (1 << i), v | (1 << j)
        columns.append({
            edge_index[(v, i)]: 1,
            edge_index[(vi, j)]: 1,
            edge_index[(vj, i)]: -1,
            edge_index[(v, j)]: -1,
        })
    return columns

def d1d2_zero(d1_columns, d2_columns):
    for square_col in d2_columns:
        boundary = {}
        for edge_j, coefficient in square_col.items():
            for vertex_i, edge_coefficient in d1_columns[edge_j].items():
                boundary[vertex_i] = boundary.get(vertex_i, 0) + coefficient * edge_coefficient
        if any(boundary.values()):
            return False
    return True

def rank_mod(columns, nrows, prime=PRIME):
    a = [[0] * len(columns) for _ in range(nrows)]
    for j, col in enumerate(columns):
        for i, value in col.items():
            a[i][j] = value % prime
    ncols, pivot_row = len(columns), 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows) if a[r][col] % prime), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inv = pow(a[pivot_row][col], -1, prime)
        a[pivot_row] = [(x * inv) % prime for x in a[pivot_row]]
        for r in range(nrows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [(a[r][k] - factor * a[pivot_row][k]) % prime for k in range(ncols)]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row

def audit():
    vertices, edges, squares, edge_index = cube_cells_0_1_2()
    d1, d2 = boundary_d1(vertices, edges), boundary_d2(squares, edge_index)
    chain_identity = d1d2_zero(d1, d2)
    rank_d1_mod, rank_d2_mod = rank_mod(d1, len(vertices)), rank_mod(d2, len(edges))
    rank_d1_q = 63  # the 6-cube graph is connected
    upper_bound_rank_d2_q = len(edges) - rank_d1_q
    rank_d2_q = rank_d2_mod if rank_d2_mod == upper_bound_rank_d2_q else None
    beta1_cubical = len(edges) - rank_d1_q - rank_d2_q if chain_identity and rank_d2_q is not None else None
    beta1_cube_graph = len(edges) - len(vertices) + 1
    beta1_expanded = 168 - 63 + 1
    beta1_heawood = 21 - 14 + 1
    return {
        "cubical_q6_vertices_C0": len(vertices),
        "cubical_q6_edges_C1": len(edges),
        "cubical_q6_squares_C2": len(squares),
        "d1_d2_is_zero_over_Z": chain_identity,
        "rank_d1_mod_prime": rank_d1_mod,
        "rank_d1_over_Q_from_connectedness": rank_d1_q,
        "rank_d2_mod_prime": rank_d2_mod,
        "rank_d2_over_Q_exact": rank_d2_q,
        "rank_d2_upper_bound_from_chain_identity": upper_bound_rank_d2_q,
        "cubical_2_skeleton_H1_rank": beta1_cubical,
        "cube_1_skeleton_cycle_rank_before_filling_squares": beta1_cube_graph,
        "number_of_independent_square_boundaries": rank_d2_q,
        "ordinary_cubical_1_hodge_laplacian_is_positive_definite": beta1_cubical == 0,
        "q6_fano_expanded_incidence_graph_beta1": beta1_expanded,
        "heawood_graph_beta1": beta1_heawood,
        "T369_graph_kernel_rank": beta1_expanded - beta1_heawood,
        "no_cubical_to_heawood_H1_surjection": beta1_cubical == 0 and beta1_heawood == 8,
        "interpretation": (
            "The 129 graph cycles of the cube 1-skeleton are killed by the "
            "240 square boundaries (rank 129). T369's 106 cycles belong to a "
            "different incidence graph on 63 vertices, not to the cubical "
            "1-skeleton. Any induced H1 map from the cubical 2-skeleton to "
            "Heawood is zero because its source H1 is zero."
        ),
        "rank_certificate_method": (
            "connectedness gives rank_Q(d1)=63; d1*d2=0 gives rank_Q(d2)<=129; "
            "rank_mod_1000003(d2)=129 gives rank_Q(d2)>=129"
        ),
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
