"""Lorentzian Q6 surface normals in a common inertial tetrad.

This module supplies a first consistency benchmark for the two-sheet Q6
surface model. Tangent 2-planes are spacelike planes in Minkowski R^{1,3}.
Null normals are obtained by Lorentzian Gram-Schmidt, not supplied
independently. The edge transport is the identity of one global Cartesian
orthonormal tetrad: this is a flat-space benchmark, not a Kerr connection.
"""
from __future__ import annotations

import numpy as np

ETA = np.diag([-1.0, 1.0, 1.0, 1.0])


def _project_off_tangent(vector, tangent, tolerance):
    """Project a vector orthogonally to a spacelike 2-plane."""
    gram = tangent @ ETA @ tangent.T
    eig = np.linalg.eigvalsh(gram)
    if np.min(eig) <= tolerance:
        raise ValueError("surface tangent plane must be spacelike and nondegenerate")
    coeff = np.linalg.solve(gram, tangent @ ETA @ vector)
    return vector - tangent.T @ coeff


def derive_null_normal_frames(tangents, timelike_reference=None,
                              spacelike_reference=None, tolerance=1e-10):
    """Derive normalized null normals at every vertex.

    Parameters
    ----------
    tangents : (n_vertices, 2, 4)
        Two independent spacelike tangent vectors at each vertex, in a common
        Minkowski Cartesian tetrad.
    timelike_reference : (4,) or (n_vertices, 4), optional
        Future-directed timelike seed. Defaults to (1,0,0,0).
    spacelike_reference : (4,) or (n_vertices, 4), optional
        Seed for the second normal direction. Defaults to (0,0,0,1).

    Returns arrays ell,n,u,s with ell^2=n^2=0, ell.n=-1 and each normal
    orthogonal to both tangent vectors.
    """
    T = np.asarray(tangents, dtype=float)
    if T.ndim != 3 or T.shape[1:] != (2, 4) or not np.all(np.isfinite(T)):
        raise ValueError("tangents must be finite with shape (n_vertices,2,4)")
    count = len(T)
    if count == 0:
        raise ValueError("at least one vertex is required")
    tr = np.array([1., 0., 0., 0.]) if timelike_reference is None else np.asarray(timelike_reference, dtype=float)
    sr = np.array([0., 0., 0., 1.]) if spacelike_reference is None else np.asarray(spacelike_reference, dtype=float)
    if tr.shape == (4,):
        tr = np.broadcast_to(tr, (count, 4))
    if sr.shape == (4,):
        sr = np.broadcast_to(sr, (count, 4))
    if tr.shape != (count, 4) or sr.shape != (count, 4):
        raise ValueError("normal reference vectors must have shape (4,) or (n_vertices,4)")
    if not (np.all(np.isfinite(tr)) and np.all(np.isfinite(sr))):
        raise ValueError("reference vectors must be finite")

    u = np.empty((count, 4))
    s = np.empty((count, 4))
    for v in range(count):
        uv = _project_off_tangent(tr[v], T[v], tolerance)
        unorm2 = float(uv @ ETA @ uv)
        if unorm2 >= -tolerance:
            raise ValueError("projected timelike reference is not timelike")
        uv = uv / np.sqrt(-unorm2)
        if uv[0] <= 0:
            raise ValueError("timelike normal must be future-directed")
        sv = _project_off_tangent(sr[v], T[v], tolerance)
        sv = sv + uv * float(uv @ ETA @ sv)
        snorm2 = float(sv @ ETA @ sv)
        if snorm2 <= tolerance:
            raise ValueError("spacelike reference is degenerate in the normal plane")
        sv = sv / np.sqrt(snorm2)
        u[v], s[v] = uv, sv

    ell = (u + s) / np.sqrt(2.0)
    n = (u - s) / np.sqrt(2.0)
    # Fail closed on all defining constraints.
    tangent_orth = np.einsum("vAi,ij,vj->vA", T, ETA, ell)
    tangent_orth_n = np.einsum("vAi,ij,vj->vA", T, ETA, n)
    if (np.max(np.abs(tangent_orth)) > 100*tolerance or
            np.max(np.abs(tangent_orth_n)) > 100*tolerance):
        raise ArithmeticError("derived null normals are not tangent-orthogonal")
    if (np.max(np.abs(np.einsum("vi,ij,vj->v", ell, ETA, ell))) > 100*tolerance or
            np.max(np.abs(np.einsum("vi,ij,vj->v", n, ETA, n))) > 100*tolerance or
            not np.allclose(np.einsum("vi,ij,vj->v", ell, ETA, n), -1.0,
                            atol=100*tolerance, rtol=100*tolerance)):
        raise ArithmeticError("null-frame normalization failed")
    return {"ell": ell, "n": n, "timelike_normal": u,
            "spacelike_normal": s, "tangent_orthogonality_residual": float(
                max(np.max(np.abs(tangent_orth)), np.max(np.abs(tangent_orth_n))))}


