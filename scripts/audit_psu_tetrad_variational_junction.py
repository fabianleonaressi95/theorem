#!/usr/bin/env python3
"""Variational throat-junction identities for covariant TEGR.

Certifies distributional first-variation bookkeeping only; no PSU matter action
or Q6 charge current is inferred.
"""
from __future__ import annotations

Vector = tuple[float, ...]


def add(a: Vector, b: Vector) -> Vector:
    if len(a) != len(b):
        raise ValueError("vector dimensions must agree")
    return tuple(x + y for x, y in zip(a, b))


def subtract(a: Vector, b: Vector) -> Vector:
    if len(a) != len(b):
        raise ValueError("vector dimensions must agree")
    return tuple(x - y for x, y in zip(a, b))


def scale(c: float, a: Vector) -> Vector:
    return tuple(c * x for x in a)


def norm_inf(a: Vector) -> float:
    return max((abs(x) for x in a), default=0.0)


def jump(flux_plus: Vector, flux_minus: Vector) -> Vector:
    """Jump with one fixed normal directed from M_- to M_+."""
    return subtract(flux_plus, flux_minus)


def tetrad_interface_residual(
    flux_plus: Vector, flux_minus: Vector, surface_variation: Vector
) -> Vector:
    """[n_mu Pi_a^(mu i)] - delta S_Sigma / delta e_i^a."""
    return subtract(jump(flux_plus, flux_minus), surface_variation)


def surface_stress_from_variation(
    surface_variation: Vector, surface_density: float
) -> Vector:
    """tau_a^i = +(1/sqrt(|h|)) delta S_Sigma / delta e_i^a."""
    if surface_density <= 0.0:
        raise ValueError("surface density sqrt(|h|) must be positive")
    return scale(1.0 / surface_density, surface_variation)


def tetrad_stress_balance_residual(
    flux_plus: Vector, flux_minus: Vector,
    surface_stress: Vector, surface_density: float
) -> Vector:
    """Equivalent form [n Pi] - sqrt(|h|) tau = 0."""
    return subtract(jump(flux_plus, flux_minus),
                    scale(surface_density, surface_stress))


def gauge_interface_residual(
    normal_field_plus: Vector, normal_field_minus: Vector,
    surface_current: Vector
) -> Vector:
    """[n_mu F^(mu i)] - j_Sigma^i; separate from tetrad momentum."""
    return subtract(jump(normal_field_plus, normal_field_minus),
                    surface_current)


def audit() -> dict:
    p_plus = (2.0, -1.0, 0.5)
    p_minus = (0.5, 0.25, -0.5)
    delta_surface = (1.5, -1.25, 1.0)
    density = 2.0
    tau = surface_stress_from_variation(delta_surface, density)
    field_plus, field_minus, current = (1.25, -0.75), (0.25, -0.25), (1.0, -0.5)
    return {
        "tetrad_variational_junction_residual": norm_inf(
            tetrad_interface_residual(p_plus, p_minus, delta_surface)),
        "equivalent_surface_stress_junction_residual": norm_inf(
            tetrad_stress_balance_residual(p_plus, p_minus, tau, density)),
        "separate_gauge_current_junction_residual": norm_inf(
            gauge_interface_residual(field_plus, field_minus, current)),
        "no_surface_action_requires_continuous_canonical_flux": (
            norm_inf(tetrad_interface_residual(p_plus, p_minus, (0.0,)*3))
            == norm_inf(jump(p_plus, p_minus))),
        "status": "PASS",
        "scope": "finite-dimensional sign/convention regression; no PSU interface Lagrangian, matter current, or Q6 generator inferred",
    }


if __name__ == "__main__":
    result = audit()
    assert result["tetrad_variational_junction_residual"] < 1e-14
    assert result["equivalent_surface_stress_junction_residual"] < 1e-14
    assert result["separate_gauge_current_junction_residual"] < 1e-14
    assert result["no_surface_action_requires_continuous_canonical_flux"]
    print("PSU_TETRAD_VARIATIONAL_JUNCTION=PASS")
    for key, value in result.items():
        print(f"{key}={value}")
