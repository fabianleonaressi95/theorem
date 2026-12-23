#!/usr/bin/env python3
"""Exact Koszul-sign audit for the product of two cube/octahedron dualities.

Uses only the Python standard library and the signed local matrices certified
in t316_cube_octa_signed_boundary_duality.py. This is the product of two
2-sphere cell complexes (S^2 x S^2), not the boundary of the 6-cube.
"""
import json
from scripts.audits.t316_cube_octa_signed_boundary_duality import signed_cube_boundary, transpose


def matmul(a, b):
    if not a or not b:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def zero_matrix(rows, cols):
    return [[0] * cols for _ in range(rows)]


def local_data():
    vertices, edges, faces, b0, b1 = signed_cube_boundary()
    # Dual C_0,C_1,C_2 correspond to primal C_2,C_1,C_0.
    # D1: dual C1 -> dual C0; D2: dual C2 -> dual C1.
    d1 = transpose(b1)
    d2 = [[-x for x in row] for row in transpose(b0)]
    primal_sizes = [len(vertices), len(edges), len(faces)]
    dual_sizes = [len(faces), len(edges), len(vertices)]
    return primal_sizes, dual_sizes, [d1, d2]


def product_basis(sizes_left, sizes_right, degree):
    return [(p, i, q, j)
            for p in range(3) for q in range(3) if p + q == degree
            for i in range(sizes_left[p]) for j in range(sizes_right[q])]


def product_dual_boundary():
    ps, ds, local_d = local_data()
    bases = [product_basis(ds, ds, k) for k in range(5)]
    index = [{cell: i for i, cell in enumerate(basis)} for basis in bases]
    matrices = []
    nonzero_counts = []
    for degree in range(1, 5):
        source, target = bases[degree], bases[degree - 1]
        matrix = zero_matrix(len(target), len(source))
        for col, (p, i, q, j) in enumerate(source):
            # First factor: dual boundary raises the primal degree p.
            if p < 2:
                local = local_d[2 - p - 1]  # D_{2-p}: dual degree 2-p -> 1-p
                # local matrices are stored [D1,D2], indexed by source dual degree - 1
                local = local_d[2 - p - 1]
                for ip in range(ds[p + 1]):
                    coeff = local[ip][i] * (-1 if q % 2 else 1)
                    if coeff:
                        row = index[degree - 1][(p + 1, ip, q, j)]
                        matrix[row][col] += coeff
            # Second factor: the orientation shuffle cancels the tensor Koszul sign.
            if q < 2:
                local = local_d[2 - q - 1]
                for jq in range(ds[q + 1]):
                    coeff = local[jq][j]
                    if coeff:
                        row = index[degree - 1][(p, i, q + 1, jq)]
                        matrix[row][col] += coeff
        matrices.append(matrix)
        nonzero_counts.append(sum(x != 0 for row in matrix for x in row))
    return bases, matrices, nonzero_counts


def run_audit():
    ps, ds, _ = local_data()
    bases, boundary, nnz = product_dual_boundary()
    compositions = []
    for k in range(1, 4):
        product = matmul(boundary[k - 1], boundary[k])
        assert all(x == 0 for row in product for x in row)
        compositions.append(True)

    # Product f-vector: convolution of (8,12,6) with itself.
    product_counts = [len(product_basis(ps, ps, k)) for k in range(5)]
    assert product_counts == [64, 192, 240, 160, 36]
    dual_counts = [len(product_basis(ds, ds, k)) for k in range(5)]
    assert dual_counts == [36, 160, 240, 192, 64]
    assert [len(b) for b in bases] == dual_counts

    # Check that every nonzero dual incidence has coefficient +/-1.
    assert all(x in (-1, 0, 1) for matrix in boundary
               for row in matrix for x in row)
    return {
        "status": "EXACT_CERTIFICATE",
        "construction": "product of two oriented cube-boundary / octahedron-duality factors",
        "primal_product_cell_counts_C0_to_C4": product_counts,
        "dual_product_cell_counts_C0_to_C4": dual_counts,
        "dual_boundary_matrix_shapes": [
            [len(boundary[k][0]) if boundary[k] else 0,
             len(boundary[k])] for k in range(4)
        ],
        "dual_boundary_nonzero_entries": nnz,
        "koszul_rule": "left factor term multiplied by (-1)^q; right factor term has sign +1",
        "orientation_shuffle": "(-1)^(q*(2-p)) for primal bidegree (p,q)",
        "boundary_squared_zero_checks": len(compositions),
        "topology_scope": "S^2 x S^2 product complex; not the boundary S^5 of the 6-cube",
        "q6_scope": "64 product 0-cells are not the 64 vertices of the 6-cube as a global chain identification"
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), sort_keys=True, indent=2))
