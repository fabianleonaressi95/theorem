"""Exact cubical-grid refinements of the 2-skeleton of the six-cube Q6.

This is a combinatorial DEC/FEEC scaffold on a singular 2-complex. It does
not claim a continuum limit, a Riemannian manifold structure, or Mosco
convergence. Incidence matrices are exact integer sparse matrices.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product
from typing import Dict, Iterable, Tuple

import numpy as np
from scipy.sparse import coo_matrix, csr_matrix, diags

Vertex = Tuple[int, int, int, int, int, int]
Edge = Tuple[Vertex, Vertex]
Face = Tuple[Vertex, Vertex, Vertex, Vertex]


@dataclass(frozen=True)
class Q6Refinement:
    n: int
    vertices: Tuple[Vertex, ...]
    edges: Tuple[Edge, ...]
    faces: Tuple[Face, ...]
    d0: csr_matrix
    d1: csr_matrix

    @property
    def cell_counts(self) -> Tuple[int, int, int]:
        return len(self.vertices), len(self.edges), len(self.faces)

    @property
    def euler_characteristic(self) -> int:
        v, e, f = self.cell_counts
        return v - e + f


def _edge_key(a: Vertex, b: Vertex) -> Edge:
    return (a, b) if a < b else (b, a)


def build_q6_two_skeleton_refinement(n: int = 1) -> Q6Refinement:
    """Subdivide every square of the Q6 2-skeleton into n x n squares.

    A vertex belongs to the cubical 2-skeleton iff at most two of its six
    coordinates are strictly between 0 and n. Shared cells are identified
    by their global integer-coordinate tuples.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be a positive integer")

    vertices, edges, faces = set(), set(), []
    for i, j in combinations(range(6), 2):
        fixed_axes = [axis for axis in range(6) if axis not in (i, j)]
        for fixed_values in product((0, n), repeat=4):
            base = [0] * 6
            for axis, value in zip(fixed_axes, fixed_values):
                base[axis] = value

            for a in range(n + 1):
                for b in range(n + 1):
                    p = list(base)
                    p[i], p[j] = a, b
                    vertices.add(tuple(p))

            for a in range(n):
                for b in range(n + 1):
                    p = list(base)
                    p[i], p[j] = a, b
                    q = list(p)
                    q[i] += 1
                    edges.add(_edge_key(tuple(p), tuple(q)))

            for a in range(n + 1):
                for b in range(n):
                    p = list(base)
                    p[i], p[j] = a, b
                    q = list(p)
                    q[j] += 1
                    edges.add(_edge_key(tuple(p), tuple(q)))

            for a in range(n):
                for b in range(n):
                    p00 = list(base)
                    p00[i], p00[j] = a, b
                    p10 = list(p00)
                    p10[i] += 1
                    p11 = list(p10)
                    p11[j] += 1
                    p01 = list(p00)
                    p01[j] += 1
                    faces.append((tuple(p00), tuple(p10), tuple(p11), tuple(p01)))

    vertex_list = tuple(sorted(vertices))
    edge_list = tuple(sorted(edges))
    face_list = tuple(sorted(faces))
    vertex_index: Dict[Vertex, int] = {v: i for i, v in enumerate(vertex_list)}
    edge_index: Dict[Edge, int] = {e: i for i, e in enumerate(edge_list)}

    d0_rows, d0_cols, d0_data = [], [], []
    for row, (a, b) in enumerate(edge_list):
        d0_rows.extend((row, row))
        d0_cols.extend((vertex_index[a], vertex_index[b]))
        d0_data.extend((-1, 1))
    d0 = coo_matrix(
        (np.asarray(d0_data, dtype=np.int8), (d0_rows, d0_cols)),
        shape=(len(edge_list), len(vertex_list)), dtype=np.int8,
    ).tocsr()

    d1_rows, d1_cols, d1_data = [], [], []
    for row, (p00, p10, p11, p01) in enumerate(face_list):
        for a, b in ((p00, p10), (p10, p11), (p11, p01), (p01, p00)):
            d1_rows.append(row)
            d1_cols.append(edge_index[_edge_key(a, b)])
            d1_data.append(1 if a < b else -1)
    d1 = coo_matrix(
        (np.asarray(d1_data, dtype=np.int8), (d1_rows, d1_cols)),
        shape=(len(face_list), len(edge_list)), dtype=np.int8,
    ).tocsr()

    return Q6Refinement(n, vertex_list, edge_list, face_list, d0, d1)


def expected_cell_counts(n: int) -> Tuple[int, int, int]:
    """Closed-form counts for the globally identified square-grid refinement."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be a positive integer")
    vertices = 64 + 192 * (n - 1) + 240 * (n - 1) ** 2
    edges = 192 * n + 480 * n * (n - 1)
    faces = 240 * n * n
    return vertices, edges, faces


def diagonal_hodge_stars(
    complex_: Q6Refinement,
    weights0: Iterable[float] | None = None,
    weights1: Iterable[float] | None = None,
    weights2: Iterable[float] | None = None,
):
    """Build positive diagonal reference inner products, not geometric masses.

    Defaults are identity weights. They are an algebraic baseline, not
    Whitney/DEC quadrature or a continuum-consistent Hodge star.
    """
    matrices = []
    for k, (size, values) in enumerate(zip(complex_.cell_counts,
                                           (weights0, weights1, weights2))):
        data = (np.ones(size, dtype=float) if values is None
                else np.asarray(tuple(values), dtype=float))
        if data.shape != (size,):
            raise ValueError(f"weights{k} must have shape ({size},)")
        if not np.all(np.isfinite(data)) or np.any(data <= 0):
            raise ValueError(f"weights{k} must be finite and strictly positive")
        matrices.append(diags(data, format="csr"))
    return tuple(matrices)


def hodge_laplacians(complex_: Q6Refinement, stars=None):
    """Return degree-0, 1, 2 Hodge Laplacians for positive diagonal stars."""
    m0, m1, m2 = diagonal_hodge_stars(complex_) if stars is None else stars
    inv0 = diags(1.0 / m0.diagonal(), format="csr")
    inv1 = diags(1.0 / m1.diagonal(), format="csr")
    delta1 = inv0 @ complex_.d0.T @ m1
    delta2 = inv1 @ complex_.d1.T @ m2
    lap0 = delta1 @ complex_.d0
    lap1 = complex_.d0 @ delta1 + delta2 @ complex_.d1
    lap2 = complex_.d1 @ delta2
    return lap0.tocsr(), lap1.tocsr(), lap2.tocsr()


def build_report(n_values=(1, 2, 4, 8)):
    rows = []
    for n in n_values:
        complex_ = build_q6_two_skeleton_refinement(int(n))
        expected = expected_cell_counts(int(n))
        boundary_product = complex_.d1 @ complex_.d0
        rows.append({
            "n": int(n),
            "cell_counts": list(complex_.cell_counts),
            "expected_cell_counts": list(expected),
            "counts_match": complex_.cell_counts == expected,
            "euler_characteristic": complex_.euler_characteristic,
            "boundary_squared_zero": boundary_product.nnz == 0,
            "d0_nnz": int(complex_.d0.nnz),
            "d1_nnz": int(complex_.d1.nnz),
        })
    return {
        "model": "cubical-grid subdivision of the Q6 2-skeleton",
        "status": "exact combinatorial construction; continuum convergence open",
        "rows": rows,
        "all_exact_checks_passed": all(
            row["counts_match"] and row["euler_characteristic"] == 112
            and row["boundary_squared_zero"] for row in rows
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(build_report(), indent=2))
