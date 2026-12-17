"""Covariant affine development along a sampled configuration path.

This module is deliberately connection-agnostic: it implements the affine
development once a connection (A,b) has been supplied. It does NOT infer a
physical connection from stereo disparity or from T171 covariance.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import expm


def affine_development(times, points, linear_connection, translational_connection):
    """Develop a point path into the initial affine fibre.

    Convention:
        D_t c = c_dot + A(t)c + b(t)
        dU/dt = -A(t)U, U(0)=I
        dxi/dt = U(t)^(-1) D_t c

    A is a gl(d)-valued connection one-form evaluated on the path tangent;
    b is its affine translational part. Piecewise-constant midpoint
    integration is used. Returned xi is expressed in the initial frame.
    """
    t = np.asarray(times, dtype=float)
    c = np.asarray(points, dtype=float)
    A = np.asarray(linear_connection, dtype=float)
    b = np.asarray(translational_connection, dtype=float)
    if t.ndim != 1 or len(t) < 2 or np.any(np.diff(t) <= 0):
        raise ValueError("times must be a strictly increasing 1-D array")
    if c.ndim != 2 or c.shape[0] != len(t):
        raise ValueError("points must have shape (n_times, dimension)")
    n, d = c.shape
    if A.shape != (n, d, d) or b.shape != (n, d):
        raise ValueError("connection arrays have incompatible shapes")
    if not all(np.all(np.isfinite(x)) for x in (t, c, A, b)):
        raise ValueError("all inputs must be finite")

    U = np.eye(d)
    xi = np.zeros(d)
    for k, dt in enumerate(np.diff(t)):
        Am = 0.5 * (A[k] + A[k + 1])
        bm = 0.5 * (b[k] + b[k + 1])
        cm = 0.5 * (c[k] + c[k + 1])
        dc = (c[k + 1] - c[k]) / dt
        half_transport = expm(-0.5 * dt * Am)
        full_transport = expm(-dt * Am)
        Umid = half_transport @ U
        covariant_velocity = dc + Am @ cm + bm
        xi += dt * np.linalg.solve(Umid, covariant_velocity)
        U = full_transport @ U
    return {
        "developed_displacement": xi,
        "endpoint_parallel_transport": U,
        "convention": "D c = dc + A c + b; dU = -A U; dxi = U^{-1} D c",
        "integration": "piecewise-constant midpoint connection, exponential transport",
    }
