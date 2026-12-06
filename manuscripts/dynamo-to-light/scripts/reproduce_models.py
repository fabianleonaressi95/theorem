#!/usr/bin/env python3
"""Reproducible reference calculations for the Dynamo-to-Light manuscript.

Uses only the Python standard library. The generated CSV files are numerical
illustrations, not experimental data and not a substitute for uncertainty or
instrument modelling.
"""
from __future__ import annotations

import argparse
import cmath
import csv
import math
from pathlib import Path

H = 6.62607015e-34       # J s, exact SI
K_B = 1.380649e-23       # J K^-1, exact SI
C = 299792458.0          # m s^-1, exact SI
E_CHARGE = 1.602176634e-19  # C, exact SI


def planck_u_nu(nu_hz: float, temperature_k: float) -> float:
    """Blackbody spectral energy density per unit frequency, J m^-3 Hz^-1."""
    if nu_hz < 0 or temperature_k <= 0:
        raise ValueError("nu_hz must be >= 0 and temperature_k must be > 0")
    if nu_hz == 0:
        return 0.0
    x = H * nu_hz / (K_B * temperature_k)
    # expm1 is accurate when x is small; avoid overflow in the Wien tail.
    if x > 700:
        return 0.0
    return 8.0 * math.pi * H * nu_hz**3 / C**3 / math.expm1(x)


def rayleigh_jeans_u_nu(nu_hz: float, temperature_k: float) -> float:
    """Classical Rayleigh-Jeans spectral energy density per unit frequency."""
    if nu_hz < 0 or temperature_k <= 0:
        raise ValueError("nu_hz must be >= 0 and temperature_k must be > 0")
    return 8.0 * math.pi * nu_hz**2 * K_B * temperature_k / C**3


def photoelectric_threshold_nm(work_function_ev: float) -> float:
    """Threshold wavelength in nm for one-photon photoemission."""
    if work_function_ev <= 0:
        raise ValueError("work function must be positive")
    return H * C / (work_function_ev * E_CHARGE) * 1e9


def photoelectric_stopping_voltage(
    wavelength_nm: float, work_function_ev: float
) -> float:
    """Ideal stopping voltage in volts; zero below one-photon threshold."""
    if wavelength_nm <= 0 or work_function_ev <= 0:
        raise ValueError("wavelength and work function must be positive")
    photon_energy_ev = (H * C / (wavelength_nm * 1e-9)) / E_CHARGE
    return max(0.0, photon_energy_ev - work_function_ev)


def thin_film_reflectance(
    wavelength_nm: float,
    thickness_nm: float,
    n_film: float = 1.33,
    n_incident: float = 1.0,
    n_substrate: float = 1.0,
) -> float:
    """Normal-incidence single-layer reflectance from complex Fresnel amplitudes.

    Assumes real, lossless refractive indices and a coherent plane wave.
    """
    if wavelength_nm <= 0 or thickness_nm < 0:
        raise ValueError("wavelength must be positive and thickness nonnegative")
    if min(n_film, n_incident, n_substrate) <= 0:
        raise ValueError("refractive indices must be positive")
    r01 = (n_incident - n_film) / (n_incident + n_film)
    r12 = (n_film - n_substrate) / (n_film + n_substrate)
    phase = 4.0 * math.pi * n_film * thickness_nm / wavelength_nm
    phase_factor = cmath.exp(1j * phase)
    amplitude = (r01 + r12 * phase_factor) / (1.0 + r01 * r12 * phase_factor)
    return abs(amplitude) ** 2


def write_csvs(output_dir: Path, temperature_k: float, work_function_ev: float) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    with (output_dir / "blackbody_spectra.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["frequency_hz", "planck_u_nu_J_m-3_Hz-1",
                         "rayleigh_jeans_u_nu_J_m-3_Hz-1", "temperature_K"])
        for exponent in range(10, 16):
            for multiplier in (1, 2, 5):
                nu = multiplier * 10.0**exponent
                writer.writerow([f"{nu:.9e}", f"{planck_u_nu(nu, temperature_k):.12e}",
                                 f"{rayleigh_jeans_u_nu(nu, temperature_k):.12e}",
                                 f"{temperature_k:.6g}"])

    with (output_dir / "photoelectric_stopping.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["wavelength_nm", "photon_energy_eV", "stopping_voltage_V",
                         "work_function_eV"])
        for wavelength in range(200, 801, 10):
            energy = H * C / (wavelength * 1e-9) / E_CHARGE
            writer.writerow([wavelength, f"{energy:.9f}",
                             f"{photoelectric_stopping_voltage(wavelength, work_function_ev):.9f}",
                             f"{work_function_ev:.6g}"])

    with (output_dir / "soap_film_reflectance.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["wavelength_nm", "thickness_nm", "n_film", "reflectance"])
        for thickness in (50, 100, 150, 200, 250, 300, 400, 500):
            for wavelength in range(380, 781, 5):
                reflectance = thin_film_reflectance(wavelength, thickness)
                writer.writerow([wavelength, thickness, 1.33, f"{reflectance:.12f}"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/dynamo_to_light"))
    parser.add_argument("--temperature", type=float, default=3000.0)
    parser.add_argument("--work-function", type=float, default=2.2)
    args = parser.parse_args()
    write_csvs(args.output, args.temperature, args.work_function)
    print(f"Wrote reproducible CSV tables to {args.output}")


if __name__ == "__main__":
    main()
