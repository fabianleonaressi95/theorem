"""Discrete normal-bundle connection and teleparallel triangle torsion.

Conventions:
- Minkowski metric diag(-1,1,1,1).
- Each oriented edge (i,j) carries Lambda_ij mapping frame-j components
  into frame-i components.
- Null normals satisfy l.l = n.n = 0 and l.n = -1.
- The SO(1,1) normal connection is represented by an edge cochain.
All outputs are finite-complex diagnostics; no continuum field equation is
claimed by this module.
"""
from __future__ import annotations

import numpy as np

ETA = np.diag([-1.0, 1.0, 1.0, 1.0])


def _edge_index(edges):
    out = {}
    for e, pair in enumerate(edges):
        if len(pair) != 2:
            raise ValueError("each edge must be an oriented vertex pair")
        i, j = map(int, pair)
        if i == j or (i, j) in out or (j, i) in out:
            raise ValueError("edges must be non-loop and unique up to orientation")
        out[(i, j)] = e
    return out


def _validate_lorentz_transport(edges, transport, tol=1e-9):
    E = len(edges)
    if transport is None:
        mats = np.repeat(np.eye(4)[None, :, :], E, axis=0)
    else:
        mats = np.asarray(transport, dtype=float)
    if mats.shape != (E, 4, 4) or not np.all(np.isfinite(mats)):
        raise ValueError("transport must be a finite array of shape (n_edges,4,4)")
    for L in mats:
        if not np.allclose(L.T @ ETA @ L, ETA, atol=tol, rtol=tol):
            raise ValueError("edge transport is not Lorentz")
        if not np.isclose(np.linalg.det(L), 1.0, atol=tol, rtol=tol):
            raise ValueError("edge transport must be proper Lorentz")
        if L[0, 0] < 1.0 - tol:
            raise ValueError("edge transport must preserve time orientation")
    return mats


def discrete_normal_connection(null_out, null_in, edges, transport=None,
                               tolerance=1e-10):
    """Compute SO(1,1) edge connection from normalized null normal frames.

    For edge (i,j), Lambda_ij transports frame j to frame i. Define
      a=-<n_i,Lambda_ij l_j>, b=-<n_j,Lambda_ji l_i>,
      A_ij=0.5 log(a/b).
    Under l_v -> exp(eta_v)l_v, n_v -> exp(-eta_v)n_v,
    A_ij -> A_ij + eta_j - eta_i exactly.
    """
    edges = tuple(tuple(map(int, e)) for e in edges)
    index = _edge_index(edges)
    l = np.asarray(null_out, dtype=float)
    n = np.asarray(null_in, dtype=float)
    if l.ndim != 2 or l.shape[1] != 4 or n.shape != l.shape:
        raise ValueError("null normal arrays must both have shape (n_vertices,4)")
    if not (np.all(np.isfinite(l)) and np.all(np.isfinite(n))):
        raise ValueError("null normals must be finite")
    if np.max(np.abs(np.einsum("ni,ij,nj->n", l, ETA, l))) > tolerance:
        raise ValueError("outgoing normals must be null")
    if np.max(np.abs(np.einsum("ni,ij,nj->n", n, ETA, n))) > tolerance:
        raise ValueError("ingoing normals must be null")
    if not np.allclose(np.einsum("ni,ij,nj->n", l, ETA, n), -1.0,
                       atol=tolerance, rtol=tolerance):
        raise ValueError("null normals must obey <l,n> = -1")
    mats = _validate_lorentz_transport(edges, transport)
    A = np.empty(len(edges), dtype=float)
    for e, (i, j) in enumerate(edges):
        inv = np.linalg.inv(mats[e])
        a = -float(n[i] @ ETA @ mats[e] @ l[j])
        b = -float(n[j] @ ETA @ inv @ l[i])
        if a <= 0 or b <= 0:
            raise ValueError("null-frame overlaps must be positive and time-oriented")
        A[e] = 0.5 * np.log(a / b)
    return A


def triangle_curl(edge_cochain, edges, triangles):
    """Oriented triangle curl of an edge 1-cochain."""
    edges = tuple(tuple(map(int, e)) for e in edges)
    index = _edge_index(edges)
    A = np.asarray(edge_cochain, dtype=float)
    if A.shape != (len(edges),):
        raise ValueError("edge_cochain length must match edges")
    curl = []
    for tri in triangles:
        i, j, k = map(int, tri)
        total = 0.0
        for a, b in ((i, j), (j, k), (k, i)):
            if (a, b) in index:
                total += A[index[(a, b)]]
            elif (b, a) in index:
                total -= A[index[(b, a)]]
            else:
                raise ValueError("triangle boundary edge missing")
        curl.append(total)
    return np.asarray(curl)


