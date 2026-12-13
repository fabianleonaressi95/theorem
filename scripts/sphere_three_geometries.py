"""Three deliberately separate exact geometry backends.

Real/hyperreal: first-order dual-number deformation over Q (a jet model,
not a full ultrapower construction of *R).
p-adic: valuation balls and shells for rational points.
Ideal geometry: principal ideals in Q[x], with exact Euclidean gcd.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable


@dataclass(frozen=True)
class Dual:
    """First-order jet a + b*eps, eps^2=0."""
    real: Fraction
    infinitesimal: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, "real", Fraction(self.real))
        object.__setattr__(self, "infinitesimal", Fraction(self.infinitesimal))

    def __add__(self, other):
        other = as_dual(other)
        return Dual(self.real + other.real, self.infinitesimal + other.infinitesimal)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.real, -self.infinitesimal)

    def __sub__(self, other):
        return self + (-as_dual(other))

    def __mul__(self, other):
        other = as_dual(other)
        return Dual(self.real * other.real, self.real * other.infinitesimal + self.infinitesimal * other.real)

    __rmul__ = __mul__

    def standard_part(self) -> Fraction:
        return self.real


def as_dual(value) -> Dual:
    return value if isinstance(value, Dual) else Dual(Fraction(value))


def dual_sphere_residual(x: Dual, center: Dual, radius: Dual) -> Dual:
    """1D sphere/quadric residual (x-center)^2-radius^2 in dual numbers."""
    delta = x - center
    return delta * delta - radius * radius


def vp_rational(x: Fraction, p: int) -> int | float:
    """Return v_p(x); v_p(0)=+infinity. Validate p is prime."""
    x = Fraction(x)
    if p < 2 or any(p % k == 0 for k in range(2, int(p**0.5) + 1)):
        raise ValueError("p must be prime")
    if x == 0:
        return float("inf")
    def exponent(n):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        return e
    return exponent(abs(x.numerator)) - exponent(x.denominator)


@dataclass(frozen=True)
class PadicBall:
    center: Fraction
    precision: int
    p: int

    def __post_init__(self):
        object.__setattr__(self, "center", Fraction(self.center))
        vp_rational(Fraction(1), self.p)  # prime validation

    def contains(self, x: Fraction) -> bool:
        return vp_rational(Fraction(x) - self.center, self.p) >= self.precision

    def relation(self, other: "PadicBall") -> str:
        if self.p != other.p:
            raise ValueError("balls must use the same prime")
        # Ultrametric balls intersect iff the smaller ball is contained in the larger.
        if self.precision >= other.precision and other.contains(self.center):
            return "self_inside_other"
        if other.precision >= self.precision and self.contains(other.center):
            return "other_inside_self"
        return "disjoint"


def poly_trim(poly: Iterable[Fraction]) -> tuple[Fraction, ...]:
    coeffs = [Fraction(c) for c in poly]
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    return tuple(coeffs or [Fraction(0)])


def poly_divmod(a, b):
    a, b = list(poly_trim(a)), poly_trim(b)
    if b == (Fraction(0),):
        raise ZeroDivisionError("polynomial division by zero")
    q = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        k = len(a) - len(b)
        c = a[-1] / b[-1]
        q[k] = c
        for j, bj in enumerate(b):
            a[k + j] -= c * bj
        while len(a) > 1 and a[-1] == 0:
            a.pop()
    return poly_trim(q), poly_trim(a)


def poly_gcd(a, b):
    a, b = poly_trim(a), poly_trim(b)
    while b != (Fraction(0),):
        _, r = poly_divmod(a, b)
        a, b = b, r
    if a == (Fraction(0),):
        return a
    lead = a[-1]
    return poly_trim(c / lead for c in a)


@dataclass(frozen=True)
class PrincipalIdealQx:
    """Principal ideal (f) in Q[x], coefficients in ascending degree order."""
    generator: tuple[Fraction, ...]

    def __post_init__(self):
        object.__setattr__(self, "generator", poly_trim(self.generator))

    def intersection_variety_generator(self, other: "PrincipalIdealQx") -> tuple[Fraction, ...]:
        """Generator of (f)+(g); its zero set is V(f) intersect V(g)."""
        return poly_gcd(self.generator, other.generator)


def common_rational_roots_from_linear_ideals(ideals: Iterable[PrincipalIdealQx]):
    """Return the common rational root when the summed ideal is linear; else None."""
    items = list(ideals)
    if not items:
        return None
    g = items[0].generator
    for ideal in items[1:]:
        g = poly_gcd(g, ideal.generator)
    if len(g) == 2:
        return -g[0] / g[1]
    return None