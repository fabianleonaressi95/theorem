"""Accurate regularized Neumann integrals for near-diagonal straight segments.

Returns the geometric double integral (dl_i . dl_j)/sqrt(|r_i-r_j|^2+a^2),
without the electromagnetic prefactor mu0/(4*pi).
"""
from __future__ import annotations
import numpy as np


def _same_segment_integral(length, core_radius):
    x, a = float(length), float(core_radius)
    return 2.0 * (x * np.arcsinh(x / a) - (np.hypot(a, x) - a))


def _composite_gauss_pair(p0, p1, q0, q1, core, panels, order):
    nodes, weights = np.polynomial.legendre.leggauss(int(order))
    edges = np.linspace(0.0, 1.0, int(panels) + 1)
    half = 0.5 * np.diff(edges)
    mid = 0.5 * (edges[:-1] + edges[1:])
    t = (mid[:, None] + half[:, None] * nodes[None, :]).ravel()
    w = (half[:, None] * weights[None, :]).ravel()
    dp, dq = p1 - p0, q1 - q0
    rp = p0[None, :] + t[:, None] * dp
    rq = q0[None, :] + t[:, None] * dq
    delta = rp[:, None, :] - rq[None, :, :]
    distance = np.sqrt(np.einsum("ijk,ijk->ij", delta, delta) + core**2)
    return float(np.dot(dp, dq) * np.sum((w[:, None] * w[None, :]) / distance))


def regularized_segment_pair_integral(
    p0, p1, q0, q1, core_radius_m, *,
    rtol=1e-8, atol=1e-14, order=8, initial_panels=1, max_panels=256,
):
    """Exact for coincident segments; otherwise adaptively composite Gauss."""
    p0, p1, q0, q1 = (np.asarray(x, dtype=float) for x in (p0, p1, q0, q1))
    if any(x.shape != (3,) or not np.all(np.isfinite(x))
           for x in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    core = float(core_radius_m)
    if not np.isfinite(core) or core <= 0:
        raise ValueError("core_radius_m must be finite and positive")
    if not (0 < rtol < 1) or atol < 0 or order < 2:
        raise ValueError("invalid quadrature tolerances/order")
    if initial_panels < 1 or max_panels < initial_panels:
        raise ValueError("invalid panel limits")
    dp, dq = p1 - p0, q1 - q0
    lp, lq = float(np.linalg.norm(dp)), float(np.linalg.norm(dq))
    if lp == 0 or lq == 0:
        raise ValueError("segments must have positive length")
    tol = 32 * np.finfo(float).eps * max(lp, lq, 1.0)
    same = ((np.linalg.norm(p0-q0) <= tol and np.linalg.norm(p1-q1) <= tol)
            or (np.linalg.norm(p0-q1) <= tol and np.linalg.norm(p1-q0) <= tol))
    if same and abs(lp-lq) <= tol:
        sign = 1.0 if np.dot(dp, dq) >= 0 else -1.0
        return float(sign * _same_segment_integral(0.5*(lp+lq), core))
    previous, panels = None, int(initial_panels)
    while panels <= int(max_panels):
        value = _composite_gauss_pair(p0, p1, q0, q1, core, panels, order)
        if previous is not None and abs(value-previous) <= atol + rtol*abs(value):
            return value
        previous, panels = value, panels * 2
    raise RuntimeError(
        f"near-diagonal segment quadrature did not converge by {max_panels} panels"
    )


def segment_segment_distance(p0, p1, q0, q1):
    """Minimum Euclidean distance between two closed 3-D line segments."""
    p0, p1, q0, q1 = (np.asarray(x, dtype=float) for x in (p0, p1, q0, q1))
    if any(x.shape != (3,) or not np.all(np.isfinite(x))
           for x in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    u, v, w = p1 - p0, q1 - q0, p0 - q0
    a, b, c = float(u @ u), float(u @ v), float(v @ v)
    d, e = float(u @ w), float(v @ w)
    eps = np.finfo(float).eps * max(a, c, 1.0)
    if a <= eps or c <= eps:
        raise ValueError("segments must have positive length")
    denom = a * c - b * b
    s_num, s_den = (0.0, denom)
    t_num, t_den = (0.0, denom)
    if denom <= eps:
        s_num, s_den = 0.0, 1.0
        t_num, t_den = e, c
    else:
        s_num, t_num = b * e - c * d, a * e - b * d
        if s_num < 0.0:
            s_num, t_num, t_den = 0.0, e, c
        elif s_num > s_den:
            s_num, t_num, t_den = s_den, e + b, c
    if t_num < 0.0:
        t_num = 0.0
        if -d < 0.0:
            s_num = 0.0
        elif -d > a:
            s_num = 1.0
        else:
            s_num = -d / a
    elif t_num > t_den:
        t_num = t_den
        if (-d + b) < 0.0:
            s_num = 0.0
        elif (-d + b) > a:
            s_num = 1.0
        else:
            s_num = (-d + b) / a
    sc = 0.0 if abs(s_num) <= eps else s_num / s_den
    tc = 0.0 if abs(t_num) <= eps else t_num / t_den
    return float(np.linalg.norm(w + sc * u - tc * v))
