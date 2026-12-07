#!/usr/bin/env python3
"""Build the nested cubical six-cube reference mesh and Q1 polar prolongation.

Requires: numpy, scipy.
This is the topology/prolongation stage only. It deliberately does not pretend
that a refined gauged curvature operator or Mosco convergence has been tested.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix


DIM = 6


def cell_key_to_dim(key: tuple[int, ...]) -> int:
    # Even entries denote vertices; odd entries denote oriented unit intervals.
    return sum(value % 2 for value in key)


def enumerate_cells(level: int):
    n = 2**level
    keys_by_dim = [[] for _ in range(DIM + 1)]
    for key in itertools.product(range(2 * n + 1), repeat=DIM):
        keys_by_dim[cell_key_to_dim(key)].append(key)
    ids = [{key: i for i, key in enumerate(keys)} for keys in keys_by_dim]
    return n, keys_by_dim, ids


def incidence_matrices(keys_by_dim, ids):
    matrices = []
    for degree in range(DIM):
        rows, cols, data = [], [], []
        for col, key in enumerate(keys_by_dim[degree + 1]):
            interval_axes = [axis for axis, value in enumerate(key) if value % 2]
            for position, axis in enumerate(interval_axes):
                lower = list(key)
                upper = list(key)
                lower[axis] -= 1
                upper[axis] += 1
                sign = -1 if position % 2 == 0 else 1
                rows.extend((ids[degree][tuple(lower)], ids[degree][tuple(upper)]))
                cols.extend((col, col))
                data.extend((sign, -sign))
        matrix = coo_matrix(
            (np.asarray(data, dtype=np.int64), (rows, cols)),
            shape=(len(keys_by_dim[degree]), len(keys_by_dim[degree + 1])),
            dtype=np.int64,
        ).tocsr()
        matrix.sum_duplicates()
        matrices.append(matrix)
    return matrices


def q1_vertex_prolongation(level: int, coarse_level: int = 0):
    """Tensor-product Q1 nodal interpolation from coarse cube corners.

    The current reference coarse mesh is level 0, whose vertices are the 64
    bit-labelled Q6 corners. For level m, evaluate the 64 multilinear corner
    shape functions at every fine-grid vertex.
    """
    if coarse_level != 0:
        raise NotImplementedError("This first implementation prolongs from level 0.")
    n = 2**level
    fine_points = list(itertools.product(range(n + 1), repeat=DIM))
    rows, cols, data = [], [], []
    for row, point in enumerate(fine_points):
        x = [coordinate / n for coordinate in point]
        for vertex in range(2**DIM):
            bits = [(vertex >> axis) & 1 for axis in range(DIM)]
            weight = 1.0
            for axis, bit in enumerate(bits):
                weight *= x[axis] if bit else (1.0 - x[axis])
            if weight != 0.0:
                rows.append(row)
                cols.append(vertex)
                data.append(weight)
    return coo_matrix(
        (np.asarray(data, dtype=float), (rows, cols)),
        shape=(len(fine_points), 2**DIM),
    ).tocsr(), fine_points


def polar_vertices():
    plus = [v for v in range(2**DIM) if v.bit_count() >= DIM - 1]
    minus = [v for v in range(2**DIM) if v.bit_count() <= 1]
    return plus, minus


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", type=int, default=1, choices=range(0, 4))
    parser.add_argument("--output", type=Path, default=Path("audits/Q6_POLAR_REFERENCE_MESH.json"))
    args = parser.parse_args()

    n, keys, ids = enumerate_cells(args.level)
    incidence = incidence_matrices(keys, ids)
    d2_zero = []
    for degree in range(DIM - 1):
        product = incidence[degree + 1] @ incidence[degree]
        d2_zero.append(product.nnz == 0)

    prolongation, fine_points = q1_vertex_prolongation(args.level)
    plus, minus = polar_vertices()
    p_plus = prolongation[:, plus].toarray()
    p_minus = prolongation[:, minus].toarray()

    # Each restricted Q1 map must have full column rank (seven) on this mesh.
    rank_plus = int(np.linalg.matrix_rank(p_plus))
    rank_minus = int(np.linalg.matrix_rank(p_minus))
    summary = {
        "dimension": DIM,
        "level": args.level,
        "subdivisions_per_axis": n,
        "mesh_spacing": 1.0 / n,
        "cell_counts_by_degree": [len(group) for group in keys],
        "incidence_shapes": [list(matrix.shape) for matrix in incidence],
        "d_squared_zero_exact": d2_zero,
        "d_squared_zero_all_degrees": all(d2_zero),
        "fine_vertex_count": len(fine_points),
        "coarse_q6_vertex_count": 2**DIM,
        "polar_plus_vertices": plus,
        "polar_minus_vertices": minus,
        "polar_caps_antipodal": all((v ^ (2**DIM - 1)) in minus for v in plus),
        "q1_prolongation_shape": list(prolongation.shape),
        "q1_polar_plus_rank": rank_plus,
        "q1_polar_minus_rank": rank_minus,
        "q1_polar_rank_preserved": rank_plus == 7 and rank_minus == 7,
        "scope": "topology and Q1 prolongation only; no gauged F_h or Mosco test",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    if not summary["d_squared_zero_all_degrees"]:
        raise SystemExit("FAIL: cubical incidence does not satisfy d^2=0")
    if not summary["q1_polar_rank_preserved"]:
        raise SystemExit("FAIL: Q1 prolongation did not preserve the polar subspace rank")


if __name__ == "__main__":
    main()
