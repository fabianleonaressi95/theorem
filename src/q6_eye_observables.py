"""Independent per-eye geometric observables for binocular Q6 analysis.

Computed from calibrated unit gaze rays before Q6 quantization. These measure
angular excursion on S², not ocular torsion, Cartan curvature, or physiology.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import atan2, sqrt
from typing import Sequence

Vector3 = tuple[float, float, float]


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _cross(a: Sequence[float], b: Sequence[float]) -> Vector3:
    return (a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])


def _norm(a: Sequence[float]) -> float:
    return sqrt(_dot(a, a))


def _unit(a: Sequence[float]) -> Vector3:
    if len(a) != 3:
        raise ValueError("gaze rays must be three-dimensional")
    n = _norm(a)
    if n <= 1e-15:
        raise ValueError("gaze rays must be nonzero")
    return (a[0]/n, a[1]/n, a[2]/n)


def spherical_distance(a: Sequence[float], b: Sequence[float]) -> float:
    """Geodesic angle in radians between two nonzero gaze directions."""
    u, v = _unit(a), _unit(b)
    return atan2(_norm(_cross(u, v)), max(-1.0, min(1.0, _dot(u, v))))


def eye_excursion(ray: Sequence[float], calibrated_reference: Sequence[float]) -> float:
    """Squared geodesic excursion from an eye-specific calibration ray (rad²)."""
    angle = spherical_distance(ray, calibrated_reference)
    return angle * angle


@dataclass(frozen=True)
class BinocularExcursion:
    g_left: float
    g_right: float
    delta: float
    selected_channel: str


def binocular_excursion(
    ray_left: Sequence[float],
    ray_right: Sequence[float],
    reference_left: Sequence[float],
    reference_right: Sequence[float],
    *,
    tie_tolerance: float = 1e-12,
) -> BinocularExcursion:
    """Return pre-quantization per-eye excursion and antisymmetric contrast.

    Positive delta selects the left logical channel; negative delta selects
    the right logical channel; a tie selects neither. This is a candidate
    rule for testing, not a causal or physiological claim.
    """
    if tie_tolerance < 0:
        raise ValueError("tie_tolerance must be nonnegative")
    g_left = eye_excursion(ray_left, reference_left)
    g_right = eye_excursion(ray_right, reference_right)
    delta = g_left - g_right
    if delta > tie_tolerance:
        selected = "Q_L"
    elif delta < -tie_tolerance:
        selected = "Q_R"
    else:
        selected = "NONE"
    return BinocularExcursion(g_left, g_right, delta, selected)
