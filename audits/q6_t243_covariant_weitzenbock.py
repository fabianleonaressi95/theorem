"""T243 exact audit: covariance-support geometry and Hodge baseline on J(6,3).

This deliberately stops before calling the result a Weitzenboeck identity.
The local covariance tensors define rank-four support spaces in R^6.
For every Johnson edge, the adjacent supports intersect in dimension three,
leaving a one-dimensional normal line whose transport needs an extra
orientation/gauge convention. The audit also builds the exact simplicial
Hodge 1-Laplacian as a baseline, not as a covariant Laplacian.
"""
from collections import Counter
import importlib.util
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location(
    "t243_t228", ROOT / "audits/q6_t228_nonorientable_johnson_surface.py"
)
T228 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T228)


def audit():
    vertices = list(T228.VERTICES)
    edges = list(T228.EDGES)
    faces = [tuple(sorted(face)) for face in T228.FACES]
    vid = {v: i for i, v in enumerate(vertices)}
    edge_id = {edge: i for i, edge in enumerate(edges)}
    assert (len(vertices), len(edges), len(faces)) == (20, 90, 60)

    x = {v: sp.Matrix([int(bit) for bit in v]) for v in vertices}
    neighbors = {v: set() for v in vertices}
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert {len(nbrs) for nbrs in neighbors.values()} == {9}

    # Exact equal-weight covariance on the nine link landmarks.
    covariance = {}
    covariance_ranks = []
    support_kernel_dimensions = []
    for v in vertices:
        X = sp.Matrix.vstack(*(x[w].T for w in sorted(neighbors[v])))
        mean = sum((X[i, :] for i in range(X.rows)), sp.zeros(1, 6)) / X.rows
        centered = X - sp.ones(X.rows, 1) * mean
        Sigma = centered.T * centered / X.rows
        assert Sigma == Sigma.T
        covariance[v] = Sigma
        covariance_ranks.append(Sigma.rank())
        support_kernel_dimensions.append(len(Sigma.nullspace()))

    # The support of Sigma_v is im(Sigma_v). For adjacent vertices,
    # dim(U_v intersect U_w) = rank(U_v)+rank(U_w)-rank(U_v+U_w).
    intersection_dimensions = []
    joined_support_ranks = []
    for a, b in edges:
        joined_rank = covariance[a].row_join(covariance[b]).rank()
        joined_support_ranks.append(joined_rank)
        intersection_dimensions.append(
            covariance[a].rank() + covariance[b].rank() - joined_rank
        )

    # Canonically oriented simplicial coboundaries on the T228 surface.
    D0 = sp.zeros(len(edges), len(vertices))
    for ei, (a, b) in enumerate(edges):
        D0[ei, vid[a]] = -1
        D0[ei, vid[b]] = 1

    D1 = sp.zeros(len(faces), len(edges))
    for fi, (a, b, c) in enumerate(faces):
        D1[fi, edge_id[(b, c)]] = 1
        D1[fi, edge_id[(a, c)]] = -1
        D1[fi, edge_id[(a, b)]] = 1
    assert D1 * D0 == sp.zeros(len(faces), len(vertices))

    # Unweighted Euclidean cochain inner products. This is the ordinary
    # combinatorial Hodge Laplacian, not a connection Laplacian.
    Delta1 = D0 * D0.T + D1.T * D1
    assert Delta1 == Delta1.T
    assert Delta1.rank() == 79
    assert D0.rank() == 19
    assert D1.rank() == 60
    harmonic_dimension = Delta1.cols - Delta1.rank()
    assert harmonic_dimension == 11

    return {
        "surface_f_vector": [len(vertices), len(edges), len(faces)],
        "link_landmarks_per_vertex": 9,
        "local_covariance_ranks": covariance_ranks,
        "local_covariance_kernel_dimensions": support_kernel_dimensions,
        "adjacent_support_join_ranks": dict(sorted(Counter(joined_support_ranks).items())),
        "adjacent_support_intersection_dimensions": dict(sorted(Counter(intersection_dimensions).items())),
        "coboundary_D0_shape": list(D0.shape),
        "coboundary_D1_shape": list(D1.shape),
        "D1D0_zero": True,
        "rank_D0": D0.rank(),
        "rank_D1": D1.rank(),
        "hodge_1_laplacian_shape": list(Delta1.shape),
        "hodge_1_laplacian_rank": Delta1.rank(),
        "hodge_1_harmonic_dimension": harmonic_dimension,
        "connection_status": "OPEN: an edgewise normal-line transport convention is still required",
        "weitzenboeck_status": "OPEN: no covariant derivative or curvature endomorphism has yet been constructed",
        "scope": "Exact rational support-space and unweighted simplicial Hodge audit; not a Levi-Civita or teleparallel construction."
    }


if __name__ == "__main__":
    print(audit())
