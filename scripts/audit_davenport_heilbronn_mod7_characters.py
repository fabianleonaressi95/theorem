#!/usr/bin/env python3
"""Numerical audit of the period-7 Davenport--Heilbronn character expansion.

The paper of Balanzario--Sanchez-Ortiz gives the period-7 coefficients and
alpha=0.80194... . We identify alpha with 1/(2 cos(2 pi/7)) and verify
the expansion in the primitive order-6 Dirichlet character modulo 7.
Floating-point checks are diagnostics, not a proof of the exact phase identity.
"""
from __future__ import annotations

import cmath
import math


TOL = 2.0e-12
Q = 7
GENERATOR = 3
ALPHA = 1.0 / (2.0 * math.cos(2.0 * math.pi / 7.0))
SQRT7 = math.sqrt(7.0)
ZETA6 = cmath.exp(2j * math.pi / 6.0)


def require_close(name: str, actual: complex | float, expected: complex | float,
                  tol: float = TOL) -> None:
    error = abs(actual - expected)
    if error > tol:
        raise AssertionError(
            f"{name}: actual={actual!r}, expected={expected!r}, error={error:.3e}"
        )
    print(f"PASS {name}: error={error:.3e}")


def character_exponent_table() -> dict[int, int]:
    table: dict[int, int] = {}
    residue = 1
    for exponent in range(6):
        table[residue] = exponent
        residue = (residue * GENERATOR) % Q
    if len(table) != 6 or residue != 1:
        raise AssertionError("3 must generate (Z/7Z)^*")
    return table


def main() -> None:
    # The reciprocal of 2 cos(2 pi/7) is the positive real root in (0,1)
    # of X^3 + 2 X^2 - X - 1.
    polynomial = ALPHA**3 + 2 * ALPHA**2 - ALPHA - 1
    require_close("alpha minimal polynomial", polynomial, 0.0)
    require_close("alpha matches published decimal", ALPHA, 0.801937735804838, 2e-15)

    residues = character_exponent_table()
    expected_coefficients = {
        1: 1.0,
        2: -(1.0 + ALPHA),
        3: -ALPHA,
        4: ALPHA,
        5: 1.0 + ALPHA,
        6: -1.0,
    }

    # Fourier expansion on C_6: a_r = sum_j c_j chi(r)^j.
    c = []
    for j in range(6):
        cj = sum(
            expected_coefficients[r] * ZETA6 ** (-j * residues[r])
            for r in range(1, 7)
        ) / 6.0
        c.append(cj)

    t7 = math.sqrt(3.0) * (2.0 * ALPHA + 1.0) / 3.0
    expected_c1 = 0.5 + 0.5j * t7
    require_close("Fourier coefficient c0", c[0], 0.0)
    require_close("Fourier coefficient c1", c[1], expected_c1)
    require_close("Fourier coefficient c2", c[2], 0.0)
    require_close("Fourier coefficient c3", c[3], 0.0)
    require_close("Fourier coefficient c4", c[4], 0.0)
    require_close("Fourier coefficient c5", c[5], expected_c1.conjugate())

    # Primitive order-6 Dirichlet character chi(3)=exp(2 pi i/6).
    def chi(n: int) -> complex:
        n %= Q
        if n == 0:
            return 0j
        return ZETA6 ** residues[n]

    require_close("character oddness chi(-1)=-1", chi(-1), -1.0)
    tau = sum(chi(r) * cmath.exp(2j * math.pi * r / Q) for r in range(1, Q))
    require_close("Gauss sum modulus squared", abs(tau) ** 2, Q, 2e-12)

    root_number = tau / (1j * SQRT7)
    require_close("root number modulus", abs(root_number), 1.0, 2e-12)
    require_close("coefficient/root-number phase", c[5] / c[1], -root_number, 2e-12)

    print(f"alpha = {ALPHA:.15f}")
    print(f"t_7 = {t7:.15f}")
    print(f"tau(chi) = {tau.real:.15f} {tau.imag:+.15f}i")
    print(
        "epsilon(chi) = "
        f"{root_number.real:.15f} {root_number.imag:+.15f}i"
    )
    print("All period-7 Davenport-Heilbronn numerical audits passed.")


if __name__ == "__main__":
    main()