def cycle_pairing(edge_cochain, edges, cycle_weights, tolerance=1e-10):
    """Pair connection with a graph 1-cycle; result is boost-gauge invariant."""
    edges = tuple(tuple(map(int, e)) for e in edges)
    A = np.asarray(edge_cochain, dtype=float)
    c = np.asarray(cycle_weights, dtype=float)
    if A.shape != (len(edges),) or c.shape != A.shape:
        raise ValueError("cochain and cycle weights must match edge count")
    n_vertices = 1 + max(max(e) for e in edges)
    boundary = np.zeros(n_vertices, dtype=float)
    for weight, (i, j) in zip(c, edges):
        boundary[i] -= weight
        boundary[j] += weight
    if np.linalg.norm(boundary, ord=np.inf) > tolerance:
        raise ValueError("cycle_weights must be divergence-free (a graph 1-cycle)")
    return float(c @ A)


def two_sheet_normal_connection(null_out, null_in, edges, triangles,
                                cycle_weights, transport=None):
    """Compute both sheet normal connections and relative curvature/J proxy."""
    l = np.asarray(null_out, dtype=float)
    n = np.asarray(null_in, dtype=float)
    if l.ndim != 3 or l.shape[0] != 2 or n.shape != l.shape:
        raise ValueError("two-sheet null normals must have shape (2,n_vertices,4)")
    mats = None if transport is None else np.asarray(transport, dtype=float)
    if mats is not None and mats.shape != (2, len(edges), 4, 4):
        raise ValueError("two-sheet transport must have shape (2,n_edges,4,4)")
    connections = []
    curvatures = []
    angular = []
    for s in range(2):
        Ts = None if mats is None else mats[s]
        A = discrete_normal_connection(l[s], n[s], edges, Ts)
        connections.append(A)
        curvatures.append(triangle_curl(A, edges, triangles))
        angular.append(cycle_pairing(A, edges, cycle_weights))
    relative = connections[0] - connections[1]
    relative_curvature = curvatures[0] - curvatures[1]
    relative_angular = angular[0] - angular[1]
    return {
        "normal_connection_by_sheet": np.asarray(connections),
        "normal_curvature_by_sheet": np.asarray(curvatures),
        "relative_normal_connection": relative,
        "relative_normal_curvature": relative_curvature,
        "cycle_angular_momentum_proxy_by_sheet": np.asarray(angular),
        "relative_cycle_angular_momentum_proxy": relative_angular,
        "interpretation": (
            "The cycle pairing is a boost-gauge-invariant quasi-local "
            "normal-connection observable for a divergence-free cycle. "
            "Its physical angular-momentum normalization requires an "
            "axisymmetric continuum limit and boundary conventions."
        ),
    }


def discrete_teleparallel_triangle_torsion(edges, triangles, edge_coframes,
                                            transport=None, tolerance=1e-9):
    """Return triangle closure defects and Lorentz holonomies.

    edge_coframes[e] is the directed coframe edge vector in the source frame
    of edges[e]=(i,j). For the reverse direction, use
    -Lambda_ij^{-1} e_ij in frame j. A zero triangle Lorentz holonomy is the
    discrete flatness test; a nonzero transported coframe closure defect is
    the discrete torsion diagnostic.
    """
    edges = tuple(tuple(map(int, e)) for e in edges)
    index = _edge_index(edges)
    mats = _validate_lorentz_transport(edges, transport, tol=tolerance)
    evec = np.asarray(edge_coframes, dtype=float)
    if evec.shape != (len(edges), 4) or not np.all(np.isfinite(evec)):
        raise ValueError("edge_coframes must have shape (n_edges,4)")
    invs = np.linalg.inv(mats)

    def directed(a, b):
        if (a, b) in index:
            q = index[(a, b)]
            return evec[q], mats[q], q
        if (b, a) in index:
            q = index[(b, a)]
            return -invs[q] @ evec[q], invs[q], q
        raise ValueError("triangle boundary edge missing")

    torsion = []
    holonomy = []
    for tri in triangles:
        i, j, k = map(int, tri)
        eij, Lij, _ = directed(i, j)
        ejk, Ljk, _ = directed(j, k)
        eki, Lki, _ = directed(k, i)
        T = eij + Lij @ ejk + Lij @ Ljk @ eki
        H = Lij @ Ljk @ Lki
        torsion.append(T)
        holonomy.append(H)
    torsion = np.asarray(torsion)
    holonomy = np.asarray(holonomy)
    residual = np.linalg.norm(holonomy - np.eye(4), axis=(1, 2))
    return {
        "triangle_torsion_closure_defect": torsion,
        "triangle_lorentz_holonomy": holonomy,
        "flatness_residual_by_triangle": residual,
        "max_flatness_residual": float(np.max(residual)) if len(residual) else 0.0,
        "flat_connection": bool(np.all(residual <= tolerance)),
        "torsion_norm_by_triangle": np.linalg.norm(torsion, axis=1),
        "epistemic_scope": (
            "Exact finite-matrix diagnostics for the supplied edge transports "
            "and coframe vectors. A continuum Weitzenbock limit and its "
            "relation to the PSU field equations are not established."
        ),
    }
