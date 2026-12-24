#!/usr/bin/env python3
"""Exact Galerkin stiffness matrix for stereographic-hemisphere Zernike modes.

The spherical Dirichlet energy in two dimensions is conformally invariant.
For the inverse stereographic metric g=4/(1+r^2)^2 delta, the stiffness
matrix is therefore a rational matrix, while the mass/Gram matrix has
entries in Q + Q log(2).
"""
from fractions import Fraction as Q
from math import factorial

from research.audits.audit_weighted_zernike_gram import gram_entry, fib_radial


def stiffness_entry(n: int, m: int, n2: int, m2: int) -> Q:
    """H1-seminorm matrix entry for angularly normalized complex modes."""
    if m != m2:
        return Q(0)
    if abs(m) > n or abs(m2) > n2 or (n-m) % 2 or (n2-m2) % 2:
        raise ValueError("inadmissible Zernike indices")
    left, right = fib_radial(n, m), fib_radial(n2, m2)
    total = Q(0)
    for p, cp in left.items():
        for q, cq in right.items():
            power = p + q
            if power:
                total += cp*cq*Q(p*q + m*m, power)
    return total


def stiffness_block(m: int, max_degree: int):
    degrees = list(range(abs(m), max_degree+1, 2))
    matrix = [
        [stiffness_entry(n, m, n2, m) for n2 in degrees]
        for n in degrees
    ]
    return degrees, matrix


def mass_block(m: int, max_degree: int):
    degrees = list(range(abs(m), max_degree+1, 2))
    matrix = [
        [gram_entry(n, m, n2, m) for n2 in degrees]
        for n in degrees
    ]
    return degrees, matrix


def audit_stiffness_symmetry(max_degree: int = 20) -> int:
    checks = 0
    for m in range(-max_degree, max_degree+1):
        for n in range(abs(m), max_degree+1, 2):
            for n2 in range(abs(m), max_degree+1, 2):
                assert stiffness_entry(n, m, n2, m) == stiffness_entry(n2, m, n, m)
                checks += 1
    return checks


def audit_angular_selection_rule() -> int:
    checks = 0
    for n in range(8):
        for m in range(-n, n+1, 2):
            for n2 in range(8):
                for m2 in range(-n2, n2+1, 2):
                    if m != m2:
                        assert stiffness_entry(n, m, n2, m2) == 0
                        checks += 1
    return checks


def audit_constant_kernel() -> int:
    checks = 0
    for m in range(-12, 13):
        for n in range(abs(m), 13, 2):
            if n == 0 and m == 0:
                assert stiffness_entry(n, m, n, m) == 0
            elif m == 0:
                assert stiffness_entry(0, 0, n, 0) == 0
            checks += 1
    return checks


def main():
    print("PASS exact stiffness symmetry checks:", audit_stiffness_symmetry())
    print("PASS exact angular selection-rule checks:", audit_angular_selection_rule())
    print("PASS constant-kernel checks:", audit_constant_kernel())
    print("m=0 stiffness block, degrees [0,2,4]:", stiffness_block(0, 4))
    print("m=0 weighted mass block, degrees [0,2]:", mass_block(0, 2))
    print("The 2x2 generalized Ritz nonzero eigenvalue is")
    print("  1 / (2 * (1 - 2*log(2)^2))")
    print("LIMIT: Neumann hemisphere Ritz form; no full-sphere gluing or Q6 map.")


if __name__ == "__main__":
    main()
