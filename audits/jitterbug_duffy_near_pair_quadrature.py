"""Duffy-transformed quadrature for regularized near-intersecting segments.

The transformation resolves the localized peak around a non-parallel closest
point. Nearly parallel pairs are deliberately rejected: their near-field set
is ridge-like and needs a different coordinate treatment.
"""
from __future__ import annotations

import numpy as np


class NearParallelPairError(ValueError):
    """Raised when a point-centred Duffy map is unsuitable for a pair."""


def _closest_parameters(p0, p1, q0, q1):
    u, v, w = p1 - p0, q1 - q0, p0 - q0
    a, b, c = float(u @ u), float(u @ v), float(v @ v)
    d, e = float(u @ w), float(v @ w)
    det = a * c - b * b
    candidates = []
    if det > 1e-14 * a * c:
        s = (b * e - c * d) / det
        t = (a * e - b * d) / det
        if 0.0 <= s <= 1.0 and 0.0 <= t <= 1.0:
            candidates.append((s, t))
    for s in (0.0, 1.0):
        candidates.append((s, float(np.clip((e + b * s) / c, 0.0, 1.0))))
    for t in (0.0, 1.0):
        candidates.append((float(np.clip((b * t - d) / a, 0.0, 1.0)), t))
    return min(
        candidates,
        key=lambda st: np.linalg.norm(w + st[0] * u - st[1] * v),
    )


def _duffy_order(p0, u, q0, v, core, s0, t0, order):
    nodes, weights = np.polynomial.legendre.leggauss(int(order))
    x, w = 0.5 * (nodes + 1.0), 0.5 * weights
    total = 0.0
    for slo, shi in ((0.0, s0), (s0, 1.0)):
        hs = shi - slo
        if hs <= 0.0:
            continue
        ssign = 1.0 if slo == s0 else -1.0
        for tlo, thi in ((0.0, t0), (t0, 1.0)):
            ht = thi - tlo
            if ht <= 0.0:
                continue
            tsign = 1.0 if tlo == t0 else -1.0
            triangles = (
                (np.array([hs, 0.0]), np.array([hs, ht])),
                (np.array([0.0, ht]), np.array([hs, ht])),
            )
            for A, B in triangles:
                jac_det = abs(float(np.linalg.det(np.column_stack((A, B)))))
                if jac_det == 0.0:
                    continue
                # Duffy map: (r,z) -> r[(1-z)A + zB], Jacobian = r det(A,B).
                r = x[:, None]
                z = x[None, :]
                local_s = r * ((1.0 - z) * A[0] + z * B[0])
                local_t = r * ((1.0 - z) * A[1] + z * B[1])
                s = s0 + ssign * local_s
                t = t0 + tsign * local_t
                delta = (p0 + s[..., None] * u) - (q0 + t[..., None] * v)
                distance = np.sqrt(np.einsum("ijk,ijk->ij", delta, delta) + core**2)
                total += jac_det * float(np.sum(
                    (w[:, None] * w[None, :]) * r / distance
                ))
    return float((u @ v) * total)


def duffy_regularized_segment_pair_integral(
    p0, p1, q0, q1, core_radius_m, *,
    rtol=1e-8, atol=1e-14, min_order=8, max_order=192,
    min_sin_angle=0.05,
):
    """Integrate a regularized Neumann segment pair using a closest-point Duffy map.

    The kernel is 1/sqrt(|r(s)-r(t)|^2 + a^2). The map is intended for
    non-parallel near intersections; near-parallel pairs raise
    NearParallelPairError rather than returning an untrusted value.
    """
    p0, p1, q0, q1 = (
        np.asarray(z, dtype=float) for z in (p0, p1, q0, q1)
    )
    if any(z.shape != (3,) or not np.all(np.isfinite(z))
           for z in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    core = float(core_radius_m)
    if not np.isfinite(core) or core <= 0.0:
        raise ValueError("core_radius_m must be finite and positive")
    u, v = p1 - p0, q1 - q0
    lu, lv = float(np.linalg.norm(u)), float(np.linalg.norm(v))
    if lu <= 0.0 or lv <= 0.0:
        raise ValueError("segments must have positive length")
    sin_angle = float(np.linalg.norm(np.cross(u, v)) / (lu * lv))
    if sin_angle < min_sin_angle:
        raise NearParallelPairError(
            f"near-parallel pair (sin(angle)={sin_angle:.6g}) needs ridge coordinates"
        )
    if not (0.0 < rtol < 1.0) or atol < 0.0:
        raise ValueError("invalid quadrature tolerances")
    if min_order < 2 or max_order <= min_order:
        raise ValueError("max_order must exceed min_order >= 2")
    s0, t0 = _closest_parameters(p0, p1, q0, q1)
    previous = None
    for order in (8, 12, 16, 24, 32, 48, 64, 96, 128, 160, 192):
        if order < min_order or order > max_order:
            continue
        value = _duffy_order(p0, u, q0, v, core, s0, t0, order)
        if previous is not None and abs(value - previous) <= atol + rtol * abs(value):
            return value
        previous = value
    raise RuntimeError(
        f"Duffy near-pair quadrature did not converge by order {max_order}"
    )
