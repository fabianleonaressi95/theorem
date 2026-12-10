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

    # Canonical edge transport: if S and T differ by exchanging a in S
    # with b outside S, use the ambient coordinate transposition (a b).
    # It maps U_S isometrically onto U_T and fixes U_S intersect U_T pointwise.
    def exchange_indices(u, v):
        return [i for i, (p, q) in enumerate(zip(u, v)) if p != q]

    def swap_matrix(i, j):
        P = sp.eye(6)
        P[i, i] = 0
        P[j, j] = 0
        P[i, j] = 1
        P[j, i] = 1
        return P

    transport = {}
    edge_transport_checks = []
    fiber_bases = {}
    for v in vertices:
        fiber_bases[v] = sp.Matrix.hstack(*covariance[v].columnspace())
        assert fiber_bases[v].shape == (6, 4)

    for u, v in edges:
        i, j = exchange_indices(u, v)
        assert len((i, j)) == 2
        P = swap_matrix(i, j)
        transport[(u, v)] = P
        transport[(v, u)] = P
        Bu, Bv = fiber_bases[u], fiber_bases[v]
        assert sp.Matrix.hstack(Bv, P * Bu).rank() == 4
        # The intersection is obtained from the nullspace of [Bu|-Bv].
        relation_basis = sp.Matrix.hstack(Bu, -Bv).nullspace()
        assert len(relation_basis) == 3
        intersection = sp.Matrix.hstack(
            *(Bu * z[:4, :] for z in relation_basis)
        )
        assert (P - sp.eye(6)) * intersection == sp.zeros(6, 3)
        assert P.T * P == sp.eye(6)
        edge_transport_checks.append(True)

    # Face holonomy along u -> v -> w -> u. The product is an exact
    # O(4)-reflection on the base fiber: eigenvalues (+1,+1,+1,-1).
    face_holonomy_orders = []
    face_holonomy_traces = []
    face_holonomy_determinants = []
    face_holonomy_ranks = []
    face_holonomy_matrices = []
    for u, v, w in faces:
        H = transport[(w, u)] * transport[(v, w)] * transport[(u, v)]
        Bu = fiber_bases[u]
        assert sp.Matrix.hstack(Bu, H * Bu).rank() == 4
        C = Bu.gauss_jordan_solve(H * Bu)[0]
        assert C**2 == sp.eye(4)
        assert sp.trace(C) == 2
        assert C.det() == -1
        assert (C - sp.eye(4)).rank() == 1
        face_holonomy_orders.append(2)
        face_holonomy_traces.append(int(sp.trace(C)))
        face_holonomy_determinants.append(int(C.det()))
        face_holonomy_ranks.append(int((C - sp.eye(4)).rank()))
        face_holonomy_matrices.append(C)

    # Build the exact connection energy on sections of the rank-four bundle.
    # For edge uv its contribution is ||B_u x_u - P_uv B_v x_v||^2.
    # The assembled 80x80 stiffness matrix is symmetric by construction.
    fiber_index = {v: i for i, v in enumerate(vertices)}
    Kconn = sp.zeros(4 * len(vertices), 4 * len(vertices))
    Gbundle = sp.zeros(4 * len(vertices), 4 * len(vertices))
    for vi, v in enumerate(vertices):
        sl = slice(4 * vi, 4 * vi + 4)
        Gbundle[sl, sl] = fiber_bases[v].T * fiber_bases[v]
    for u, v in edges:
        iu, iv = fiber_index[u], fiber_index[v]
        su, sv = slice(4 * iu, 4 * iu + 4), slice(4 * iv, 4 * iv + 4)
        Bu, Bv = fiber_bases[u], fiber_bases[v]
        P = transport[(u, v)]
        Kconn[su, su] += Bu.T * Bu
        Kconn[sv, sv] += Bv.T * Bv
        cross = -Bu.T * P * Bv
        Kconn[su, sv] += cross
        Kconn[sv, su] += cross.T
    assert Kconn.shape == (80, 80)
    assert Kconn == Kconn.T
    assert (Kconn - Kconn.T).is_zero_matrix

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
        "connection_status": "EXACT_CERTIFICATE: coordinate-swap transport is an isometry and fixes every adjacent support intersection",
        "weitzenboeck_status": "OPEN: exact face holonomy and bundle connection energy are constructed; a Hodge-to-connection Weitzenboeck identity remains unproved",
        "edge_transport_checks": len(edge_transport_checks),
        "face_holonomy_orders": dict(sorted(Counter(face_holonomy_orders).items())),
        "face_holonomy_traces_on_fiber": dict(sorted(Counter(face_holonomy_traces).items())),
        "face_holonomy_determinants_on_fiber": dict(sorted(Counter(face_holonomy_determinants).items())),
        "face_holonomy_rank_minus_identity": dict(sorted(Counter(face_holonomy_ranks).items())),
        "connection_stiffness_shape": list(Kconn.shape),
        "connection_stiffness_symmetric": Kconn == Kconn.T,
        "scope": "Exact rational support-space, edge transport, face holonomy, bundle connection energy, and unweighted simplicial Hodge audit; not yet a Weitzenboeck decomposition or teleparallel construction."
    }


if __name__ == "__main__":
    print(audit())
