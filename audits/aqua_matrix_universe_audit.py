#!/usr/bin/env python3
"""Reproduce selected arithmetic in the Aqua-Matrix Universe audit.

This script checks arithmetic only. It does not validate physical assumptions,
source citations, or the proposed water-matrix/gravity interpretation.
"""
from __future__ import annotations

import json
import math

SIGMA = 5.670374419e-8
G = 6.67430e-11
C = 299_792_458.0


def run_audit() -> dict[str, float]:
    # §5: Schwarzschild refractive-index identity, evaluated at compactness x.
    x = 0.2
    n = (1.0 - x) ** -0.5
    lapse = 1.0 / n

    # §9: flexoelectric contact charge.
    mu = 1.14e-9
    strain = 0.01
    radius = 4.5e-6
    q_contact_c = math.pi * mu * strain * radius

    # §9: continuous linear ramp to 1e14 collisions/s in 900 s,
    # q=0.36 fC per collision, then constant rate until 20 C.
    q_collision = 0.36e-15
    max_rate = 1.0e14
    ramp_s = 900.0
    q_at_ramp_end = q_collision * 0.5 * max_rate * ramp_s
    current_after_ramp = q_collision * max_rate
    extra_s = (20.0 - q_at_ramp_end) / current_after_ramp
    flash_s = ramp_s + extra_s
    q_at_3min = q_collision * 0.5 * (max_rate / ramp_s) * 180.0**2
    q_at_18min = q_at_ramp_end + current_after_ramp * (1080.0 - ramp_s)

    # §17: selected stellar count/luminosity/radius.
    n_stars = 2.0e22
    luminosity_w = 3.8e26
    radius_m = 4.40e26
    t_cmb = (n_stars * luminosity_w / (4.0 * math.pi * radius_m**2 * SIGMA)) ** 0.25
    # Same inputs, but use the manuscript's own lower/upper census.
    t_low_count = (4.2e21 * luminosity_w / (4.0 * math.pi * radius_m**2 * SIGMA)) ** 0.25
    t_high_count = (8.9e21 * luminosity_w / (4.0 * math.pi * radius_m**2 * SIGMA)) ** 0.25

    # §19: one day per 1000 years; Schwarzschild exterior static lapse.
    ratio = 1.0 / 365_250.0
    compactness_gap = ratio**2  # 1 - Rs/R
    radius_over_rs = 1.0 / (1.0 - compactness_gap)
    gamma = 1.0 / ratio
    frequency_350nm = C / (350e-9)
    frequency_observed = frequency_350nm / gamma
    wavelength_observed_m = C / frequency_observed
    flare_internal_s = 76.0 * 60.0 / gamma
    t_external_k = t_cmb / gamma

    return {
        "schwarzschild_lapse_at_x_0p2": lapse,
        "schwarzschild_inverse_index_at_x_0p2": 1.0 / n,
        "flexoelectric_charge_1pct_C": q_contact_c,
        "flexoelectric_charge_1pct_fC": q_contact_c / 1e-15,
        "lightning_charge_at_15min_C": q_at_ramp_end,
        "lightning_current_after_ramp_A": current_after_ramp,
        "lightning_flash_time_min": flash_s / 60.0,
        "lightning_charge_at_3min_C": q_at_3min,
        "lightning_charge_at_18min_C": q_at_18min,
        "cmb_temperature_selected_inputs_K": t_cmb,
        "cmb_temperature_low_census_K": t_low_count,
        "cmb_temperature_high_census_K": t_high_count,
        "gravastar_compactness_gap_1_minus_Rs_over_R": compactness_gap,
        "gravastar_radius_over_Rs": radius_over_rs,
        "gravastar_gamma": gamma,
        "350nm_observed_frequency_GHz": frequency_observed / 1e9,
        "350nm_observed_wavelength_cm": wavelength_observed_m * 100.0,
        "76min_internal_time_ms": flare_internal_s * 1000.0,
        "redshifted_2p7244K_microkelvin": 2.7244 / gamma * 1e6,
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
