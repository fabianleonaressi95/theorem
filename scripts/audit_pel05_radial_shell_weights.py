#!/usr/bin/env python3
"""Audit the blind PEL-05 radial ground-state shell-weight benchmark.

Standard-library only. The analytic derivations are documented in
open-problems/PEL05_INDEPENDENT_SPECTRAL_STATE_SELECTION.md.
"""
from __future__ import annotations

from math import factorial, isclose, pi, sin, sqrt

PHI = (1.0 + sqrt(5.0)) / 2.0
TOL = 2.0e-12


def dirichlet_cumulative_mass(x: float) -> float:
    """Stable evaluation of 2*integral_0^x sin(pi*t)^2 dt."""
    if x >= 0.1:
        return x - sin(2.0 * pi * x) / (2.0 * pi)
    # The closed form subtracts nearly equal numbers for small x.
    # Integrate 1-cos(2*pi*x) by its alternating Taylor series instead.
    return sum(
        (-1.0) ** (k + 1)
        * (2.0 * pi) ** (2 * k)
        * x ** (2 * k + 1)
        / (factorial(2 * k) * (2 * k + 1))
        for k in range(1, 13)
    )


def dirichlet_shell_weight(n: int) -> float:
    """Ground-state probability in (R*phi^(-(n+1)), R*phi^-n]."""
    x_n = PHI ** (-n)
    x_next = PHI ** (-(n + 1))
    return dirichlet_cumulative_mass(x_n) - dirichlet_cumulative_mass(x_next)


def neumann_shell_weight(n: int) -> float:
    """Constant Neumann-ground-state probability in the same shell."""
    return (1.0 - PHI ** -3) * PHI ** (-3 * n)


def dirichlet_inner_tail(n_shells: int) -> float:
    """Probability in the unresolved inner ball r <= R*phi^-n_shells."""
    return dirichlet_cumulative_mass(PHI ** (-n_shells))


def neumann_inner_tail(n_shells: int) -> float:
    """Volume fraction of the unresolved inner ball."""
    return PHI ** (-3 * n_shells)


def main() -> None:
    n_shells = 80
    wd = [dirichlet_shell_weight(n) for n in range(n_shells)]
    wn = [neumann_shell_weight(n) for n in range(n_shells)]

    assert all(w > 0.0 for w in wd)
    assert all(w > 0.0 for w in wn)
    assert isclose(sum(wd) + dirichlet_inner_tail(n_shells), 1.0,
                   rel_tol=0.0, abs_tol=TOL)
    assert isclose(sum(wn) + neumann_inner_tail(n_shells), 1.0,
                   rel_tol=0.0, abs_tol=TOL)
    assert abs(wd[0] - wn[0]) > 0.4
    assert isclose(wd[0], 0.27445839190778487,
                   rel_tol=0.0, abs_tol=5.0e-15)
    assert isclose(wn[0], 0.7639320225002103,
                   rel_tol=0.0, abs_tol=5.0e-15)

    print("PEL-05 radial shell-weight audit: PASS")
    print(f"phi = {PHI:.15f}")
    print("n   Dirichlet weight       Neumann weight")
    for n in range(6):
        print(f"{n:<2}  {wd[n]:.12f}       {wn[n]:.12f}")
    print(f"Dirichlet normalization + inner tail: "
          f"{sum(wd) + dirichlet_inner_tail(n_shells):.15f}")
    print(f"Neumann normalization + inner tail: "
          f"{sum(wn) + neumann_inner_tail(n_shells):.15f}")
    print("Interpretation: boundary-condition sensitivity is detected; "
          "no Pellis coefficient is fitted or inferred.")


if __name__ == "__main__":
    main()
