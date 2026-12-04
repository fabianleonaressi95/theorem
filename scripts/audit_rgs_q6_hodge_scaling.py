"""Empirical exact/coexact FEEC scaling diagnostics for the archived RGS triplets.

Consumes the hash-identified finite-level report; it does not rerun archive assembly
or claim an asymptotic continuum exponent.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np


def _fit_power(n, values):
    n = np.asarray(n, dtype=float)
    values = np.asarray(values, dtype=float)
    if np.any(n <= 0) or np.any(values <= 0):
        raise ValueError("power-law diagnostics require positive n and values")
    slope, intercept = np.polyfit(np.log(n), np.log(values), 1)
    predicted = np.exp(intercept) * n ** slope
    return {
        "empirical_log_log_slope": float(slope),
        "log_fit_relative_rms_residual": float(
            np.sqrt(np.mean(((predicted-values)/values)**2))),
    }


def _sector_scaling(levels, sector):
    n = [int(row["n"]) for row in levels]
    output = {}
    for component in ("exact", "coexact", "total"):
        spectra = np.asarray([row[sector][component] for row in levels], dtype=float)
        if spectra.shape != (len(levels), 3) or np.any(spectra <= 0):
            raise ValueError(f"invalid {sector}/{component} spectrum")
        norms = np.linalg.norm(spectra, axis=1)
        traces = np.sum(spectra, axis=1)
        modes = []
        for j in range(3):
            fit = _fit_power(n, spectra[:, j])
            modes.append({
                "mode": j,
                "values": spectra[:, j].tolist(),
                **fit,
                "normalized_by_n_squared": (spectra[:, j] / np.asarray(n)**2).tolist(),
            })
        output[component] = {
            "eigenvalue_modes": modes,
            "frobenius_spectral_norm": norms.tolist(),
            "frobenius_norm_scaling": _fit_power(n, norms),
            "trace": traces.tolist(),
            "trace_scaling": _fit_power(n, traces),
            "max_min_ratio_over_levels": float(np.max(norms)/np.min(norms)),
        }
    return output


def audit_hodge_scaling(report):
    levels = report["levels"]
    if len(levels) < 2:
        raise ValueError("at least two refinement levels are required")
    n = [int(row["n"]) for row in levels]
    coupling = np.asarray([row["hodge_cross"] for row in levels], dtype=float)
    relative = np.asarray([row["relative_hodge_cross"] for row in levels], dtype=float)
    metric = np.asarray([row["metric_cross"] for row in levels], dtype=float)
    result = {
        "status": "FINITE_LEVEL_EMPIRICAL_SCALING_ONLY",
        "source_report": "RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json",
        "levels": n,
        "sectors": {
            "A": _sector_scaling(levels, "A"),
            "B": _sector_scaling(levels, "B"),
        },
        "coupling": {
            "whitened_hodge_cross_frobenius": coupling.tolist(),
            "whitened_hodge_cross_scaling": _fit_power(n, coupling),
            "relative_hodge_coupling": relative.tolist(),
            "relative_hodge_coupling_scaling": _fit_power(n, relative),
            "whitened_metric_cross_frobenius": metric.tolist(),
            "metric_cross_range": [float(np.min(metric)), float(np.max(metric))],
        },
        "interpretation_limits": [
            "Log-log slopes are descriptive fits over the sampled finite levels only.",
            "No asymptotic exponent, continuum convergence, or physical scaling law is established.",
            "Exact and coexact spectra are compared only after the whitening convention of the source report.",
            "The coexact invariance observed here is conditional on this prolongation and assembly.",
        ],
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="axis-transport JSON report")
    parser.add_argument("--output", required=True, help="scaling JSON output")
    args = parser.parse_args()
    source = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = audit_hodge_scaling(source)
    Path(args.output).write_text(json.dumps(result, indent=2, allow_nan=False)+"\\n",
                                 encoding="utf-8")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
