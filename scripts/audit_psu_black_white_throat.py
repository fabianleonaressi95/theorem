#!/usr/bin/env python3
"""Algebraic/numerical diagnostic for a reflection-symmetric PSU throat.

This is a reference-metric audit, not a solver for the PSU Einstein equations.
"""
from math import isclose, sqrt


def rho(l: float, a: float) -> float:
    return sqrt(l * l + a * a)


def rho_prime(l: float, a: float) -> float:
    return l / rho(l, a)


def rho_second(l: float, a: float) -> float:
    return a * a / rho(l, a) ** 3


def nec_scaled(l: float, a: float) -> float:
    """Return 8*pi*G*(energy_density + radial_pressure)."""
    r = rho(l, a)
    rp = rho_prime(l, a)
    rpp = rho_second(l, a)
    # Phi = log(N) = 0 for the Ellis-type reference lapse N=1.
    phi_prime = 0.0
    return 2.0 * (phi_prime * rp - rpp) / r


def null_expansions(l: float, a: float):
    """For u=t-l, v=t+l and static rho(l)."""
    r = rho(l, a)
    rp = rho_prime(l, a)
    d_u = -0.5 * rp
    d_v = 0.5 * rp
    return 2.0 * d_v / r, 2.0 * d_u / r


def run():
    a = 2.0
    tol = 1e-12

    # Evenness under l -> -l.
    for l in (0.0, 0.25, 1.0, 3.0):
        assert isclose(rho(l, a), rho(-l, a), abs_tol=tol)
        assert isclose(rho_second(l, a), rho_second(-l, a), abs_tol=tol)
        assert isclose(rho_prime(l, a), -rho_prime(-l, a), abs_tol=tol)

    # Smooth flaring-out throat.
    assert isclose(rho(0.0, a), a, abs_tol=tol)
    assert isclose(rho_prime(0.0, a), 0.0, abs_tol=tol)
    assert isclose(rho_second(0.0, a), 1.0 / a, abs_tol=tol)

    # Exact NEC formula for the reference profile.
    expected = -2.0 / (a * a)
    assert isclose(nec_scaled(0.0, a), expected, rel_tol=tol, abs_tol=tol)
    for l in (0.0, 0.5, 1.0, 2.0):
        assert nec_scaled(l, a) < 0.0

    # Time reversal (t,l)->(-t,-l) reverses both null expansions.
    for l in (0.25, 1.0, 2.0):
        th_plus, th_minus = null_expansions(l, a)
        th_plus_reflected, th_minus_reflected = null_expansions(-l, a)
        assert isclose(th_plus_reflected, -th_plus, abs_tol=tol)
        assert isclose(th_minus_reflected, -th_minus, abs_tol=tol)

    print("PASS: reflection parity rho(-l)=rho(l)")
    print("PASS: regular throat rho(0)=a, rho'(0)=0, rho''(0)=1/a>0")
    print(f"PASS: throat 8*pi*G*(epsilon+p_l) = {expected:.12g}")
    print("PASS: radial NEC combination is negative on sampled l")
    print("PASS: time reversal reverses both null expansions")
    print("SCOPE: reference Ellis-type throat only; no PSU Einstein solution claimed")


if __name__ == "__main__":
    run()
