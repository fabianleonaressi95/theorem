#!/usr/bin/env python3
"""Exact Koszul-sign audit for the product of two cube/octahedron dualities.

Uses only the Python standard library and the signed local matrices certified
in t316_cube_octa_signed_boundary_duality.py. This is S^2 x S^2, not the
boundary of the 6-cube.
"""
import json
import sys
from pathlib import Path

# Executing this file directly sets sys.path to scripts/audits, not the repo root.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.t316_cube_octa_signed_boundary_duality import signed_cube_boundary, transpose


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def basis(sizes_left, sizes_right, total_degree):
    return [(p, i, q, j)
            for p in range(3) for q in range(3) if p + q == total_degree
            for i in range(sizes_left[p]) for j in range(sizes_right[q])]


def dual_basis(primal_sizes, dual_degree):
    # A dual cell to a primal (p,q)-cell has degree 4-p-q.
    return [(p, i, q, j)
            for p in range(3) for q in range(3) if 4 - p - q == dual_degree
            for i in range(primal_sizes[p]) for j in range(primal_sizes[q])]


def local_data():
    vertices, edges, faces, b0, b1 = signed_cube_boundary()
    # D1 has shape 6x12; D2 has shape 12x8.
    d1 = transpose(b1)
    d2 = [[-x for x in row] for row in transpose(b0)]
    primal_sizes = [len(vertices), len(edges), len(faces)]
    return primal_sizes, [d1, d2]


def product_dual_boundary():
    ps, local_d = local_data()
    bases = [dual_basis(ps, k) for k in range(5)]
    indices = [{cell: i for i, cell in enumerate(items)} for items in bases]
    matrices, nnz = [], []
    for degree in range(1, 5):
        source, target = bases[degree], bases[degree - 1]
        matrix = [[0] * len(source) for _ in range(len(target))]
        for col, (p, i, q, j) in enumerate(source):
            # Local D_{2-p} maps a dual cell over primal degree p
            # to the dual cell over a primal (p+1)-cell.
            if p < 2:
                local = local_d[1 - p]  # [D1,D2], hence p=0 -> D2
                for ip in range(ps[p + 1]):
                    coefficient = local[ip][i] * (-1 if q % 2 else 1)
                    if coefficient:
                        row = indices[degree - 1][(p + 1, ip, q, j)]
                        matrix[row][col] += coefficient
            # The right-factor term has sign +1 after the orientation shuffle.
            if q < 2:
                local = local_d[1 - q]
                for jq in range(ps[q + 1]):
                    coefficient = local[jq][j]
                    if coefficient:
                        row = indices[degree - 1][(p, i, q + 1, jq)]
                        matrix[row][col] += coefficient
        matrices.append(matrix)
        nnz.append(sum(x != 0 for row in matrix for x in row))
    return bases, matrices, nnz


def run_audit():
    ps, _ = local_data()
    primal_counts = [len(basis(ps, ps, k)) for k in range(5)]
    dual_counts = [len(dual_basis(ps, k)) for k in range(5)]
    bases, boundary, nnz = product_dual_boundary()
    assert primal_counts == [64, 192, 240, 160, 36]
    assert dual_counts == [36, 160, 240, 192, 64]
    assert [len(x) for x in bases] == dual_counts
    assert nnz == [288, 864, 960, 384]
    assert all(x in (-1, 0, 1) for m in boundary for row in m for x in row)
    for k in range(1, 4):
        composed = matmul(boundary[k - 1], boundary[k])
        assert all(x == 0 for row in composed for x in row)
    return {
        "status": "EXACT_CERTIFICATE",
        "construction": "product of two oriented cube-boundary / octahedron-duality factors",
        "primal_product_cell_counts_C0_to_C4": primal_counts,
        "dual_product_cell_counts_C0_to_C4": dual_counts,
        "dual_boundary_matrix_shapes": [
            [len(boundary[k]), len(boundary[k][0])] for k in range(4)
        ],
        "dual_boundary_nonzero_entries": nnz,
        "koszul_rule": "left factor term multiplied by (-1)^q; right factor term has sign +1",
        "orientation_shuffle": "(-1)^(q*(2-p)) for primal bidegree (p,q)",
        "boundary_squared_zero_checks": 3,
        "topology_scope": "S^2 x S^2 product complex; not the boundary S^5 of the 6-cube",
        "q6_scope": "64 product 0-cells are not a global chain identification with the 64 vertices of the 6-cube"
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), sort_keys=True, indent=2))
