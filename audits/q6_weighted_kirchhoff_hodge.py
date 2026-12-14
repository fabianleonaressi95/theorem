"""Weighted Kirchhoff and Hodge audit for the oriented Q6 square subdivision.

Metric convention (explicit, not canonical):
  * original cubical edges have length 1;
  * face diagonals have Euclidean length sqrt(2);
  * network conductance is 1 / edge_length;
  * each right-triangle has area 1/2, so the chosen face weight is 1/area = 2.

The weighted graph Laplacian is L0 = D1 W1^{-1} D1^T.
The symmetric edge Hodge operator used here is
  H1 = W1^{-1/2} (D1^T D1 + D2 W2 D2^T) W1^{-1/2},
where W1 stores edge lengths and W2=2 I stores inverse triangle areas.
This is a declared lumped metric convention, not a claim that it is the
unique Whitney/DEC Hodge star or a discretization of Einstein/Frolov dynamics.
"""
from itertools import combinations, product
import json
import numpy as np


def build_complex():
    vertices = tuple(product((0, 1), repeat=6))
    squares = []
    for i, j in combinations(range(6), 2):
        other = tuple(k for k in range(6) if k not in (i, j))
        for fixed in product((0, 1), repeat=4):
            base = [0] * 6
            for k, bit in zip(other, fixed):
                base[k] = bit
            v00 = tuple(base)
            v10 = list(base); v10[i] = 1; v10 = tuple(v10)
            v11 = list(v10); v11[j] = 1; v11 = tuple(v11)
            v01 = list(base); v01[j] = 1; v01 = tuple(v01)
            squares.append((v00, v10, v11, v01))

    cubical_edges, diagonals, triangles = set(), set(), []
    for v00, v10, v11, v01 in squares:
        cubical_edges.update(tuple(sorted(e)) for e in (
            (v00, v10), (v10, v11), (v11, v01), (v01, v00)))
        diagonals.add(tuple(sorted((v00, v11))))
        triangles.extend(((v00, v10, v11), (v00, v11, v01)))

    edges = tuple(sorted(cubical_edges | diagonals))
    vi = {v: i for i, v in enumerate(vertices)}
    ei = {e: i for i, e in enumerate(edges)}
    D1 = np.zeros((len(vertices), len(edges)), dtype=np.int64)
    for col, (u, v) in enumerate(edges):
        D1[vi[u], col], D1[vi[v], col] = -1, 1

    D2 = np.zeros((len(edges), len(triangles)), dtype=np.int64)
    for col, simplex in enumerate(triangles):
        for k in range(3):
            face = simplex[:k] + simplex[k + 1:]
            inversions = sum(face[a] > face[b]
                             for a in range(len(face))
                             for b in range(a + 1, len(face)))
            canonical = tuple(sorted(face))
            sign = (-1) ** k * (-1 if inversions % 2 else 1)
            D2[ei[canonical], col] += sign

    lengths = np.array([
        1.0 if sum(a != b for a, b in zip(u, v)) == 1 else np.sqrt(2.0)
        for u, v in edges
    ])
    return vertices, cubical_edges, diagonals, triangles, edges, D1, D2, lengths


def audit():
    V, cubical, diagonals, triangles, edges, D1i, D2i, lengths = build_complex()
    D1, D2 = D1i.astype(float), D2i.astype(float)
    conductance = 1.0 / lengths
    L0 = (D1 * conductance) @ D1.T
    W1_inv_sqrt = np.diag(1.0 / np.sqrt(lengths))
    W2 = 2.0 * np.eye(len(triangles))
    H1 = W1_inv_sqrt @ (D1.T @ D1 + D2 @ W2 @ D2.T) @ W1_inv_sqrt
    H1 = 0.5 * (H1 + H1.T)

    rank_d1 = int(np.linalg.matrix_rank(D1))
    rank_d2 = int(np.linalg.matrix_rank(D2))
    beta1 = len(edges) - rank_d1 - rank_d2
    beta2 = len(triangles) - rank_d2
    eig_h1 = np.linalg.eigvalsh(H1)
    eig_l0 = np.linalg.eigvalsh(L0)

    checks = {
        "boundary_squared_zero": bool(np.count_nonzero(D1i @ D2i) == 0),
        "kirchhoff_symmetric": bool(np.allclose(L0, L0.T, atol=1e-12)),
        "kirchhoff_annihilates_constants": bool(np.allclose(L0 @ np.ones(len(V)), 0, atol=1e-10)),
        "kirchhoff_has_one_zero_mode": bool(np.count_nonzero(eig_l0 < 1e-9) == 1),
        "hodge1_positive_definite": bool(eig_h1[0] > 1e-9),
        "edge_metric_has_192_unit_and_240_sqrt2_edges": bool(
            np.count_nonzero(np.isclose(lengths, 1.0)) == 192
            and np.count_nonzero(np.isclose(lengths, np.sqrt(2.0))) == 240),
        "beta1_zero": beta1 == 0,
        "beta2_111": beta2 == 111,
    }
    return {
        "audit": "Q6_WEIGHTED_KIRCHHOFF_HODGE_EDGE_AUDIT",
        "status": "NUMERIC_WITH_EXACT_INTEGER_CHAIN_IDENTITY",
        "metric_convention": {
            "cubical_edge_length": 1,
            "square_diagonal_length": "sqrt(2)",
            "network_conductance": "1 / edge_length",
            "triangle_inverse_area_weight": 2,
        },
        "counts": {
            "vertices": len(V), "cubical_edges": len(cubical),
            "diagonals": len(diagonals), "total_edges": len(edges),
            "triangles": len(triangles),
        },
        "matrix_shapes": {
            "D1": list(D1.shape), "D2": list(D2.shape),
            "L0": list(L0.shape), "H1": list(H1.shape),
        },
        "ranks_numeric": {"D1": rank_d1, "D2": rank_d2},
        "betti_from_numeric_ranks": {"beta1": beta1, "beta2": beta2},
        "spectral_checks": {
            "kirchhoff_zero_eigenvalue_multiplicity": int(np.count_nonzero(eig_l0 < 1e-9)),
            "kirchhoff_smallest_positive_eigenvalue": float(eig_l0[1]),
            "hodge1_smallest_eigenvalue": float(eig_h1[0]),
        },
        "checks": checks,
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if not all(result["checks"].values()):
        raise SystemExit("weighted Q6 Kirchhoff/Hodge audit failed")
