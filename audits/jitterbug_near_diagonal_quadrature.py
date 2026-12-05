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



def _closest_segment_parameters(p0, p1, q0, q1):
    """Return clamped closest-point parameters for two nondegenerate segments."""
    u, v, w = p1 - p0, q1 - q0, p0 - q0
    a, b, c = float(u @ u), float(u @ v), float(v @ v)
    d, e = float(u @ w), float(v @ w)
    denom = a * c - b * b
    if denom <= 64.0 * np.finfo(float).eps * a * c:
        return None
    s = float(np.clip((b * e - c * d) / denom, 0.0, 1.0))
    t = float(np.clip((b * s + e) / c, 0.0, 1.0))
    s = float(np.clip((b * t - d) / a, 0.0, 1.0))
    t = float(np.clip((b * s + e) / c, 0.0, 1.0))
    return s, t


def _duffy_segment_pair_order(p0, p1, q0, q1, core, order, closest):
    """Duffy-map four rectangles around the closest parameter pair."""
    nodes, weights = np.polynomial.legendre.leggauss(int(order))
    x = 0.5 * (nodes + 1.0)
    w = 0.5 * weights
    s0, t0 = closest
    dp, dq = p1 - p0, q1 - q0
    intervals_s = ((-1.0, s0), (1.0, 1.0 - s0))
    intervals_t = ((-1.0, t0), (1.0, 1.0 - t0))
    total = 0.0
    for sign_s, width_s in intervals_s:
        if width_s <= 0.0:
            continue
        for sign_t, width_t in intervals_t:
            if width_t <= 0.0:
                continue
            # Each parameter rectangle is split into two triangles. In both
            # maps the Jacobian is width_s*width_t*u, resolving the local peak.
            for swap in (False, True):
                for iu, u in enumerate(x):
                    for iv, v in enumerate(x):
                        if swap:
                            ds, dt = sign_s * width_s * u * v, sign_t * width_t * u
                        else:
                            ds, dt = sign_s * width_s * u, sign_t * width_t * u * v
                        rp = p0 + (s0 + ds) * dp
                        rq = q0 + (t0 + dt) * dq
                        r2 = float((rp - rq) @ (rp - rq)) + core * core
                        jac = width_s * width_t * u
                        total += (w[iu] * w[iv] * jac) / np.sqrt(r2)
    return float((dp @ dq) * total)


