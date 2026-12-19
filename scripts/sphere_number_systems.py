"""Exact arithmetic helpers for sphere families over selected coefficient systems.

This module deliberately implements only rational Euclidean intersection data and
the p-adic valuation of nonzero rationals. It does not pretend to implement
hyperreal, surreal, complex-metric, quaternionic, or general p-adic geometry.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from typing import Literal


@dataclass(frozen=True)
class SphereIntersection:
    """Radical-plane offset and signed squared radius, exactly over Q."""
    center_distance: Fraction
    axial_offset: Fraction
    radius_squared: Fraction

    @property
    def kind(self) -> Literal["circle", "tangent", "empty", "concentric"]:
        if self.center_distance == 0:
            return "concentric"
        if self.radius_squared > 0:
            return "circle"
        if self.radius_squared == 0:
            return "tangent"
        return "empty"


def rational_two_sphere_section(
    r1: Fraction, r2: Fraction, center_distance: Fraction
) -> SphereIntersection:
    """Return exact section data for two Euclidean spheres with rational data.

    Preconditions: radii are nonnegative and center_distance is nonnegative.
    The input distance is already the Euclidean distance, not its square.
    """
    r1, r2, d = Fraction(r1), Fraction(r2), Fraction(center_distance)
    if r1 < 0 or r2 < 0 or d < 0:
        raise ValueError("radii and center distance must be nonnegative")
    if d == 0:
        return SphereIntersection(d, Fraction(0), Fraction(0))
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    rho2 = r1 * r1 - a * a
    return SphereIntersection(d, a, rho2)


def vp_rational(x: Fraction, p: int) -> int:
    """p-adic valuation v_p(x) for nonzero rational x."""
    x = Fraction(x)
    if p < 2:
        raise ValueError("p must be a prime")
    # Trial-division primality check; adequate for this small exact utility.
    for k in range(2, int(p**0.5) + 1):
        if p % k == 0:
            raise ValueError("p must be prime")
    if x == 0:
        raise ValueError("v_p(0) is +infinity; use a separate zero case")
    def exponent(n: int) -> int:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        return e
    return exponent(abs(x.numerator)) - exponent(x.denominator)


def abs_p_rational(x: Fraction, p: int) -> Fraction | Literal["infinity"]:
    """Return |x|_p exactly as a rational; zero is represented by 'infinity'."""
    x = Fraction(x)
    if x == 0:
        return "infinity"
    return Fraction(1, p ** vp_rational(x, p)) if vp_rational(x, p) >= 0 else Fraction(p ** (-vp_rational(x, p)), 1)


def ultrametric_check(x: Fraction, y: Fraction, p: int) -> bool:
    """Check |x+y|_p <= max(|x|_p, |y|_p) exactly."""
    ax, ay, axy = abs_p_rational(x, p), abs_p_rational(y, p), abs_p_rational(x + y, p)
    # Represent |0|_p by 0 for comparison, not by the valuation infinity.
    ax = Fraction(0) if ax == "infinity" else ax
    ay = Fraction(0) if ay == "infinity" else ay
    axy = Fraction(0) if axy == "infinity" else axy
    return axy <= max(ax, ay)


SYSTEM_PROFILES = {
    "N": {"field": False, "ordered": True, "geometry": "discrete subset"},
    "Z": {"field": False, "ordered": True, "geometry": "discrete subset"},
    "Q": {"field": True, "ordered": True, "geometry": "exact rational algebra"},
    "R": {"field": True, "ordered": True, "geometry": "Euclidean metric"},
    "C": {"field": True, "ordered": False, "geometry": "complex algebraic quadric"},
    "H": {"field": False, "division_algebra": True, "ordered": False, "geometry": "norm and rotations"},
    "*R": {"field": True, "ordered": True, "geometry": "non-Archimedean ordered extension"},
    "No": {"field": True, "ordered": True, "geometry": "surreal ordered field; proper class"},
    "Q_p": {"field": True, "ordered": False, "geometry": "ultrametric valuation"},
}
