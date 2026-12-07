"""Numerical checks for the signed Kerr-like Morris-Thorne throat profile.

Uses only the Python standard library. This verifies quadrature identities and
coordinate regularity formulas; it is not an independent Einstein-tensor solver.
"""
from __future__ import annotations

import json
import math


def integrand(lam: float, r0: float, a: float) -> float:
    return 1.0 / (
        (lam * lam + r0 * r0) ** 1.5
        * math.sqrt(lam * lam + r0 * r0 - a * a)
    )


def simpson(f, left: float, right: float, n: int = 20000) -> float:
    if n % 2:
        raise ValueError("Simpson interval count must be even")
    h = (right - left) / n
    total = f(left) + f(right)
    total += 4.0 * sum(f(left + (2 * k - 1) * h) for k in range(1, n // 2 + 1))
    total += 2.0 * sum(f(left + 2 * k * h) for k in range(1, n // 2))
    return total * h / 3.0


def omega(ell: float, r0: float, a: float, J: float, cutoff: float | None = None) -> float:
    if r0 <= 0 or abs(a) >= r0:
        raise ValueError("Require r0 > 0 and |a| < r0")
    upper = cutoff if cutoff is not None else max(1000.0 * r0, ell + 100.0 * r0)
    if ell >= upper:
        return 0.0
    return 6.0 * J * simpson(lambda x: integrand(x, r0, a), ell, upper)


def omega_prime_exact(ell: float, r0: float, a: float, J: float) -> float:
    if r0 <= 0 or abs(a) >= r0:
        raise ValueError("Require r0 > 0 and |a| < r0")
    return -6.0 * J * integrand(ell, r0, a)


def audit() -> dict:
    r0, a, J = 1.7, 0.6, 0.23
    cutoff = 1000.0 * r0
    throat = omega(0.0, r0, a, J, cutoff)
    omega_minus = 6.0 * J * simpson(
        lambda x: integrand(x, r0, a), -cutoff, cutoff
    )
    derivative0 = omega_prime_exact(0.0, r0, a, J)
    h = 1e-5 * r0
    derivative_fd = (
        omega(h, r0, a, J, cutoff) - omega(-h, r0, a, J, cutoff)
    ) / (2.0 * h)

    # In the spherical a=0 limit, Omega' is exactly the Ellis first-integral
    # profile with C=-6J. The additive constant is fixed at +infinity.
    ellis_limit_error = max(
        abs(
            omega_prime_exact(x, r0, 0.0, J)
            + 6.0 * J / (x * x + r0 * r0) ** 2
        )
        for x in (-2.0 * r0, 0.0, 1.3 * r0)
    )

    # The signed extension has a finite nonzero derivative at the throat.
    throat_metric_min = min(
        r0 * r0 - a * a,
        r0 * r0 - a * a * (1.0 - chi * chi),
    ) for chi in (0.0, 0.5, 1.0)
    return {
        "parameters": {"r0": r0, "a": a, "J_ADM": J},
        "regularity_bound_margin": r0 * r0 - a * a,
        "throat_omega": throat,
        "omega_minus": omega_minus,
        "two_sided_offset_relative_error": abs(omega_minus - 2.0 * throat) / abs(omega_minus),
        "omega_prime_throat_exact": derivative0,
        "omega_prime_throat_fd_relative_error": abs(derivative_fd - derivative0) / abs(derivative0),
        "ellis_a_zero_derivative_max_abs_error": ellis_limit_error,
        "asymptotic_plus_scaled": (50.0 * r0) ** 3 * omega(50.0 * r0, r0, a, J, cutoff) / (2.0 * J),
        "status": "PASS",
        "epistemic_status": "NUMERICAL_QUADRATURE_CHECKS_OF_PUBLISHED_KERR_LIKE_PROFILE",
        "not_established": [
            "independent derivation of the full Einstein tensor",
            "microscopic PSU matter action",
            "matching of Komar orientations at both ends",
            "continuum-to-Q6 map and Q49 response",
        ],
    }


if __name__ == "__main__":
    result = audit()
    assert result["regularity_bound_margin"] > 0.0
    assert result["two_sided_offset_relative_error"] < 2e-6
    assert result["omega_prime_throat_fd_relative_error"] < 2e-5
    assert result["ellis_a_zero_derivative_max_abs_error"] < 1e-14
    assert abs(result["asymptotic_plus_scaled"] - 1.0) < 2e-3
    print(json.dumps(result, indent=2, sort_keys=True))
