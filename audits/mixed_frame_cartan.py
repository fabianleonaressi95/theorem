"""Numerical audit kernels for the mixed Ehresmann frame and Cartan coframe.

The implementation uses central finite differences to audit the coordinate
identities. It is not a symbolic proof and does not select A from Vesica or
Jitterbug data. The coordinate-base/frame formulas are explicit so that
non-holonomic base frames and fibre-coordinate changes can be tested.
"""
from __future__ import annotations

import numpy as np


def _as_vector(z):
    z = np.asarray(z, dtype=float)
    if z.ndim != 1:
        raise ValueError("coordinates must be a one-dimensional vector")
    return z


def _central_jacobian(fun, z, step=1e-6):
    z = _as_vector(z)
    f0 = np.asarray(fun(z), dtype=float)
    J = np.empty((f0.size, z.size), dtype=float)
    for k in range(z.size):
        dz = np.zeros_like(z)
        dz[k] = step
        J[:, k] = (np.asarray(fun(z + dz), dtype=float).reshape(-1)
                   - np.asarray(fun(z - dz), dtype=float).reshape(-1)) / (2 * step)
    return J.reshape(f0.shape + (z.size,))


def base_structure_coefficients(frame_fn, z, base_dim, step=1e-6):
    """Compute C^c_ab from [e_a,e_b]=C^c_ab e_c.

    frame_fn(z) returns the vector-frame matrix e_a^mu (rows are frame index).
    """
    z = _as_vector(z)
    E = np.asarray(frame_fn(z), dtype=float)
    if E.shape != (base_dim, base_dim):
        raise ValueError("base frame must be a square (base_dim, base_dim) matrix")
    if abs(np.linalg.det(E)) < 1e-12:
        raise ValueError("base frame is singular")
    dE = _central_jacobian(frame_fn, z, step=step)
    C = np.zeros((base_dim, base_dim, base_dim), dtype=float)
    for a in range(base_dim):
        for b in range(base_dim):
            bracket = np.zeros(base_dim)
            for mu in range(base_dim):
                bracket += E[a, mu] * dE[b, :, mu]
                bracket -= E[b, mu] * dE[a, :, mu]
            C[:, a, b] = bracket @ np.linalg.inv(E)
    return C


def ehresmann_curvature(frame_fn, connection_fn, z, base_dim, fibre_dim,
                        step=1e-6):
    """Return F_ab^m and C^c_ab for a general local base frame.

    connection_fn(z) returns A_a^m. Coordinates are concatenated as (x,y).
    """
    z = _as_vector(z)
    if z.size != base_dim + fibre_dim:
        raise ValueError("coordinate dimension must equal base_dim + fibre_dim")
    E = np.asarray(frame_fn(z), dtype=float)
    A = np.asarray(connection_fn(z), dtype=float)
    if E.shape != (base_dim, base_dim) or A.shape != (base_dim, fibre_dim):
        raise ValueError("invalid base-frame or Ehresmann-connection shape")
    dA = _central_jacobian(connection_fn, z, step=step)
    dA = dA.reshape(base_dim, fibre_dim, base_dim + fibre_dim)
    C = base_structure_coefficients(frame_fn, z, base_dim, step=step)
    F = np.zeros((base_dim, base_dim, fibre_dim), dtype=float)
    for a in range(base_dim):
        for b in range(base_dim):
            for m in range(fibre_dim):
                ea_Ab = sum(E[a, mu] * dA[b, m, mu]
                            for mu in range(base_dim))
                eb_Aa = sum(E[b, mu] * dA[a, m, mu]
                            for mu in range(base_dim))
                vertical = sum(A[a, n] * dA[b, m, base_dim + n]
                               - A[b, n] * dA[a, m, base_dim + n]
                               for n in range(fibre_dim))
                frame_term = sum(C[c, a, b] * A[c, m]
                                 for c in range(base_dim))
                F[a, b, m] = ea_Ab - eb_Aa + vertical - frame_term
    return F, C


def transform_connection(frame_fn, connection_fn, coordinate_map_fn, z,
                         base_dim, fibre_dim, step=1e-6):
    """Transform A under y'^r=f^r(x,y), with the base frame fixed."""
    z = _as_vector(z)
    E = np.asarray(frame_fn(z), dtype=float)
    A = np.asarray(connection_fn(z), dtype=float)
    J = _central_jacobian(coordinate_map_fn, z, step=step)
    J = J.reshape(fibre_dim, base_dim + fibre_dim)
    dfdx, dfdy = J[:, :base_dim], J[:, base_dim:]
    return E @ dfdx.T + A @ dfdy.T, dfdy


def transform_curvature(F, fibre_jacobian):
    """F'^r_ab = F^m_ab (partial_m f^r) under a fibre coordinate change."""
    F = np.asarray(F, dtype=float)
    J = np.asarray(fibre_jacobian, dtype=float)
    if F.ndim != 3 or J.ndim != 2 or F.shape[2] != J.shape[1]:
        raise ValueError("incompatible curvature and fibre-Jacobian shapes")
    return np.einsum("abm,rm->abr", F, J)


def coframe_matrix(base_coframe, fibre_coframe, connection):
    """Assemble E^A_M for E^a=e^a_mu dx^mu, E^i=phi^i_m(dy^m-A_a^m e^a)."""
    e = np.asarray(base_coframe, dtype=float)
    phi = np.asarray(fibre_coframe, dtype=float)
    A = np.asarray(connection, dtype=float)
    nb = e.shape[0]
    nf = phi.shape[0]
    if e.shape != (nb, nb) or phi.shape != (nf, nf) or A.shape != (nb, nf):
        raise ValueError("coframe blocks must be square with compatible A block")
    E = np.zeros((nb + nf, nb + nf), dtype=float)
    E[:nb, :nb] = e
    E[nb:, :nb] = -phi @ A.T @ e
    E[nb:, nb:] = phi
    if abs(np.linalg.det(E)) < 1e-12:
        raise ValueError("full coframe is singular")
    return E


def exterior_derivative_coframe(coframe_fn, z, step=1e-6):
    """Compute coordinate components (dE^A)_MN by central differences."""
    z = _as_vector(z)
    E = np.asarray(coframe_fn(z), dtype=float)
    if E.shape != (z.size, z.size):
        raise ValueError("coframe matrix must be square and match coordinate dimension")
    dE = _central_jacobian(coframe_fn, z, step=step)
    # dE[A,M,N] = partial_M E[A,N] - partial_N E[A,M]
    out = np.empty((z.size, z.size, z.size), dtype=float)
    for A in range(z.size):
        for M in range(z.size):
            for N in range(z.size):
                out[A, M, N] = dE[A, N, M] - dE[A, M, N]
    return out


def cartan_torsion(coframe_fn, z, omega_fn=None, step=1e-6):
    """Return T^A_MN = dE^A_MN + omega^A_BM E^B_N - omega^A_BN E^B_M."""
    z = _as_vector(z)
    E = np.asarray(coframe_fn(z), dtype=float)
    T = exterior_derivative_coframe(coframe_fn, z, step=step)
    if omega_fn is not None:
        omega = np.asarray(omega_fn(z), dtype=float)
        if omega.shape != (z.size, z.size, z.size):
            raise ValueError("omega must have shape (coordinate, frame, frame)")
        for M in range(z.size):
            for N in range(z.size):
                T[:, M, N] += omega[M] @ E[:, N] - omega[N] @ E[:, M]
    return T
