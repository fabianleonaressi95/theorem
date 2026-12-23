#!/usr/bin/env python3
"""Structural audit for continuum approximants of Q6 left/right circles.

This script checks exact counting identities only. The spectral integral
limits and their analytic evaluations are proved in the accompanying note;
no floating-point spectrum or physical interpretation is claimed here.
"""
import json


def product_torus_counts(n: int, dimension: int):
    if n < 2 or dimension < 1:
        raise ValueError("n >= 2 and dimension >= 1 are required")
    N = n ** dimension
    return {
        "states_per_circle": N,
        "circle_intersection": 1,
        "polarization_support": 2 * (N - 1),
        "polarization_norm_squared": 2 * (N - 1),
        "swap_fixed_states": N,
        "swap_odd_dimension": N * (N - 1) // 2,
        "nonzero_fourier_modes_per_circle": N - 1,
        "polarization_spectral_weight_total": 2 * (N - 1),
    }


def audit():
    line = product_torus_counts(7, 1)
    three_torus = product_torus_counts(7, 3)
    assert line["states_per_circle"] == 7
    assert line["polarization_support"] == 12
    assert line["swap_odd_dimension"] == 21
    assert three_torus["states_per_circle"] == 343
    assert three_torus["polarization_support"] == 684
    assert three_torus["swap_odd_dimension"] == 58653
    return {
        "status": {
            "finite_lattice_counting": "EXACT_CERTIFICATE",
            "continuum_integral_evaluations": "ANALYTIC_EXACT",
            "identification_of_a_physical_1d_meridian": "OPEN",
        },
        "one_dimensional_cycle": {
            "laplacian_eigenvalues": "4 sin^2(pi*j/n), j=0,...,n-1",
            "polarization_resolvent": "2 sum_{j=1}^{n-1} 1/(epsilon+4 sin^2(pi*j/n))",
            "normalized_limit": "2/sqrt(epsilon*(epsilon+4))",
            "small_epsilon_asymptotic": "1/sqrt(epsilon)",
        },
        "three_dimensional_torus": {
            "laplacian_eigenvalues": "4 sum_{a=1}^3 sin^2(pi*k_a/n)",
            "normalized_resolvent_limit": (
                "2 integral_[0,1]^3 dt / "
                "(epsilon+4 sum_a sin^2(pi*t_a))"
            ),
            "epsilon_zero_behavior": "finite; local integrand ~ 1/|t|^2 in dimension 3",
        },
        "pi_normalization": {
            "unnormalized_line_measure": "integral_R dq/(q^2+epsilon)=pi/sqrt(epsilon)",
            "normalized_brillouin_measure": (
                "the 1D lattice limit above has leading coefficient 1, "
                "not pi; the measure normalization differs by 2*pi"
            ),
        },
        "counts_n7": {"meridian_cycle": line, "three_torus": three_torus},
        "warning": (
            "The 1D meridian is a separate effective reduction, not a theorem "
            "about the original three-dimensional left/right circles."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
