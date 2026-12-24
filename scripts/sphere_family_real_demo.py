"""Exact rational sphere-family intersections with a numerical real-octant audit.

The algebraic intersection data are exact over Q (using squared distances).
The circle sampling/octant occupancy is explicitly NUMERIC: it is a reproducible
witness search, not a proof that every possible octant has been found.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import cos, sin, sqrt, pi
from typing import Literal

Q3 = tuple[Fraction, Fraction, Fraction]
Vec3 = tuple[float, float, float]


@dataclass(frozen=True)
class Sphere3:
    center: Q3
    radius: Fraction
    name: str = "sphere"

    def __post_init__(self):
        if len(self.center) != 3:
            raise ValueError("sphere center must have three coordinates")
        object.__setattr__(self, "center", tuple(Fraction(x) for x in self.center))
        object.__setattr__(self, "radius", Fraction(self.radius))
        if self.radius < 0:
            raise ValueError("radius must be nonnegative")


@dataclass(frozen=True)
class CircleSection:
    """Exact circle data: rational center, normal, and squared radius."""
    center: Q3
    normal: Q3
    radius_squared: Fraction
    classification: Literal["circle", "tangent", "empty", "coincident", "concentric_disjoint"]


@dataclass(frozen=True)
class OctantAudit:
    octants_found: tuple[str, ...]
    samples: int
    status: Literal["NUMERIC_WITNESSES_ONLY"]
    points: tuple[Vec3, ...]


def _sub(a: Q3, b: Q3) -> Q3:
    return tuple(x - y for x, y in zip(a, b))


def _dot(a: Q3, b: Q3) -> Fraction:
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def sphere_intersection(a: Sphere3, b: Sphere3) -> CircleSection:
    """Exact intersection classification and circle equation data over Q."""
    delta = _sub(b.center, a.center)
    d2 = _dot(delta, delta)
    if d2 == 0:
        if a.radius == b.radius:
            return CircleSection(a.center, (Fraction(0),) * 3, Fraction(0), "coincident")
        return CircleSection(a.center, (Fraction(0),) * 3, Fraction(0), "concentric_disjoint")

    numerator = a.radius**2 - b.radius**2 + d2
    center = tuple(a.center[i] + numerator * delta[i] / (2 * d2) for i in range(3))
    rho2 = a.radius**2 - numerator**2 / (4 * d2)
    if rho2 > 0:
        kind = "circle"
    elif rho2 == 0:
        kind = "tangent"
    else:
        kind = "empty"
    return CircleSection(center, delta, rho2, kind)


def _unit(v: Vec3) -> Vec3:
    n = sqrt(sum(x * x for x in v))
    return tuple(x / n for x in v)


def _cross(a: Vec3, b: Vec3) -> Vec3:
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def sample_circle_octants(section: CircleSection, samples: int = 4096) -> OctantAudit:
    """Find sampled strict-octant witnesses on a real circle.

    The section equation is exact, but constructing an orthonormal frame and
    sampling angles uses binary floating point. Results are therefore NUMERIC.
    """
    if samples < 8:
        raise ValueError("use at least eight samples")
    if section.classification != "circle":
        raise ValueError("octant sampling requires a nondegenerate real circle")
    n = _unit(tuple(float(x) for x in section.normal))
    helper = (1.0, 0.0, 0.0) if abs(n[0]) < 0.8 else (0.0, 1.0, 0.0)
    u = _unit(_cross(n, helper))
    v = _unit(_cross(n, u))
    c = tuple(float(x) for x in section.center)
    radius = sqrt(float(section.radius_squared))
    witnesses: dict[str, Vec3] = {}
    for k in range(samples):
        theta = 2.0 * pi * k / samples
        point = tuple(c[i] + radius * (u[i] * cos(theta) + v[i] * sin(theta))
                      for i in range(3))
        if all(x != 0.0 for x in point):
            key = "".join("+" if x > 0 else "-" for x in point)
            witnesses.setdefault(key, point)
    return OctantAudit(tuple(sorted(witnesses)), samples,
                       "NUMERIC_WITNESSES_ONLY", tuple(witnesses[k] for k in sorted(witnesses)))


def analyze_sphere_family(spheres: tuple[Sphere3, ...], samples: int = 4096):
    """Analyze every pair; return exact section and optional numeric octant audit."""
    if len(spheres) < 2:
        raise ValueError("at least two spheres are required")
    results = []
    for i, j in combinations(range(len(spheres)), 2):
        section = sphere_intersection(spheres[i], spheres[j])
        audit = (sample_circle_octants(section, samples)
                 if section.classification == "circle" else None)
        results.append({
            "sphere_pair": (spheres[i].name, spheres[j].name),
            "section": section,
            "octant_audit": audit,
        })
    return tuple(results)
