"""Exact spherical-log disparity for two retinal rays on the unit sphere."""
from __future__ import annotations

from math import acos, atan2, cos, sin, sqrt
from typing import Sequence


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x*y for x, y in zip(a, b))


def _unit(a: Sequence[float]) -> tuple[float, float, float]:
    n = sqrt(_dot(a, a))
    if n < 1e-14:
        raise ValueError("zero ray")
    return tuple(x/n for x in a)


def _log_at(base: Sequence[float], point: Sequence[float]):
    c = max(-1.0, min(1.0, _dot(base, point)))
    theta = acos(c)
    if theta < 1e-12:
        return (0.0, 0.0, 0.0)
    s = sin(theta)
    if abs(s) < 1e-12:
        raise ValueError("spherical logarithm is undefined at antipodes")
    scale = theta/s
    return tuple(scale*(point[i]-c*base[i]) for i in range(3))


def spherical_log_disparity(
    ray_left: Sequence[float], ray_right: Sequence[float]
) -> tuple[float, float, float, float]:
    """Return (cyclopean azimuth, elevation, horizontal, vertical).

    The cyclopean direction is the normalized geodesic midpoint of the two
    unit rays. Disparity is Log_c(ray_right)-Log_c(ray_left), expressed in
    the orthonormal azimuth/elevation tangent frame at c. The construction
    is symmetric under exchanging the eyes (the two disparity coordinates
    change sign), and is exact on S^2 away from antipodal configurations.
    """
    left, right = _unit(ray_left), _unit(ray_right)
    midpoint_sum = tuple(left[i]+right[i] for i in range(3))
    if sqrt(_dot(midpoint_sum, midpoint_sum)) < 1e-12:
        raise ValueError("spherical logarithm is undefined at antipodes")
    center = _unit(midpoint_sum)
    x, y, z = center
    h = atan2(x, z)
    v = atan2(y, sqrt(x*x+z*z))
    log_l, log_r = _log_at(center, left), _log_at(center, right)
    delta = tuple(log_r[i]-log_l[i] for i in range(3))
    eh = (cos(h), 0.0, -sin(h))
    ev = (-sin(v)*sin(h), cos(v), -sin(v)*cos(h))
    return h, v, _dot(delta, eh), _dot(delta, ev)
