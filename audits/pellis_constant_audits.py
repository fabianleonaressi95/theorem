#!/usr/bin/env python3
"""Reproducible mathematical audits of Pellis GSR and Unity Formulas.

Audit schema version: 1.0

No third-party dependencies. This script checks consequences of explicitly
stated definitions and assumptions; it does not validate the physical models.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass
from typing import Iterable, Sequence

PHI = (1.0 + math.sqrt(5.0)) / 2.0
ALPHA_INV_TARGET = 137.035999084
ALPHA_GSR_SERIES = 137.035999164  # Pellis 2023 Eq. (1), quoted target value

# CODATA-2018-era inputs quoted/used by Pellis (G uncertainty as stated there).
CODATA = {
    "alpha": 0.0072973525693,
    "G_m3_kg_s2": 6.67430e-11,
    "G_relative_standard_uncertainty": 2.2e-5,
    "electron_mass_kg": 9.1093837015e-31,
    "hbar_J_s": 1.054571817e-34,
    "c_m_s": 299792458.0,
    "Avogadro_constant_mol_inv": 6.02214076e23,
}


def normalized_expectation(eigenvalues: Sequence[float],
                           probabilities: Sequence[float]) -> float:
    """Expectation of a diagonal self-adjoint operator in a normalized state."""
    if len(eigenvalues) == 0 or len(eigenvalues) != len(probabilities):
        raise ValueError("eigenvalues and probabilities must have equal nonzero length")
    if any(not math.isfinite(x) for x in eigenvalues):
        raise ValueError("eigenvalues must be finite")
    if any((not math.isfinite(p)) or p < 0.0 for p in probabilities):
        raise ValueError("probabilities must be finite and nonnegative")
    total = math.fsum(probabilities)
    if not math.isclose(total, 1.0, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError(f"state is not normalized: sum(p)={total:.17g}")
    return math.fsum(p * lam for p, lam in zip(probabilities, eigenvalues))


def gsr_spectrum(n_modes: int, index_start: int = 0,
                 spectral_scale: float = 1.0) -> list[float]:
    """Declared GSR test spectrum: scale * phi^(-n), n=index_start,..."""
    if n_modes < 1 or index_start < 0 or spectral_scale <= 0:
        raise ValueError("n_modes>=1, index_start>=0 and spectral_scale>0 required")
    return [spectral_scale * PHI ** (-n)
            for n in range(index_start, index_start + n_modes)]


def audit_gsr(n_modes: int = 32, index_start: int = 0) -> dict:
    eigenvalues = gsr_spectrum(n_modes, index_start)
    probabilities = [1.0 / n_modes] * n_modes
    mean = normalized_expectation(eigenvalues, probabilities)
    spectral_min, spectral_max = min(eigenvalues), max(eigenvalues)
    target = ALPHA_GSR_SERIES
    required_scale = target / spectral_max
    return {
        "source": "Pellis (2025), §§10-11, equations (112)-(131)",
        "assumption_tested": "normalized state; diagonal eigenvalues phi^(-n); no extra prefactor",
        "phi": PHI,
        "index_start": index_start,
        "n_modes": n_modes,
        "spectrum_min": spectral_min,
        "spectrum_max": spectral_max,
        "uniform_state_expectation": mean,
        "convex_hull_bound": [spectral_min, spectral_max],
        "target_alpha_inverse_pellis_eq1": target,
        "target_attainable_without_extra_scale": spectral_min <= target <= spectral_max,
        "minimum_global_spectral_scale_needed": required_scale,
        "normalized_expectation_rule": "a normalized expectation is a convex combination of eigenvalues",
        "negative_or_unbounded_coefficients": "not probabilities of a normalized Hilbert-space state",
        "interpretation": (
            "Conditional obstruction: under the declared spectrum and normalized-state "
            "assumption, the expectation lies in the spectral convex hull. An independently "
            "derived prefactor or a different operator spectrum would change this test."
        ),
    }


def audit_unity() -> dict:
    alpha = CODATA["alpha"]
    G = CODATA["G_m3_kg_s2"]
    me = CODATA["electron_mass_kg"]
    hbar = CODATA["hbar_J_s"]
    c = CODATA["c_m_s"]
    NA = CODATA["Avogadro_constant_mol_inv"]
    e = math.e

    # Definitions used in the paper: alpha_G = G m_e^2/(hbar c),
    # l_Pl = sqrt(hbar G/c^3), and a_0 = hbar/(alpha m_e c).
    alpha_G = G * me**2 / (hbar * c)
    l_planck = math.sqrt(hbar * G / c**3)
    bohr_radius = hbar / (alpha * me * c)

    # Eq. (43) is an identity after these definitions are substituted.
    rhs_eq43 = alpha * math.sqrt(alpha_G) * bohr_radius
    eq43_ratio = l_planck / rhs_eq43

    # The extra geometric premise: exactly N_A cells of spacing 2 e l_Pl
    # fit along a_0. This is an assumption, not a consequence of Eq. (43).
    n_cells_from_geometry = bohr_radius / (2.0 * e * l_planck)
    eq44_lhs_measured_NA = 4.0 * e**2 * alpha**2 * alpha_G * NA**2
    eq44_lhs_geometric_N = (
        4.0 * e**2 * alpha**2 * alpha_G * n_cells_from_geometry**2
    )
    relative_cell_count_difference = n_cells_from_geometry / NA - 1.0
    relative_sigma_ncells_from_G = (
        0.5 * CODATA["G_relative_standard_uncertainty"]
    )
    discrepancy_sigma = (
        abs(relative_cell_count_difference) / relative_sigma_ncells_from_G
    )

    return {
        "source": "Pellis (2023), §7, equations (43)-(46), (120)-(121)",
        "inputs": CODATA,
        "alpha_G_electron": alpha_G,
        "planck_length_m": l_planck,
        "bohr_radius_m_from_definitions": bohr_radius,
        "eq43_ratio_lPl_over_alpha_sqrt_alphaG_a0": eq43_ratio,
        "eq43_status": "algebraic identity under the definitions above",
        "geometric_cell_spacing_m": 2.0 * e * l_planck,
        "N_cells_from_a0_over_2e_lPl": n_cells_from_geometry,
        "measured_exact_Avogadro_constant": NA,
        "relative_difference_Ncells_vs_NA": relative_cell_count_difference,
        "G_only_relative_standard_uncertainty_in_Ncells": relative_sigma_ncells_from_G,
        "difference_in_G_only_standard_uncertainties": discrepancy_sigma,
        "eq44_lhs_using_measured_NA": eq44_lhs_measured_NA,
        "eq44_residual_using_measured_NA": eq44_lhs_measured_NA - 1.0,
        "eq44_lhs_using_geometrically_defined_Ncells": eq44_lhs_geometric_N,
        "eq44_residual_using_geometric_Ncells": eq44_lhs_geometric_N - 1.0,
        "dependency_classification": {
            "eq43": "identity after substituting definitions of alpha_G, l_Pl and a_0",
            "N_A_cell_count": "additional micro-lattice postulate N_cells = a_0/(2 e l_Pl)",
            "eq44": "algebraic consequence of Eq. (43) plus the cell-count postulate",
            "independent_prediction": (
                "not established unless the cell spacing/count is derived independently "
                "and the measured N_A comparison is made without using N_A as an input"
            ),
        },
        "caveat": (
            "The sigma comparison includes only the quoted uncertainty of G; it is a "
            "diagnostic, not a complete correlated CODATA uncertainty propagation."
        ),
    }


def run_audits() -> dict:
    return {
        "GSR": audit_gsr(),
        "Unity_Formulas": audit_unity(),
        "status": "DEFINITIONAL_AND_CONDITIONAL_CHECKS_ONLY; NO_PHYSICAL_MODEL_VALIDATION",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument("--gsr-modes", type=int, default=32)
    parser.add_argument("--gsr-index-start", type=int, default=0)
    args = parser.parse_args()
    result = {
        "GSR": audit_gsr(args.gsr_modes, args.gsr_index_start),
        "Unity_Formulas": audit_unity(),
        "status": "DEFINITIONAL_AND_CONDITIONAL_CHECKS_ONLY; NO_PHYSICAL_MODEL_VALIDATION",
    }
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print("Pellis GSR / Unity Formulas audit")
        print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
