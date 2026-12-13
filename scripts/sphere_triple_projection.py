"""Exact triple-sphere intersections and exact coordinate projections of circles.

All input data and conic coefficients are rational. Triple intersection points
are represented as a+b*sqrt(discriminant), without floating-point square roots.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Literal

from scripts.sphere_family_real_demo import Sphere3, CircleSection, sphere_intersection

Q3 = tuple[Fraction, Fraction, Fraction]


@dataclass(frozen=True)
class QuadraticSurd:
    """Exact real algebraic number a + b*sqrt(d), with rational a,b,d."""
    a: Fraction
    b: Fraction
    d: Fraction

    def __post_init__(self):
        object.__setattr__(self, "a", Fraction(self.a))
        object.__setattr__(self, "b", Fraction(self.b))
        object.__setattr__(self, "d", Fraction(self.d))
        if self.d < 0:
            raise ValueError("real quadratic surd requires d >= 0")

    def __str__(self):
        if self.b == 0 or self.d == 0:
            return str(self.a)
        return f"({self.a}) + ({self.b})*sqrt({self.d})"


@dataclass(frozen=True)
class TripleIntersection:
    classification: Literal[
        "two_points", "tangent_point", "empty", "circle", "sphere", "point"
    ]
    points: tuple[tuple[QuadraticSurd, QuadraticSurd, QuadraticSurd], ...]
    discriminant: Fraction | None
    degeneracy: Literal[
        "independent_radical_planes", "parallel_distinct_radical_planes",
        "coincident_radical_planes", "one_trivial_radical_equation",
        "zero_normal_inconsistent", "all_three_spheres_coincident"
    ] = "independent_radical_planes"
    component: CircleSection | None = None
    reason: str | None = None


@dataclass(frozen=True)
class ProjectedConic:
    projection: Literal["xy", "xz", "yz"]
    classification: Literal["ellipse", "segment", "empty", "point"]
    center: tuple[Fraction, Fraction]
    # For ellipse: A*U^2 + 2*B*U*V + C*V^2 = radius_squared.
    quadratic: tuple[Fraction, Fraction, Fraction] | None
    radius_squared: Fraction
    # For a segment: L1*U + L2*V = 0 and U^2+V^2 <= radius_squared.
    segment_line: tuple[Fraction, Fraction] | None


def _dot(a: Q3, b: Q3) -> Fraction:
    return sum((x*y for x, y in zip(a, b)), Fraction(0))


def _sub(a: Q3, b: Q3) -> Q3:
    return tuple(x-y for x, y in zip(a, b))


def _add(a: Q3, b: Q3) -> Q3:
    return tuple(x+y for x, y in zip(a, b))


def _scale(s: Fraction, v: Q3) -> Q3:
    return tuple(s*x for x in v)


def _cross(a: Q3, b: Q3) -> Q3:
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def _norm2(v: Q3) -> Fraction:
    return _dot(v, v)


def triple_sphere_intersection(
    s1: Sphere3, s2: Sphere3, s3: Sphere3
) -> TripleIntersection:
    """Solve three rational 3D sphere equations exactly over quadratic surds."""
    centers = (s1.center, s2.center, s3.center)
    spheres = (s1, s2, s3)
    normals = []
    rhs = []
    c0 = centers[0]
    for sphere in spheres[1:]:
        n = _sub(sphere.center, c0)
        k = (_norm2(sphere.center) - _norm2(c0)
             + s1.radius**2 - sphere.radius**2) / 2
        normals.append(n)
        rhs.append(k)

    n1, n2 = normals
    k1, k2 = rhs
    direction = _cross(n1, n2)
    denom = _norm2(direction)
    if denom == 0:
        # The radical-plane normals are dependent. Resolve every affine
        # degeneracy instead of returning a generic "dependent" label.
        zero1 = _norm2(n1) == 0
        zero2 = _norm2(n2) == 0
        if zero1 and k1 != 0 or zero2 and k2 != 0:
            return TripleIntersection(
                "empty", (), None, "zero_normal_inconsistent",
                reason="A concentric sphere equation reduces to 0 = nonzero."
            )
        if zero1 and zero2:
            if k1 == 0 and k2 == 0:
                if s1.radius == 0:
                    p0 = tuple(QuadraticSurd(x, 0, 0) for x in s1.center)
                    return TripleIntersection(
                        "point", (p0,), None, "all_three_spheres_coincident",
                        reason="All three sphere equations define the same radius-zero sphere."
                    )
                return TripleIntersection(
                    "sphere", (), None, "all_three_spheres_coincident",
                    reason="All three sphere equations define the same sphere surface."
                )
            return TripleIntersection(
                "empty", (), None, "zero_normal_inconsistent",
                reason="At least one concentric radical equation is inconsistent."
            )

        # Choose the nonzero normal and test whether the two planes coincide.
        n, k = (n1, k1) if not zero1 else (n2, k2)
        other_n, other_k = (n2, k2) if not zero1 else (n1, k1)
        # Dependent normals: other_n = lambda*n. The plane equations agree
        # iff other_k = lambda*k; use a nonzero coordinate for lambda.
        idx = next(i for i, value in enumerate(n) if value != 0)
        lam = other_n[idx] / n[idx]
        if other_k != lam * k:
            return TripleIntersection(
                "empty", (), None, "parallel_distinct_radical_planes",
                reason="The radical planes are parallel and distinct."
            )

        # Coincident radical planes (or one equation 0=0): intersect the
        # remaining plane with the first sphere exactly.
        plane_kind = ("one_trivial_radical_equation"
                      if zero1 or zero2 else "coincident_radical_planes")
        signed = k - _dot(n, s1.center)
        normal2 = _norm2(n)
        center = tuple(s1.center[i] + signed*n[i]/normal2 for i in range(3))
        rho2 = s1.radius**2 - signed**2/normal2
        section = CircleSection(center, n, rho2,
                                "circle" if rho2 > 0 else
                                "tangent" if rho2 == 0 else "empty")
        if rho2 < 0:
            return TripleIntersection(
                "empty", (), None, plane_kind, component=section,
                reason="The coincident radical plane misses the first sphere."
            )
        if rho2 == 0:
            p0 = tuple(QuadraticSurd(x, 0, 0) for x in center)
            return TripleIntersection(
                "tangent_point", (p0,), None, plane_kind, component=section,
                reason="The radical plane is tangent to the first sphere."
            )
        return TripleIntersection(
            "circle", (), None, plane_kind, component=section,
            reason="The common locus is the exact circle cut from the first sphere by the common radical plane."
        )

    # Exact point p on the intersection line of the two radical planes.
    p = _scale(1/denom, _add(_scale(k1, _cross(n2, direction)),
                              _scale(k2, _cross(direction, n1))))
    q = _sub(p, s1.center)
    A = denom
    B = 2 * _dot(direction, q)
    C = _norm2(q) - s1.radius**2
    disc = B*B - 4*A*C
    if disc < 0:
        return TripleIntersection("empty", (), disc)

    base = tuple(p[i] - B*direction[i]/(2*A) for i in range(3))
    coeff = tuple(direction[i]/(2*A) for i in range(3))
    if disc == 0:
        point = tuple(QuadraticSurd(base[i], Fraction(0), Fraction(0))
                      for i in range(3))
        return TripleIntersection("tangent_point", (point,), disc)

    plus = tuple(QuadraticSurd(base[i], coeff[i], disc) for i in range(3))
    minus = tuple(QuadraticSurd(base[i], -coeff[i], disc) for i in range(3))
    return TripleIntersection("two_points", (plus, minus), disc)


def project_circle(section: CircleSection, projection: Literal["xy", "xz", "yz"]) -> ProjectedConic:
    """Project a real 3D circle exactly onto a coordinate plane.

    If the dropped coordinate of the circle-plane normal is nonzero, the
    projection is a nondegenerate ellipse with rational conic coefficients.
    If it is zero, the orthogonal projection is a closed line segment.
    """
    if section.classification != "circle":
        raise ValueError("projection requires a nondegenerate circle")
    axes = {"xy": (0, 1, 2), "xz": (0, 2, 1), "yz": (1, 2, 0)}
    if projection not in axes:
        raise ValueError("projection must be xy, xz, or yz")
    i, j, k = axes[projection]
    ni, nj, nk = section.normal[i], section.normal[j], section.normal[k]
    center = (section.center[i], section.center[j])
    rho2 = section.radius_squared
    if nk == 0:
        if rho2 == 0:
            kind = "point"
        else:
            kind = "segment"
        return ProjectedConic(
            projection, kind, center, None, rho2, (ni, nj)
        )

    A = 1 + (ni/nk)**2
    B = ni*nj/(nk**2)
    C = 1 + (nj/nk)**2
    return ProjectedConic(
        projection, "ellipse", center, (A, B, C), rho2, None
    )


def analyze_triples(spheres: tuple[Sphere3, ...]):
    """Analyze every unordered triple; exact algebraic point coordinates."""
    if len(spheres) < 3:
        raise ValueError("at least three spheres are required")
    return tuple({
        "sphere_triple": tuple(s.name for s in triple),
        "intersection": triple_sphere_intersection(*triple),
    } for triple in combinations(spheres, 3))


def analyze_pair_projections(spheres: tuple[Sphere3, ...]):
    """Return exact xy/xz/yz projections for every pairwise intersection circle."""
    if len(spheres) < 2:
        raise ValueError("at least two spheres are required")
    out = []
    for a, b in combinations(spheres, 2):
        section = sphere_intersection(a, b)
        if section.classification == "circle":
            out.append({
                "sphere_pair": (a.name, b.name),
                "section": section,
                "projections": tuple(project_circle(section, plane)
                                     for plane in ("xy", "xz", "yz")),
            })
    return tuple(out)