def identity_tetrad_edge_transport(edges):
    """Return identity Lorentz transports in one global Cartesian tetrad."""
    edges = tuple(tuple(map(int, e)) for e in edges)
    if any(len(e) != 2 or e[0] == e[1] for e in edges):
        raise ValueError("edges must be non-loop vertex pairs")
    return np.repeat(np.eye(4)[None, :, :], len(edges), axis=0)


def edge_coframes_from_events(events, edges):
    """Directed coframe edge vectors X_j-X_i in the global Cartesian tetrad."""
    X = np.asarray(events, dtype=float)
    if X.ndim != 2 or X.shape[1] != 4 or not np.all(np.isfinite(X)):
        raise ValueError("events must be a finite (n_vertices,4) array")
    E = tuple(tuple(map(int, e)) for e in edges)
    if any(i < 0 or j < 0 or i >= len(X) or j >= len(X) or i == j
           for i, j in E):
        raise ValueError("edge endpoint out of range or loop")
    return np.asarray([X[j] - X[i] for i, j in E], dtype=float)


def evaluate_flat_lorentzian_surface(events, tangents, edges, triangles,
                                     cycle_weights, timelike_reference=None,
                                     spacelike_reference=None):
    """Derive both normal frames and project the same flat tetrad transport.

    This is deliberately a Minkowski calibration case. It verifies geometric
    consistency and the flat teleparallel limit; it does not model Kerr,
    nonzero gravitational torsion, or spontaneous rotation.
    """
    X = np.asarray(events, dtype=float)
    frames = derive_null_normal_frames(
        tangents, timelike_reference, spacelike_reference
    )
    if X.shape != (len(frames["ell"]), 4):
        raise ValueError("events and tangent arrays must have matching vertices")
    transport = identity_tetrad_edge_transport(edges)
    coframes = edge_coframes_from_events(X, edges)

    from src.q6_normal_bundle_teleparallel import (
        discrete_normal_connection, triangle_curl, cycle_pairing,
        discrete_teleparallel_triangle_torsion,
    )
    A = discrete_normal_connection(frames["ell"], frames["n"], edges, transport)
    curvature = triangle_curl(A, edges, triangles)
    proxy = cycle_pairing(A, edges, cycle_weights)
    tele = discrete_teleparallel_triangle_torsion(
        edges, triangles, coframes, transport
    )
    return {
        "null_frames": frames,
        "normal_connection": A,
        "normal_curvature": curvature,
        "cycle_angular_momentum_proxy": proxy,
        "edge_transport": transport,
        "edge_coframes": coframes,
        "teleparallel": tele,
        "benchmark": "Minkowski Cartesian tetrad; inertial spin connection zero",
        "epistemic_scope": (
            "Exact flat-spacetime consistency benchmark. It does not establish "
            "the Kerr/Komar normalization, PSU throat matching, or a dynamical "
            "equation for relative rotation."
        ),
    }
