"""Local degree-zero cellular-sheaf Laplacian for the Q6 connection.

The implementation reuses the canonical Q6 edge list and transport
convention from q6_sheaf_vision.  For e=(u,v), u<v,

    (D0 x)_e = x_v - T_(u->v) x_u,

so the edge-local adjoint accumulation is exactly D0.T @ D0 @ x.
No square-flatness assumption is made: this is a degree-zero operator.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import numpy as np

from src.q6_sheaf_vision import q6_edges


def _canonical_transports(links: Any) -> Mapping[tuple[int, int], Any]:
    """Accept Q6BinocularSheaf or its canonical (u,v)->matrix mapping."""
    transports = getattr(links, "transports", links)
    if not isinstance(transports, Mapping):
        raise TypeError("links must be a Q6BinocularSheaf or canonical transport mapping")
    expected = {(u, v) for u, v, _ in q6_edges()}
    if set(transports) != expected:
        raise ValueError("links must contain exactly one canonical transport per Q6 edge")
    return transports


def _mass_sqrt(masses: np.ndarray | None, shape: tuple[int, int]) -> np.ndarray:
    """Return positive diagonal mass square roots, broadcast over stalks."""
    n_vertices, rank = shape
    if masses is None:
        return np.ones((n_vertices, rank), dtype=float)
    m = np.asarray(masses, dtype=float)
    if m.shape == (n_vertices,):
        m = np.repeat(m[:, None], rank, axis=1)
    elif m.shape == (n_vertices, 1):
        m = np.repeat(m, rank, axis=1)
    elif m.shape != (n_vertices, rank):
        raise ValueError(
            f"masses must have shape ({n_vertices},), ({n_vertices},1), "
            f"or ({n_vertices},{rank})"
        )
    if not np.all(np.isfinite(m)) or np.any(m <= 0):
        raise ValueError("all stalk masses must be finite and strictly positive")
    return np.sqrt(m)


def apply_q6_sheaf_laplacian_local(
    x: np.ndarray,
    links: Any,
    masses: np.ndarray | None = None,
) -> np.ndarray:
    """Apply the Q6 degree-zero sheaf Laplacian using edge-local messages.

    Parameters
    ----------
    x:
        Vertex 0-cochain of shape (64, r), or flattened shape (64*r,).
    links:
        Q6BinocularSheaf, or mapping {(u,v): T_(u->v)} for all canonical
        edges u<v.  Each matrix maps the stalk at u to the stalk at v.
    masses:
        Optional positive block-diagonal mass, represented by shape (64,)
        (one scalar per vertex), (64,1), or (64,r).  The returned operator
        is M^(-1/2) D0.T D0 M^(-1/2).  None means the identity mass.

    Returns
    -------
    Array with the same shape as x.

    Notes
    -----
    For an edge residual r_e = x_v - T_e x_u, the adjoint contributions are
    -T_e.T r_e at u and +r_e at v.  This is the local message-passing
    realization of D0.T D0.  It remains valid for curved connections;
    D1 D0 may still be nonzero.
    """
    raw = np.asarray(x, dtype=float)
    was_flat = raw.ndim == 1
    if was_flat:
        if raw.size % 64:
            raise ValueError("flattened x length must be divisible by 64")
        values = raw.reshape(64, raw.size // 64)
    elif raw.ndim == 2 and raw.shape[0] == 64:
        values = raw
    else:
        raise ValueError("x must have shape (64,r) or flattened shape (64*r,)")
    if values.shape[1] < 1 or not np.all(np.isfinite(values)):
        raise ValueError("x must have a nonempty finite stalk dimension")

    root_mass = _mass_sqrt(masses, values.shape)
    normalized = values / root_mass
    transports = _canonical_transports(links)
    result = np.zeros_like(normalized)

    for u, v, _axis in q6_edges():
        T = np.asarray(transports[(u, v)], dtype=float)
        rank = values.shape[1]
        if T.shape != (rank, rank):
            raise ValueError(f"transport {(u, v)} must have shape ({rank},{rank})")
        if not np.all(np.isfinite(T)):
            raise ValueError(f"transport {(u, v)} contains non-finite entries")
        residual = normalized[v] - T @ normalized[u]
        result[u] -= T.T @ residual
        result[v] += residual

    result /= root_mass
    return result.reshape(-1) if was_flat else result


def assemble_q6_covariant_d0(links: Any, rank: int) -> np.ndarray:
    """Assemble the canonical dense D0 matrix for reference/testing only."""
    if rank < 1:
        raise ValueError("rank must be positive")
    transports = _canonical_transports(links)
    d0 = np.zeros((192 * rank, 64 * rank), dtype=float)
    for edge_index, (u, v, _axis) in enumerate(q6_edges()):
        T = np.asarray(transports[(u, v)], dtype=float)
        if T.shape != (rank, rank):
            raise ValueError(f"transport {(u, v)} must have shape ({rank},{rank})")
        rows = slice(edge_index * rank, (edge_index + 1) * rank)
        cols_u = slice(u * rank, (u + 1) * rank)
        cols_v = slice(v * rank, (v + 1) * rank)
        d0[rows, cols_u] = -T
        d0[rows, cols_v] = np.eye(rank)
    return d0


def q6_chebyshev_filter_local(
    x: np.ndarray,
    links: Any,
    coefficients: np.ndarray,
    *,
    lambda_max: float,
    masses: np.ndarray | None = None,
) -> np.ndarray:
    """Apply a Chebyshev polynomial of the rescaled normalized Q6 Laplacian.

    The caller must supply a justified positive spectral upper bound.
    The rescaled operator is A = 2 L/lambda_max - I.  This function does
    not certify lambda_max and deliberately does not silently assume 2.
    """
    theta = np.asarray(coefficients, dtype=float)
    if theta.ndim != 1 or theta.size == 0 or not np.all(np.isfinite(theta)):
        raise ValueError("coefficients must be a nonempty finite vector")
    if not np.isfinite(lambda_max) or lambda_max <= 0:
        raise ValueError("lambda_max must be finite and strictly positive")

    def scaled(z: np.ndarray) -> np.ndarray:
        return (2.0 / lambda_max) * apply_q6_sheaf_laplacian_local(
            z, links, masses
        ) - z

    z0 = np.asarray(x, dtype=float)
    out = theta[0] * z0
    if theta.size == 1:
        return out
    z1 = scaled(z0)
    out = out + theta[1] * z1
    for k in range(2, theta.size):
        z2 = 2.0 * scaled(z1) - z0
        out = out + theta[k] * z2
        z0, z1 = z1, z2
    return out
