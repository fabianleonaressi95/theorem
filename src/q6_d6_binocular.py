"""D6 binocular observation maps and spherical sheaf connection for Q6.

The 8-zone map follows the corrected per-eye encoding used by the
binocular-channel audits. Continuous angular measurements are retained
alongside the discrete Q6 state; quantized labels are never treated as
a complete retinal signal.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import atan2, cos, hypot, sin, sqrt
from typing import Mapping, Sequence

from src.q6_sheaf_vision import Matrix, Q6BinocularSheaf, q6_edges

# Same thresholds used by the v2 binocular MI and eye-geometry audits.
CANONICAL_ZONE_EDGES = (0.17213258, 0.3258972, 0.5186336)
# Earlier quantile-derived thresholds in the correction audit #1384.
# Kept for provenance; do not silently mix them with the v2 convention.
ZONE_EDGES_PR1384 = (0.16835871803629107, 0.32732595961597327,
                     0.533915971298763)


@dataclass(frozen=True)
class BinocularObservation:
    h_left: float
    v_left: float
    h_right: float
    v_right: float
    z_left: int
    z_right: int
    q6_index: int
    sector: str

    @property
    def disparity(self) -> tuple[float, float]:
        return (self.h_right - self.h_left, self.v_right - self.v_left)

    @property
    def cyclopean(self) -> tuple[float, float]:
        return ((self.h_left + self.h_right) / 2.0,
                (self.v_left + self.v_right) / 2.0)


def zone_index(h: float, v: float,
               edges: Sequence[float] = CANONICAL_ZONE_EDGES) -> int:
    """Bijective band(2 bits) x vertical-sign(1 bit) map to 0..7."""
    if len(edges) != 3 or any(edges[i] >= edges[i + 1]
                              for i in range(len(edges) - 1)):
        raise ValueError("three strictly increasing horizontal thresholds required")
    band = sum(abs(h) >= edge for edge in edges)
    return 2 * band + int(v >= 0.0)


def q6_encode(z_left: int, z_right: int) -> int:
    if not (0 <= z_left < 8 and 0 <= z_right < 8):
        raise ValueError("per-eye zone labels must lie in 0..7")
    return 8 * z_left + z_right


def q6_decode(index: int) -> tuple[int, int]:
    if not 0 <= index < 64:
        raise ValueError("Q6 index must lie in 0..63")
    return index // 8, index % 8


def q6_sector(z_left: int, z_right: int) -> str:
    if z_left == 0 and z_right == 0:
        return "1"
    if z_right == 0:
        return "7_L"
    if z_left == 0:
        return "7_R"
    return "49"


def observe_binocular_angles(
    h_left: float, v_left: float, h_right: float, v_right: float,
    edges: Sequence[float] = CANONICAL_ZONE_EDGES,
) -> BinocularObservation:
    zl = zone_index(h_left, v_left, edges)
    zr = zone_index(h_right, v_right, edges)
    return BinocularObservation(h_left, v_left, h_right, v_right,
                                zl, zr, q6_encode(zl, zr), q6_sector(zl, zr))


def ray_from_angles(h: float, v: float) -> tuple[float, float, float]:
    """Unit ray in the camera chart: azimuth h, elevation v, optical axis +z."""
    cv = cos(v)
    return (cv * sin(h), sin(v), cv * cos(h))


def _dot(a, b) -> float:
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def _cross(a, b):
    return (a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])


def _norm(a) -> float:
    return sqrt(_dot(a, a))


def _unit(a):
    n = _norm(a)
    if n < 1e-14:
        raise ValueError("cannot normalize a zero vector")
    return (a[0]/n, a[1]/n, a[2]/n)


def project_point_to_binocular_angles(
    point: tuple[float, float, float],
    baseline: float = 0.065,
    fixation_distance: float = 0.30,
) -> tuple[float, float, float, float]:
    """Pinhole D6 projection as deviations from a finite fixation point.

    Coordinate convention: left eye at +baseline/2, right eye at
    -baseline/2. This mirrored x-axis convention makes positive
    (h_right-h_left) correspond to increased convergence.
    """
    x, y, z = point
    if z <= 0 or baseline <= 0 or fixation_distance <= 0:
        raise ValueError("point must be in front of the eyes; geometry positive")
    eye_l, eye_r = baseline/2.0, -baseline/2.0
    hfix_l = atan2(-eye_l, fixation_distance)
    hfix_r = atan2(-eye_r, fixation_distance)

    def one(eye_x, hfix):
        dx, dz = x - eye_x, z
        habs = atan2(dx, dz)
        vabs = atan2(y, hypot(dx, dz))
        return habs - hfix, vabs

    hl, vl = one(eye_l, hfix_l)
    hr, vr = one(eye_r, hfix_r)
    return hl, vl, hr, vr


def triangulate_deviations(
    h_left: float, v_left: float, h_right: float, v_right: float,
    baseline: float = 0.065, fixation_distance: float = 0.30,
) -> tuple[float, float, float] | None:
    """Closest-point triangulation of two fixation-referenced pinhole rays.

    Returns the midpoint of the closest points, or None for parallel,
    backward-facing, or numerically degenerate rays.
    """
    if baseline <= 0 or fixation_distance <= 0:
        raise ValueError("baseline and fixation distance must be positive")
    eye_l = (baseline/2.0, 0.0, 0.0)
    eye_r = (-baseline/2.0, 0.0, 0.0)
    hfix_l = atan2(-eye_l[0], fixation_distance)
    hfix_r = atan2(-eye_r[0], fixation_distance)
    d_l = ray_from_angles(hfix_l + h_left, v_left)
    d_r = ray_from_angles(hfix_r + h_right, v_right)
    w = (eye_l[0]-eye_r[0], 0.0, 0.0)
    b = _dot(d_l, d_r)
    d = _dot(d_l, w)
    e = _dot(d_r, w)
    den = 1.0 - b*b
    if den < 1e-12:
        return None
    t = (b*e - d) / den
    s = (e - b*d) / den
    if t <= 0.0 or s <= 0.0:
        return None
    p_l = tuple(eye_l[i] + t*d_l[i] for i in range(3))
    p_r = tuple(eye_r[i] + s*d_r[i] for i in range(3))
    return tuple((p_l[i] + p_r[i])/2.0 for i in range(3))


def tangent_frame(h: float, v: float):
    """Orthonormal (ray, azimuth tangent, elevation tangent) frame on S^2."""
    ray = ray_from_angles(h, v)
    eh = (cos(h), 0.0, -sin(h))
    ev = (-sin(v)*sin(h), cos(v), -sin(v)*cos(h))
    return ray, eh, ev


def _rotate_from_to(vector, source_ray, target_ray):
    """Levi-Civita parallel transport along the shortest great-circle arc."""
    axis_raw = _cross(source_ray, target_ray)
    s = _norm(axis_raw)
    c = max(-1.0, min(1.0, _dot(source_ray, target_ray)))
    if s < 1e-14:
        if c > 0.0:
            return vector
        # Antipodal case: deterministic perpendicular rotation axis.
        trial = (1.0, 0.0, 0.0) if abs(source_ray[0]) < 0.8 else (0.0, 1.0, 0.0)
        axis_raw = _cross(source_ray, trial)
        axis = _unit(axis_raw)
        return tuple(-vector[i] + 2.0*axis[i]*_dot(axis, vector)
                     for i in range(3))
    axis = tuple(a/s for a in axis_raw)
    cross_av = _cross(axis, vector)
    av = _dot(axis, vector)
    return tuple(vector[i]*c + cross_av[i]*s + axis[i]*av*(1.0-c)
                 for i in range(3))


def tangent_transport(source_angles: tuple[float, float],
                      target_angles: tuple[float, float]) -> Matrix:
    """2x2 matrix of spherical parallel transport in local tangent frames."""
    rs, es_h, es_v = tangent_frame(*source_angles)
    rt, et_h, et_v = tangent_frame(*target_angles)
    p_h = _rotate_from_to(es_h, rs, rt)
    p_v = _rotate_from_to(es_v, rs, rt)
    return ((_dot(et_h, p_h), _dot(et_h, p_v)),
            (_dot(et_v, p_h), _dot(et_v, p_v)))


def build_spherical_q6_sheaf(
    state_frame_angles: Sequence[tuple[float, float]],
) -> Q6BinocularSheaf:
    """Build edge restrictions from spherical Levi-Civita transport.

    The 64 local frames are estimated from training observations. The
    returned U_e transports 2D disparity tangent coordinates from the
    lower-index state frame to the higher-index state frame.
    """
    if len(state_frame_angles) != 64:
        raise ValueError("exactly 64 state frame angles are required")
    transports = {(u, v): tangent_transport(state_frame_angles[u],
                                             state_frame_angles[v])
                  for u, v, _ in q6_edges()}
    return Q6BinocularSheaf(transports)
