#!/usr/bin/env python3
"""Reproducible elementary checks for the supplied NUME transcription.

This script checks arithmetic only. It does not validate the source PDFs or
establish any physical interpretation of the NUME.
"""
from __future__ import annotations

import json
import math


def compact_mother_identity_literal() -> float:
    """Evaluate the CMMI exactly as transcribed in the user-supplied formula."""
    a = math.exp(13.0 / 12.0) * math.sqrt(11.0 / (2.0 * math.pi)) / (2.0 ** 0.25)
    first = math.sqrt(64.0 * ((-a) ** (-24)))
    second = (
        math.exp(-math.pi * math.sqrt(22.0))
        + 12.0**3
        + 1.0
        - 1.0 / (12.0**3 + 1.0)
    )
    return first * second


def page46_dn_reconstruction() -> dict[str, float]:
    """Recompute the page-46 chain from the rounded numbers in the transcription."""
    numerator = 2.94036515
    denominator = 2.09285402
    modular_invariant = 1.16599502
    seventh_root = (numerator / denominator) ** (1.0 / 7.0)
    reconstructed_dn = seventh_root / modular_invariant
    return {
        "ratio": numerator / denominator,
        "seventh_root": seventh_root,
        "reconstructed_dn": reconstructed_dn,
        "exact_dn": 2.0 * math.sqrt(2.0) / math.pi,
        "absolute_error": reconstructed_dn - 2.0 * math.sqrt(2.0) / math.pi,
        "relative_error": (
            reconstructed_dn / (2.0 * math.sqrt(2.0) / math.pi) - 1.0
        ),
    }


def de_aquino_dimensionless_factor(
    mass_ratio: float, eta: float, refractive_index: float, temperature_energy: float
) -> float:
    """Evaluate the dimensionless De Aquino transcription for kT supplied as energy.

    The caller must supply kT in energy units and use consistent SI values for
    G, c, and hbar. This evaluates the transcription only; it does not validate
    its claimed physical identification with alpha.
    """
    gravitational_constant = 6.67430e-11
    speed_of_light = 299792458.0
    hbar = 1.054571817e-34
    return (
        mass_ratio**2
        * gravitational_constant
        / (speed_of_light**5 * hbar)
        * (eta * refractive_index * temperature_energy) ** 2
    )


def de_aquino_mass_ratio(xi: float) -> float:
    """Return m_g/m_i0 from De Aquino Eq. (41), as transcribed in the source."""
    return 3.0 - 2.0 * math.sqrt(1.0 + xi * xi)


def de_aquino_critical_xi() -> float:
    """Positive threshold |xi| = sqrt(5)/2 where Eq. (41) gives m_g = 0."""
    return math.sqrt(5.0) / 2.0


def main() -> None:
    dn = 2.0 * math.sqrt(2.0) / math.pi
    arithmetic_closure = 5825.0 ** (1.0 / 18.0)
    golden_ratio = (1.0 + math.sqrt(5.0)) / 2.0
    cmmi = compact_mother_identity_literal()
    derivative_claim = 1.0 / (7.0 * 17.944 * 5.412)
    page46 = page46_dn_reconstruction()

    report = {
        "dn": dn,
        "pi2_dn2": math.pi**2 * dn**2,
        "fourth_power": (math.pi**2 * dn**2) ** 4,
        "root18_4096_plus_1729": arithmetic_closure,
        "golden_ratio": golden_ratio,
        "root18_minus_phi": arithmetic_closure - golden_ratio,
        "cmmi_literal_transcription": cmmi,
        "cmmi_declared_value": 1.6181840272,
        "cmmi_difference_from_declared": cmmi - 1.6181840272,
        "claimed_derivative_expression": derivative_claim,
        "claimed_derivative_decimal": 0.0423,
        "page46_rounded_reconstruction": page46,\n        "de_aquino_critical_abs_xi": de_aquino_critical_xi(),\n        "de_aquino_mass_ratio_at_threshold": de_aquino_mass_ratio(de_aquino_critical_xi()),\n        "de_aquino_mass_ratio_at_zero_momentum": de_aquino_mass_ratio(0.0),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
