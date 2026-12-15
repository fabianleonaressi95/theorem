#!/usr/bin/env python3
"""Matched-radius Fibonacci/non-Fibonacci angular-mode audit.

Synthetic calibrated pinhole stereo only. Compares angular orders on identical
shells, across seeds, apertures and baselines. Requires NumPy and SciPy.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.special import jv

F = np.array([0.0, 0.0, 4.0])
RADII = np.arange(1, 14, dtype=float) * 0.1
FIB = np.array([1, 2, 3, 5, 8, 13], dtype=int)
NONFIB = np.array([4, 6, 7, 9, 10, 11, 12], dtype=int)
MODES = np.arange(1, 14, dtype=int)
SEEDS = [20261215, 20261216, 20261217, 20261218, 20261219, 20261220]
APERTURES_DEG = [15.0, 25.0, 35.0]
BASELINES = [0.25, 0.50, 0.75]
N_DIR = 512
K_GRID = np.arange(0.0, 31.0, 3.0)

def unit(x):
    return x / np.linalg.norm(x)

def basis(eye):
    forward = unit(F - eye)
    up0 = np.array([0.0, 1.0, 0.0])
    right = unit(np.cross(forward, up0))
    up = unit(np.cross(right, forward))
    return forward, right, up

def project(points, eye):
    forward, right, up = basis(eye)
    v = points - eye
    depth = v @ forward
    if np.any(depth <= 0):
        raise ValueError("point behind camera")
    # Image-plane projection followed by the same ideal pi retinal rotation
    x = -(v @ right) / depth
    y = -(v @ up) / depth
    return x, y

def sample_directions(seed, aperture_deg, n=N_DIR):
    rng = np.random.default_rng(seed)
    cmin = np.cos(np.deg2rad(aperture_deg))
    cz = rng.uniform(cmin, 1.0, n)
    phi = rng.uniform(0.0, 2.0*np.pi, n)
    sz = np.sqrt(1.0 - cz*cz)
    return np.column_stack((sz*np.cos(phi), sz*np.sin(phi), cz))

def bessel_coefficients(x, y):
    r = np.hypot(x, y)
    theta = np.arctan2(y, x)
    out = np.empty((len(K_GRID), len(MODES)), dtype=np.complex128)
    for ik, kval in enumerate(K_GRID):
        for im, m in enumerate(MODES):
            out[ik, im] = np.mean(jv(int(m), kval*r) * np.exp(-1j*int(m)*theta))
    return out

def main():
    # Per-mode energies are accumulated at every identical physical shell.
    # This avoids assigning different radial distributions to the two classes.
    records = []
    per_mode = {int(m): [] for m in MODES}
    parity_errors = []
    disparity_by_baseline = {str(b): [] for b in BASELINES}

    for seed in SEEDS:
        for aperture in APERTURES_DEG:
            U = sample_directions(seed, aperture)
            for baseline in BASELINES:
                eye_l = np.array([-baseline/2.0, 0.0, 0.0])
                eye_r = np.array([ baseline/2.0, 0.0, 0.0])
                for radius in RADII:
                    P = F + radius*U
                    xl, yl = project(P, eye_l)
                    xr, yr = project(P, eye_r)

                    # Geometric disparity is measured before interpreting spectra.
                    disparity = float(np.sqrt(np.mean((xl-xr)**2 + (yl-yr)**2)))
                    disparity_by_baseline[str(baseline)].append(disparity)

                    bl = bessel_coefficients(xl, yl)
                    br = bessel_coefficients(xr, yr)
                    cross = bl * np.conjugate(br)
                    energies = np.sum(np.abs(cross)**2, axis=0)
                    phases = np.angle(np.sum(cross, axis=0))

                    # Verify common 180-degree retinal inversion: each coefficient
                    # changes by (-1)^m; the two-channel cross-spectrum is invariant.
                    xlt, ylt = -xl, -yl
                    blt = bessel_coefficients(xlt, ylt)
                    parity = np.array([(-1.0)**int(m) for m in MODES])
                    parity_errors.append(float(np.max(np.abs(blt - bl*parity[None, :]))))
                    cross_err = float(np.max(np.abs((blt*np.conjugate(br)) - cross*parity[None, :])))
                    # For a one-eye transform, parity changes; for both eyes it cancels.
                    # Explicitly test the two-eye common inversion below.
                    brt = bessel_coefficients(-xr, -yr)
                    common_err = float(np.max(np.abs(blt*np.conjugate(brt)-cross)))
                    if common_err > 1e-10:
                        raise AssertionError("common retinal inversion changed cross-spectrum")

                    for i, m in enumerate(MODES):
                        per_mode[int(m)].append(float(energies[i]))
                    records.append({
                        "seed": seed, "aperture_deg": aperture,
                        "baseline": baseline, "shell_radius": float(radius),
                        "geometric_disparity_rms": disparity,
                        "mode_energy": {str(int(m)): float(energies[i]) for i,m in enumerate(MODES)},
                        "cross_spectral_phase_rad": {str(int(m)): float(phases[i]) for i,m in enumerate(MODES)},
                        "common_retinal_inversion_cross_spectrum_error": common_err
                    })

    mode_means = {m: float(np.mean(v)) for m,v in per_mode.items()}
    fib_vals = np.array([mode_means[int(m)] for m in FIB])
    non_vals = np.array([mode_means[int(m)] for m in NONFIB])
    fib_mean = float(np.mean(fib_vals))
    non_mean = float(np.mean(non_vals))
    diff = fib_mean - non_mean
    ratio = fib_mean/non_mean if non_mean else None

    # Permutation reference: randomly assign 6 of the 13 observed mode means
    # to a pseudo-F group, preserving group cardinalities. This is descriptive
    # randomization inference over mode labels, not a population p-value.
    rng = np.random.default_rng(20261221)
    null = np.empty(20000, dtype=float)
    values = np.array([mode_means[int(m)] for m in MODES])
    for i in range(len(null)):
        chosen = rng.choice(len(values), size=len(FIB), replace=False)
        mask = np.ones(len(values), dtype=bool)
        mask[chosen] = False
        null[i] = np.mean(values[chosen]) - np.mean(values[mask])
    perm_tail = float((1 + np.sum(np.abs(null) >= abs(diff))) / (len(null) + 1))

    # Angular harmonic energy has a strong intrinsic order dependence. A raw
    # F-vs-N comparison is therefore confounded by the different m distributions.
    # Remove a preregistered linear trend in log10(mean energy) versus m, then
    # compare the mean residuals. This is exploratory with only 13 mode orders.
    log_values = np.log10(np.maximum(values, np.finfo(float).tiny))
    trend = np.polyval(np.polyfit(MODES.astype(float), log_values, 1), MODES)
    residuals = log_values - trend
    residual_map = {int(m): float(residuals[i]) for i,m in enumerate(MODES)}
    residual_diff = float(np.mean([residual_map[int(m)] for m in FIB]) -
                          np.mean([residual_map[int(m)] for m in NONFIB]))
    residual_null = np.empty(20000, dtype=float)
    for i in range(len(residual_null)):
        chosen = rng.choice(len(residuals), size=len(FIB), replace=False)
        mask = np.ones(len(residuals), dtype=bool)
        mask[chosen] = False
        residual_null[i] = np.mean(residuals[chosen]) - np.mean(residuals[mask])
    residual_perm_tail = float((1 + np.sum(np.abs(residual_null) >= abs(residual_diff))) /
                               (len(residual_null) + 1))

    # Bootstrap across seeds: recompute paired F-N contrast after averaging
    # over apertures, baselines and shells within each seed and mode.
    seed_mode = {seed: {int(m): [] for m in MODES} for seed in SEEDS}
    for rec in records:
        seed = rec["seed"]
        for m in MODES:
            seed_mode[seed][int(m)].append(rec["mode_energy"][str(int(m))])
    seed_diffs = []
    for seed in SEEDS:
        fm = np.mean([np.mean(seed_mode[seed][int(m)]) for m in FIB])
        nm = np.mean([np.mean(seed_mode[seed][int(m)]) for m in NONFIB])
        seed_diffs.append(float(fm-nm))
    boot_rng = np.random.default_rng(20261222)
    boot = np.array([np.mean(boot_rng.choice(seed_diffs, size=len(seed_diffs), replace=True))
                     for _ in range(20000)])
    ci = [float(x) for x in np.quantile(boot, [0.025, 0.975])]

    result = {
      "metadata": {
        "model": "synthetic calibrated pinhole binocular projection; not physiological",
        "fixation": F.tolist(), "shell_radii": RADII.tolist(),
        "angular_orders_Fibonacci": FIB.tolist(), "angular_orders_non_Fibonacci": NONFIB.tolist(),
        "seeds": SEEDS, "apertures_deg": APERTURES_DEG, "baselines": BASELINES,
        "directions_per_shell": N_DIR, "radial_frequency_grid": K_GRID.tolist(),
        "same_shells_for_both_mode_groups": True,
        "same_direction_sample_for_both_eyes_and_all_shells_within_each_seed_aperture": True,
        "retinal_convention": "both image planes rotated by pi; common inversion",
        "disparity_control": "geometric RMS image-plane disparity reported separately by baseline",
        "limitations": [
          "synthetic point-cloud stimulus, no measured retinal images or neural response",
          "mode groups are a proposed coding contrast, not an established visual-system code",
          "permutation reference exchanges mode labels and is not a population-level inferential test"
        ]
      },
      "summary": {
        "mean_mode_energy_Fibonacci": fib_mean,
        "mean_mode_energy_non_Fibonacci": non_mean,
        "difference_F_minus_nonF": diff,
        "ratio_F_over_nonF": ratio,
        "mode_means": {str(k): v for k,v in mode_means.items()},
        "seed_level_paired_differences": seed_diffs,
        "seed_bootstrap_95pct_interval_for_difference": ci,
        "mode_label_permutation_two_sided_tail_fraction_raw": perm_tail,
        "log_energy_linear_order_trend_coefficients": [float(x) for x in np.polyfit(MODES.astype(float), log_values, 1)],
        "log_energy_residual_by_mode_after_linear_order_detrend": {str(k): v for k,v in residual_map.items()},
        "F_minus_nonF_mean_detrended_log_energy": residual_diff,
        "detrended_mode_label_permutation_two_sided_tail_fraction": residual_perm_tail,
        "permutation_draws": len(null),
        "mean_geometric_disparity_by_baseline": {
          b: float(np.mean(v)) for b,v in disparity_by_baseline.items()
        },
        "min_max_geometric_disparity_by_baseline": {
          b: [float(np.min(v)), float(np.max(v))] for b,v in disparity_by_baseline.items()
        }
      },
      "checks": {
        "max_single_eye_retinal_parity_error": max(parity_errors),
        "max_common_inversion_cross_spectrum_error": max(
          r["common_retinal_inversion_cross_spectrum_error"] for r in records
        ),
        "retinal_parity_identity": "b_m(-x,-y)=(-1)^m b_m(x,y)",
        "common_two_eye_cross_spectrum_identity": "((-1)^m b_L) conjugate(((-1)^m b_R)) = b_L conjugate(b_R)",
        "passed": max(parity_errors) < 1e-10 and max(
          r["common_retinal_inversion_cross_spectrum_error"] for r in records
        ) < 1e-10
      },
      "verdict": {
        "matched_radius_mode_comparison": "NUMERIC synthetic comparison",
        "Fibonacci_spectral_preference": "NOT ESTABLISHED; raw energy is strongly order-dependent and the exploratory linear log-energy detrend must be interpreted cautiously",
        "physiological_validation": "OPEN",
        "canonical_Q6_spectral_quantizer": "OPEN"
      },
      "records": records
    }
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_MATCHED_RADIUS_FIBONACCI_MODES.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k:v for k,v in result.items() if k != "records"}, indent=2))
    print(f"records={len(records)}; output={out}")

if __name__ == "__main__":
    main()