def duffy_regularized_segment_pair_integral(
    p0, p1, q0, q1, core_radius_m, *, rtol=1e-6, atol=1e-14,
    orders=(8, 12, 16, 24, 32, 48, 64, 96, 128),
):
    """Adaptive Duffy quadrature for an interior, non-parallel near pair.

    The Duffy map resolves an isolated closest-point peak. Parallel pairs and
    closest points on segment boundaries are deliberately rejected because
    their near-field set is a ridge or a boundary layer, not an interior point.
    """
    p0, p1, q0, q1 = (np.asarray(z, dtype=float) for z in (p0, p1, q0, q1))
    if any(z.shape != (3,) or not np.all(np.isfinite(z))
           for z in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    core = float(core_radius_m)
    if not np.isfinite(core) or core <= 0:
        raise ValueError("core_radius_m must be finite and positive")
    dp, dq = p1 - p0, q1 - q0
    lp, lq = float(np.linalg.norm(dp)), float(np.linalg.norm(dq))
    if lp == 0.0 or lq == 0.0:
        raise ValueError("segments must have positive length")
    sine = float(np.linalg.norm(np.cross(dp, dq)) / (lp * lq))
    if sine <= 1e-6:
        raise ValueError("Duffy point map requires non-parallel segments")
    closest = _closest_segment_parameters(p0, p1, q0, q1)
    if closest is None or min(closest) <= 1e-8 or max(closest) >= 1.0 - 1e-8:
        raise ValueError("Duffy point map requires an interior closest-point pair")
    previous = None
    last_relative_change = float("inf")
    for order in orders:
        value = _duffy_segment_pair_order(p0, p1, q0, q1, core, order, closest)
        if previous is not None:
            last_relative_change = abs(value - previous) / max(abs(value), 1e-300)
            if abs(value - previous) <= atol + rtol * abs(value):
                return value
        previous = value
    raise RuntimeError(
        "Duffy segment quadrature did not converge through order "
        f"{orders[-1]} (relative change={last_relative_change:.3g}, "
        f"closest={closest}, sin_angle={sine:.6g})"
    )


def analytic_reduced_segment_pair_integral(
    p0, p1, q0, q1, core_radius_m, *, rtol=1e-8, atol=1e-14,
    orders=(8, 12, 16, 24, 32, 48, 64, 96, 128, 192),
):
    """Integrate one segment parameter analytically and adapt over the other.

    For fixed s on the first segment, the t-integral of the regularized
    Neumann kernel is an elementary asinh difference. This removes the
    narrow transverse peak and also handles parallel ridges and endpoint
    closest points, which the point-centred Duffy map intentionally rejects.
    Returns the geometric double integral, including dl_i dot dl_j.
    """
    p0, p1, q0, q1 = (np.asarray(z, dtype=float) for z in (p0, p1, q0, q1))
    if any(z.shape != (3,) or not np.all(np.isfinite(z))
           for z in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    core = float(core_radius_m)
    if not np.isfinite(core) or core <= 0:
        raise ValueError("core_radius_m must be finite and positive")
    if not (0 < rtol < 1) or atol < 0:
        raise ValueError("invalid quadrature tolerances")
    u, v = p1 - p0, q1 - q0
    lu, lv = float(np.linalg.norm(u)), float(np.linalg.norm(v))
    if lu == 0.0 or lv == 0.0:
        raise ValueError("segments must have positive length")
    c = float(v @ v)
    sqrt_c = np.sqrt(c)
    w0 = p0 - q0
    projection0 = float(w0 @ v) / c
    projection_slope = float(u @ v) / c

    # Split where the projection of the first segment onto the second
    # crosses either endpoint. The reduced integrand is smooth on each part.
    breaks = [0.0, 1.0]
    if abs(projection_slope) > 32.0 * np.finfo(float).eps:
        for target in (0.0, 1.0):
            s_cross = (target - projection0) / projection_slope
            if 0.0 < s_cross < 1.0:
                breaks.append(float(s_cross))
    breaks = sorted(set(breaks))

    def reduced(s):
        w = w0[None, :] + np.asarray(s)[:, None] * u[None, :]
        projection = (w @ v) / c
        cross = np.cross(w, v[None, :])
        rho = np.sqrt(core * core + np.einsum("ij,ij->i", cross, cross) / c)
        return (
            np.arcsinh(sqrt_c * (1.0 - projection) / rho)
            - np.arcsinh(-sqrt_c * projection / rho)
        ) / sqrt_c

    previous = None
    last_relative_change = float("inf")
    for order in orders:
        nodes, weights = np.polynomial.legendre.leggauss(int(order))
        total = 0.0
        for left, right in zip(breaks[:-1], breaks[1:]):
            half = 0.5 * (right - left)
            mid = 0.5 * (right + left)
            s = mid + half * nodes
            total += half * float(weights @ reduced(s))
        value = float((u @ v) * total)
        if previous is not None:
            last_relative_change = abs(value - previous) / max(abs(value), 1e-300)
            if abs(value - previous) <= atol + rtol * abs(value):
                return value
        previous = value
    raise RuntimeError(
        "analytic-reduced segment quadrature did not converge through order "
        f"{orders[-1]} (relative change={last_relative_change:.3g}, "
        f"projection_breaks={breaks})"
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
    machine_eps = np.finfo(float).eps
    if a <= np.finfo(float).tiny or c <= np.finfo(float).tiny:
        raise ValueError("segments must have positive length")
    denom = a * c - b * b
    s_num, s_den = (0.0, denom)
    t_num, t_den = (0.0, denom)
    if denom <= 64.0 * machine_eps * a * c:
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
    sc_value = s_num / s_den
    tc_value = t_num / t_den
    param_eps = 64.0 * machine_eps
    sc = 0.0 if abs(sc_value) <= param_eps else sc_value
    tc = 0.0 if abs(tc_value) <= param_eps else tc_value
    return float(np.linalg.norm(w + sc * u - tc * v))


def _ridge_longitudinal_integral(p0, p1, q0, q1, core, t_values):
    """Integrate the first segment parameter analytically for fixed t."""
    dp, dq = p1 - p0, q1 - q0
    length = float(np.linalg.norm(dp))
    axis = dp / length
    offset = p0 - q0
    offset_parallel = float(offset @ axis)
    offset_perp = offset - offset_parallel * axis
    velocity_parallel = float(dq @ axis)
    velocity_perp = dq - velocity_parallel * axis
    t = np.asarray(t_values, dtype=float)
    transverse = offset_perp[None, :] - t[:, None] * velocity_perp[None, :]
    rho = np.sqrt(core * core + np.einsum("ij,ij->i", transverse, transverse))
    x_lo = offset_parallel - velocity_parallel * t
    x_hi = x_lo + length
    return (np.arcsinh(x_hi / rho) - np.arcsinh(x_lo / rho)) / length


def ridge_regularized_segment_pair_integral(
    p0, p1, q0, q1, core_radius_m, *,
    rtol=1e-8, atol=1e-14, order=16, max_panels=256,
):
    """Integrate a near-parallel regularized Neumann pair in ridge coordinates.

    With e=(p1-p0)/L and v_parallel=(q1-q0).e, set
    x=L*s-v_parallel*t+(p0-q0).e. The longitudinal integral is then exact:
        int dx/sqrt(x*x+rho(t)**2)
          = asinh(x_hi/rho)-asinh(x_lo/rho).
    Only the common/ridge coordinate t remains for numerical quadrature.
    The returned value includes (p1-p0).(q1-q0), but not mu0/(4*pi).
    """
    p0, p1, q0, q1 = (np.asarray(z, dtype=float) for z in (p0, p1, q0, q1))
    if any(z.shape != (3,) or not np.all(np.isfinite(z))
           for z in (p0, p1, q0, q1)):
        raise ValueError("segment endpoints must be finite 3-vectors")
    core = float(core_radius_m)
    if not np.isfinite(core) or core <= 0.0:
        raise ValueError("core_radius_m must be finite and positive")
    dp, dq = p1 - p0, q1 - q0
    lp, lq = float(np.linalg.norm(dp)), float(np.linalg.norm(dq))
    if lp <= 0.0 or lq <= 0.0:
        raise ValueError("segments must have positive length")
    if not (0.0 < rtol < 1.0) or atol < 0.0 or order < 2:
        raise ValueError("invalid quadrature tolerances/order")
    if max_panels < 2:
        raise ValueError("max_panels must be at least 2")

    axis = dp / lp
    velocity_parallel = float(dq @ axis)
    v_perp = dq - velocity_parallel * axis
    speed = float(np.linalg.norm(v_perp))
    offset = p0 - q0
    offset_parallel = float(offset @ axis)
    offset_perp = offset - offset_parallel * axis
    if speed <= 64.0 * np.finfo(float).eps * lq:
        # For exactly parallel segments rho is constant, so the remaining
        # ridge-coordinate integral also has a closed form.
        rho = float(np.sqrt(core * core + offset_perp @ offset_perp))

        def primitive(x):
            return x * np.arcsinh(x / rho) - np.hypot(x, rho)

        lo0, hi0 = offset_parallel, offset_parallel + lp
        lo1, hi1 = lo0 - velocity_parallel, hi0 - velocity_parallel
        geometric = (
            primitive(lo1) - primitive(hi1)
            - primitive(lo0) + primitive(hi0)
        ) / (lp * velocity_parallel)
        return float((dp @ dq) * geometric)
    if speed > 64.0 * np.finfo(float).eps * lq:
        t_star = float(np.clip((offset_perp @ v_perp) / (speed * speed), 0.0, 1.0))
        rho_star = float(np.sqrt(core * core +
                                 np.linalg.norm(offset_perp - t_star * v_perp)**2))
        width = rho_star / speed
    else:
        t_star, width = 0.5, 1.0

    # Resolve the narrow transverse profile around its closest point before
    # applying a composite Gauss rule. Clipping and set() remove duplicate cuts.
    cuts = {0.0, 1.0, t_star}
    for multiplier in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0):
        cuts.add(float(np.clip(t_star - multiplier * width, 0.0, 1.0)))
        cuts.add(float(np.clip(t_star + multiplier * width, 0.0, 1.0)))
    cuts = sorted(cuts)
    nodes, weights = np.polynomial.legendre.leggauss(int(order))

    def integrate(panels):
        value = 0.0
        for lo, hi in zip(cuts[:-1], cuts[1:]):
            if hi <= lo:
                continue
            edges = np.linspace(lo, hi, int(panels) + 1)
            mids = 0.5 * (edges[:-1] + edges[1:])
            halves = 0.5 * np.diff(edges)
            t = (mids[:, None] + halves[:, None] * nodes[None, :]).ravel()
            w = (halves[:, None] * weights[None, :]).ravel()
            value += float(np.dot(w, _ridge_longitudinal_integral(
                p0, p1, q0, q1, core, t)))
        return float((dp @ dq) * value)

    previous = None
    panels = 1
    while panels <= int(max_panels):
        value = integrate(panels)
        if previous is not None and abs(value - previous) <= atol + rtol * abs(value):
            return value
        previous, panels = value, panels * 2
    raise RuntimeError(
        "ridge-coordinate segment quadrature did not converge by "
        f"{max_panels} panels (closest t={t_star:.8g}, width={width:.8g})"
    )
