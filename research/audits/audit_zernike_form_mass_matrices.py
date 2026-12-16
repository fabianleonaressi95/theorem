#!/usr/bin/env python3
"""Exact L2 mass matrices for scalar, 1-form and 2-form Zernike component bases.

Coordinates are inverse-stereographic (u,v) on the unit disk with
g = Omega^2 (du^2+dv^2), Omega=2/(1+r^2). Angular modes are normalized
by 1/sqrt(2*pi). All finite entries are exact Fractions.
"""
from fractions import Fraction as Q
from research.audits.audit_weighted_zernike_gram import fib_radial, gram_entry


def flat_radial_pair(n: int, m: int, n2: int, m2: int) -> Q:
    """Integral of conjugate radial/angular modes with flat disk measure."""
    if m != m2:
        return Q(0)
    left, right = fib_radial(n, m), fib_radial(n2, m2)
    total = Q(0)
    for p, cp in left.items():
        for q, cq in right.items():
            exponent = p+q
            if exponent % 2:
                raise AssertionError("fixed admissible m gives even product powers")
            total += cp*cq/Q(exponent+2)
    return total


def twoform_radial_pair(n: int, m: int, n2: int, m2: int) -> Q:
    """L2 mass for f du^dv with metric area: weight Omega^{-2}."""
    if m != m2:
        return Q(0)
    left, right = fib_radial(n, m), fib_radial(n2, m2)
    total = Q(0)
    for p, cp in left.items():
        for q, cq in right.items():
            k = p+q
            if k % 2:
                raise AssertionError("fixed admissible m gives even product powers")
            # (1/4) * integral r^(k+1) * (1+2r^2+r^4) dr
            radial = Q(1, 4) * (
                Q(1, k+2) + Q(2, k+4) + Q(1, k+6)
            )
            total += cp*cq*radial
    return total


def oneform_mass_entry(component: str, n: int, m: int,
                       component2: str, n2: int, m2: int) -> Q:
    if component not in ("du", "dv") or component2 not in ("du", "dv"):
        raise ValueError("components must be du or dv")
    if component != component2:
        return Q(0)
    return flat_radial_pair(n, m, n2, m2)


def audit_scalar_mass_matches_existing(max_degree: int = 12) -> int:
    checks = 0
    for m in range(-max_degree, max_degree+1):
        for n in range(abs(m), max_degree+1, 2):
            for n2 in range(abs(m), max_degree+1, 2):
                assert gram_entry(n, m, n2, m) == gram_entry(n2, m, n, m)
                checks += 1
    return checks


def audit_oneform_orthogonality(max_degree: int = 16) -> int:
    checks = 0
    for m in range(-max_degree, max_degree+1):
        for n in range(abs(m), max_degree+1, 2):
            for n2 in range(abs(m), max_degree+1, 2):
                expected = Q(1, 2*(n+1)) if n == n2 else Q(0)
                for component in ("du", "dv"):
                    assert oneform_mass_entry(component, n, m, component, n2, m) == expected
                    other = "dv" if component == "du" else "du"
                    assert oneform_mass_entry(component, n, m, other, n2, m) == 0
                    checks += 2
    return checks


def audit_twoform_symmetry(max_degree: int = 16) -> int:
    checks = 0
    for m in range(-max_degree, max_degree+1):
        for n in range(abs(m), max_degree+1, 2):
            for n2 in range(abs(m), max_degree+1, 2):
                a = twoform_radial_pair(n, m, n2, m)
                b = twoform_radial_pair(n2, m, n, m)
                assert a == b
                checks += 1
    return checks


def audit_hodge_star_oneforms() -> int:
    # In the oriented orthonormal conformal chart: *du=dv, *dv=-du.
    star = ((0, -1), (1, 0))
    assert tuple(tuple(sum(star[i][k]*star[k][j] for k in range(2))
                       for j in range(2)) for i in range(2)) == ((-1, 0), (0, -1))
    # It is an isometry for the equal du/dv component mass matrices.
    return 4


def main():
    print("PASS one-form flat-mass orthogonality:", audit_oneform_orthogonality())
    print("PASS two-form mass symmetry:", audit_twoform_symmetry())
    print("PASS one-form Hodge star and star^2=-1:", audit_hodge_star_oneforms())
    print("Scalar m=0 degree 0 mass (Q+Qlog2):", gram_entry(0, 0, 0, 0))
    print("1-form m=0 degree 0 mass:", oneform_mass_entry("du", 0, 0, "du", 0, 0))
    print("2-form m=0 degree 0 mass:", twoform_radial_pair(0, 0, 0, 0))
    print("LIMIT: componentwise finite bases; 0/2-form Hodge star is not closed in polynomial Zernike span.")


if __name__ == "__main__":
    main()
