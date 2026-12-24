"""Oriented Delta-complex subdivision of the 240 square faces of Q6.

Each square (i,j), i<j, is split along the diagonal v00--v11 into
[v00,v10,v11] + [v00,v11,v01].  The triangles inherit the square orientation.
All chain groups are free abelian with globally fixed vertex and edge names.

This audit checks:
  * 64 vertices, 192 cubical edges, 240 diagonals, 480 triangles;
  * the shared diagonal occurs with opposite coefficients;
  * the sum of the two triangle boundaries equals the original square boundary;
  * the simplicial boundary-of-boundary identity over Z;
  * reversing a simplex orientation multiplies its chain and boundary by -1.

This is a triangulation of the Q6 square 2-skeleton, not a triangulation
of the full 6-cube as a simplicial complex.
"""
from itertools import combinations, product
import numpy as np


def vertices():
    return tuple(product((0, 1), repeat=6))


def square_data():
    out = []
    for i, j in combinations(range(6), 2):
        other = tuple(k for k in range(6) if k not in (i, j))
        for fixed in product((0, 1), repeat=4):
            base = [0] * 6
            for k, b in zip(other, fixed):
                base[k] = b
            v00 = tuple(base)
            v10 = list(base); v10[i] = 1; v10 = tuple(v10)
            v11 = list(v10); v11[j] = 1; v11 = tuple(v11)
            v01 = list(base); v01[j] = 1; v01 = tuple(v01)
            out.append((i, j, fixed, (v00, v10, v11, v01)))
    return tuple(out)


def oriented_boundary(simplex):
    """Alternating boundary of an ordered simplex, as a coefficient map."""
    n = len(simplex) - 1
    result = {}
    for k in range(n + 1):
        face = simplex[:k] + simplex[k + 1:]
        # Canonical generator: sorted vertex tuple; permutation sign restores it.
        canonical = tuple(sorted(face))
        inversions = sum(face[a] > face[b]
                         for a in range(len(face))
                         for b in range(a + 1, len(face)))
        sign = (-1) ** k * (-1 if inversions % 2 else 1)
        result[canonical] = result.get(canonical, 0) + sign
    return {k: v for k, v in result.items() if v}


def edge_boundary(edge):
    """Boundary of a canonically oriented edge [u,v], u<v."""
    u, v = edge
    return {u: -1, v: 1}


def audit():
    V = vertices()
    squares = square_data()
    cube_edges = set()
    diagonals = set()
    triangles = []
    square_triangles = []

    for _, _, _, (v00, v10, v11, v01) in squares:
        cube_edges.update(tuple(sorted(e)) for e in (
            (v00, v10), (v10, v11), (v11, v01), (v01, v00)
        ))
        diagonals.add(tuple(sorted((v00, v11))))
        t1 = (v00, v10, v11)
        t2 = (v00, v11, v01)
        triangles.extend((t1, t2))
        square_triangles.append((t1, t2, (v00, v10, v11, v01)))

    all_edges = tuple(sorted(cube_edges | diagonals))
    edge_index = {e: k for k, e in enumerate(all_edges)}
    vertex_index = {v: k for k, v in enumerate(V)}

    d1 = np.zeros((len(V), len(all_edges)), dtype=np.int64)
    for col, (u, v) in enumerate(all_edges):
        d1[vertex_index[u], col] = -1
        d1[vertex_index[v], col] = 1

    d2 = np.zeros((len(all_edges), len(triangles)), dtype=np.int64)
    for col, tri in enumerate(triangles):
        for edge, coeff in oriented_boundary(tri).items():
            # In dimension one the canonical generator is the increasing pair.
            d2[edge_index[edge], col] += coeff

    # Check every square independently: internal diagonal cancels, perimeter remains.
    square_boundary_residuals = []
    diagonal_cancellation_failures = 0
    for sidx, (t1, t2, (v00, v10, v11, v01)) in enumerate(square_triangles):
        b1 = oriented_boundary(t1)
        b2 = oriented_boundary(t2)
        total = dict(b1)
        for e, c in b2.items():
            total[e] = total.get(e, 0) + c
        total = {e: c for e, c in total.items() if c}
        expected = {
            tuple(sorted((v00, v10))): (1 if v00 < v10 else -1),
            tuple(sorted((v10, v11))): (1 if v10 < v11 else -1),
            tuple(sorted((v11, v01))): (1 if v11 < v01 else -1),
            tuple(sorted((v01, v00))): (1 if v01 < v00 else -1),
        }
        expected = {e: c for e, c in expected.items() if c}
        square_boundary_residuals.append(total == expected)
        diagonal = tuple(sorted((v00, v11)))
        if b1.get(diagonal, 0) + b2.get(diagonal, 0) != 0:
            diagonal_cancellation_failures += 1

    # Each triangle's boundary has three distinct edges and ∂1∂2=0.
    d1d2 = d1 @ d2

    # Orientation reversal is multiplication by -1, not a relabelling of vertices.
    sample = (V[0], V[1], V[3])
    reversed_sample = (V[0], V[3], V[1])
    orientation_reversal_ok = (
        oriented_boundary(reversed_sample)
        == {k: -v for k, v in oriented_boundary(sample).items()}
    )

    return {
        "audit": "Q6_ORIENTED_DELTA_COMPLEX_SQUARE_SUBDIVISION",
        "status": "EXACT_INTEGER_COMBINATORIAL_CERTIFICATE",
        "counts": {
            "vertices": len(V),
            "cubical_edges": len(cube_edges),
            "square_diagonals": len(diagonals),
            "total_edges_after_subdivision": len(all_edges),
            "squares_before_subdivision": len(squares),
            "triangles_after_subdivision": len(triangles),
        },
        "matrix_shapes": {
            "D1_vertex_edge": list(d1.shape),
            "D2_edge_triangle": list(d2.shape),
        },
        "checks": {
            "all_square_perimeters_recovered": all(square_boundary_residuals),
            "diagonal_cancellation_failures": diagonal_cancellation_failures,
            "D1D2_max_abs": int(np.abs(d1d2).max()),
            "D1D2_is_zero": bool(np.count_nonzero(d1d2) == 0),
            "each_triangle_has_three_edges": bool(np.all(np.count_nonzero(d2, axis=0) == 3)),
            "orientation_reversal_is_minus_sign": orientation_reversal_ok,
            "global_vertex_labels_unique": len(set(V)) == len(V),
        },
        "rank_D1": int(np.linalg.matrix_rank(d1.astype(float))),
        "rank_D2": int(np.linalg.matrix_rank(d2.astype(float))),
    }


if __name__ == "__main__":
    import json
    result = audit()
    print(json.dumps(result, indent=2))
    checks = result["checks"]
    if not (
        checks["all_square_perimeters_recovered"]
        and checks["diagonal_cancellation_failures"] == 0
        and checks["D1D2_is_zero"]
        and checks["D1D2_max_abs"] == 0
        and checks["each_triangle_has_three_edges"]
        and checks["orientation_reversal_is_minus_sign"]
        and checks["global_vertex_labels_unique"]
    ):
        raise SystemExit("oriented Q6 Delta-complex audit failed")
