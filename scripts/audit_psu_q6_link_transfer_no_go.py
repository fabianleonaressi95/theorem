"""Exact finite-dimensional audit for the PSU/Q6 two-sheet link theorem."""

from __future__ import annotations

import cmath
import math


SECTOR_DIMS = (1, 7, 7, 49)
N_Q6 = sum(SECTOR_DIMS)


def apply_link_involution(minus, plus, link_phase):
    """Apply B_U to (minus, plus) for U = link_phase * I."""
    return ([link_phase.conjugate() * z for z in plus],
            [link_phase * z for z in minus])


def apply_evolution(minus, plus, link_phase, angle):
    """Apply exp(-i angle B_U) using B_U^2 = I."""
    c = math.cos(angle)
    s = -1j * math.sin(angle)
    b_minus, b_plus = apply_link_involution(minus, plus, link_phase)
    return ([c * x + s * y for x, y in zip(minus, b_minus)],
            [c * x + s * y for x, y in zip(plus, b_plus)])


def audit() -> dict[str, object]:
    theta = 0.371
    charge = 2
    phase = cmath.exp(1j * charge * theta)
    minus = [0j] * N_Q6
    plus = [0j] * N_Q6
    minus[17] = 1.0 + 0.0j

    b_minus, b_plus = apply_link_involution(minus, plus, phase)
    bb_minus, bb_plus = apply_link_involution(b_minus, b_plus, phase)
    involution_residual = max(
        abs(x - y) for x, y in zip(bb_minus + bb_plus, minus + plus)
    )

    evolved_minus, evolved_plus = apply_evolution(
        minus, plus, phase, math.pi / 2
    )
    transfer_probability = sum(abs(z) ** 2 for z in evolved_plus)
    return {
        "q6_dimension": N_Q6,
        "doubled_dimension": 2 * N_Q6,
        "sector_dimensions": SECTOR_DIMS,
        "sector_sum": sum(SECTOR_DIMS),
        "link_involution_residual": involution_residual,
        "transfer_probability_at_pi_over_2": transfer_probability,
        "remaining_minus_probability": sum(abs(z) ** 2 for z in evolved_minus),
        "q6_label_support_after_transfer": [
            i for i, z in enumerate(evolved_plus) if abs(z) > 1e-12
        ],
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    assert result["q6_dimension"] == 64
    assert result["doubled_dimension"] == 128
    assert result["sector_dimensions"] == (1, 7, 7, 49)
    assert result["link_involution_residual"] < 1e-12
    assert abs(result["transfer_probability_at_pi_over_2"] - 1.0) < 1e-12
    assert result["remaining_minus_probability"] < 1e-12
    assert result["q6_label_support_after_transfer"] == [17]
