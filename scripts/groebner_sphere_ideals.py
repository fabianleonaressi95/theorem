"""Exact multivariate ideal geometry over Q using Buchberger/lex Groebner bases.

Polynomials are sparse dictionaries: exponent tuples -> Fraction coefficients.
Monomial order is lexicographic in the declared variable order.
This module deliberately implements a small transparent exact core; it is not
a replacement for a full computer algebra system (no F4/F5, elimination API,
or dimension/radical decomposition).
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

Monomial = tuple[int, ...]
Polynomial = dict[Monomial, Fraction]


def clean(poly: Polynomial) -> Polynomial:
    return {m: Fraction(c) for m, c in poly.items() if c}


def constant(c, nvars: int) -> Polynomial:
    c = Fraction(c)
    return {(0,) * nvars: c} if c else {}


def variable(index: int, nvars: int) -> Polynomial:
    if not 0 <= index < nvars:
        raise IndexError(index)
    e = [0] * nvars
    e[index] = 1
    return {tuple(e): Fraction(1)}


def add(a: Polynomial, b: Polynomial) -> Polynomial:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, Fraction(0)) + c
    return clean(out)


def scale(a: Polynomial, c) -> Polynomial:
    c = Fraction(c)
    return clean({m: c * v for m, v in a.items()})


def multiply(a: Polynomial, b: Polynomial) -> Polynomial:
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb))
            out[m] = out.get(m, Fraction(0)) + ca * cb
    return clean(out)


def monomial_multiple(poly: Polynomial, mon: Monomial, coeff=1) -> Polynomial:
    coeff = Fraction(coeff)
    return clean({tuple(x + y for x, y in zip(m, mon)): coeff * c
                  for m, c in poly.items()})


def leading_term(poly: Polynomial):
    if not poly:
        raise ValueError("zero polynomial has no leading term")
    m = max(poly)
    return m, poly[m]


def monomial_divides(a: Monomial, b: Monomial) -> bool:
    return all(x <= y for x, y in zip(a, b))


def monomial_lcm(a: Monomial, b: Monomial) -> Monomial:
    return tuple(max(x, y) for x, y in zip(a, b))


def subtract(a: Polynomial, b: Polynomial) -> Polynomial:
    return add(a, scale(b, -1))


def reduce_polynomial(poly: Polynomial, basis: list[Polynomial]) -> Polynomial:
    """Multivariate division remainder using lex leading monomials."""
    p, remainder = dict(poly), {}
    while p:
        mp, cp = leading_term(p)
        reduced = False
        for g in basis:
            if not g:
                continue
            mg, cg = leading_term(g)
            if monomial_divides(mg, mp):
                qmon = tuple(x - y for x, y in zip(mp, mg))
                p = subtract(p, monomial_multiple(g, qmon, cp / cg))
                reduced = True
                break
        if not reduced:
            remainder[mp] = cp
            del p[mp]
    return clean(remainder)


def s_polynomial(f: Polynomial, g: Polynomial) -> Polynomial:
    mf, cf = leading_term(f)
    mg, cg = leading_term(g)
    common = monomial_lcm(mf, mg)
    qf = tuple(x - y for x, y in zip(common, mf))
    qg = tuple(x - y for x, y in zip(common, mg))
    return subtract(monomial_multiple(f, qf, 1 / cf),
                    monomial_multiple(g, qg, 1 / cg))


def monic(poly: Polynomial) -> Polynomial:
    if not poly:
        return {}
    _, c = leading_term(poly)
    return scale(poly, 1 / c)


def groebner_basis(generators: list[Polynomial]) -> list[Polynomial]:
    """Buchberger algorithm over Q with lexicographic monomial order."""
    basis = []
    for f in generators:
        r = reduce_polynomial(f, basis)
        if r:
            basis.append(monic(r))
    pairs = list(combinations(range(len(basis)), 2))
    cursor = 0
    while cursor < len(pairs):
        i, j = pairs[cursor]
        cursor += 1
        s = reduce_polynomial(s_polynomial(basis[i], basis[j]), basis)
        if s:
            s = monic(s)
            new_index = len(basis)
            basis.append(s)
            pairs.extend((k, new_index) for k in range(new_index))
    # Reduced form: remove any leading term divisible by another basis lead.
    reduced = []
    for i, f in enumerate(basis):
        others = basis[:i] + basis[i + 1:]
        r = reduce_polynomial(f, others)
        if r:
            reduced.append(monic(r))
    # Deduplicate and sort deterministically by leading monomial.
    unique = {}
    for f in reduced:
        unique[leading_term(f)[0]] = f
    return [unique[m] for m in sorted(unique, reverse=True)]


@dataclass(frozen=True)
class IdealQXYZ:
    """Finitely generated ideal in Q[x_1,...,x_n], sparse exact generators."""
    nvars: int
    generators: tuple[Polynomial, ...]

    def __post_init__(self):
        if self.nvars < 1:
            raise ValueError("nvars must be positive")
        for f in self.generators:
            if any(len(m) != self.nvars for m in f):
                raise ValueError("monomial arity does not match nvars")

    def groebner(self) -> list[Polynomial]:
        return groebner_basis(list(self.generators))

    def sum(self, other: "IdealQXYZ") -> "IdealQXYZ":
        if self.nvars != other.nvars:
            raise ValueError("ideals must use the same polynomial ring")
        return IdealQXYZ(self.nvars, self.generators + other.generators)

    def intersection_variety_basis(self, other: "IdealQXYZ") -> list[Polynomial]:
        """A Groebner basis of I+J; its zero locus is V(I) intersect V(J)."""
        return self.sum(other).groebner()

    def ideal_intersection(self, other: "IdealQXYZ") -> "IdealQXYZ":
        """Compute I intersect J by elimination in Q[t,x_1,...,x_n].

        The auxiliary ideal is t*I + (1-t)*J. With lex order t > x_1 > ...,
        its elimination ideal (intersection with Q[x_1,...,x_n]) is I intersect J.
        Returned generators are the exact elimination Groebner basis.
        """
        if self.nvars != other.nvars:
            raise ValueError("ideals must use the same polynomial ring")

        def lift(poly: Polynomial) -> Polynomial:
            return {(0,) + monomial: coefficient
                    for monomial, coefficient in poly.items()}

        t_monomial = (1,) + (0,) * self.nvars
        generators = []
        for polynomial in self.generators:
            generators.append(monomial_multiple(lift(polynomial), t_monomial))
        for polynomial in other.generators:
            lifted = lift(polynomial)
            generators.append(subtract(
                lifted, monomial_multiple(lifted, t_monomial)
            ))

        elimination_basis = groebner_basis(generators)
        eliminated = []
        for polynomial in elimination_basis:
            if all(monomial[0] == 0 for monomial in polynomial):
                eliminated.append({
                    monomial[1:]: coefficient
                    for monomial, coefficient in polynomial.items()
                })
        return IdealQXYZ(self.nvars, tuple(eliminated))


def sphere_polynomial(center: tuple[Fraction, ...], radius: Fraction) -> Polynomial:
    """Return sum_i (x_i-c_i)^2-r^2 over Q, in ascending variable order."""
    center = tuple(Fraction(c) for c in center)
    radius = Fraction(radius)
    n = len(center)
    if n < 1 or radius < 0:
        raise ValueError("need at least one coordinate and nonnegative radius")
    out = constant(sum(c * c for c in center) - radius * radius, n)
    for i, c in enumerate(center):
        e1 = [0] * n
        e1[i] = 1
        e2 = [0] * n
        e2[i] = 2
        out = add(out, {tuple(e1): -2 * c, tuple(e2): Fraction(1)})
    return clean(out)


def format_polynomial(poly: Polynomial, variables=("x", "y", "z")) -> str:
    """Stable human-readable representation for audit logs."""
    if not poly:
        return "0"
    terms = []
    for mon in sorted(poly, reverse=True):
        c = poly[mon]
        factors = [variables[i] if e == 1 else f"{variables[i]}^{e}"
                   for i, e in enumerate(mon) if e]
        body = "*".join(factors)
        terms.append(str(c) if not body else f"{c}*{body}")
    return " + ".join(terms)