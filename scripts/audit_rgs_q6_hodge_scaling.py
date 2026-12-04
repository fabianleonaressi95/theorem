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




def _sym(A):
    A = np.asarray(A, dtype=float)
    return 0.5 * (A + A.T)


def _invsqrt_spd(G, floor=1e-12):
    values, vectors = np.linalg.eigh(_sym(G))
    if values.min() <= floor:
        raise ValueError(f"non-positive metric Gram: {values.min()}")
    return (vectors / np.sqrt(values)[None, :]) @ vectors.T

def whitened_hodge_blocks(Y6, M0, M1, M2, d0, d1, prolongation_scale=1.0):
    """Assemble A/B Hodge blocks and whiten them after a global Y rescaling.

    This is the covariance control for P1 -> c P1. Every occurrence of Y,
    including the metric Gram and both Hodge forms, is rescaled consistently.
    """
    from scipy.sparse.linalg import splu

    scale = float(prolongation_scale)
    if not np.isfinite(scale) or scale == 0.0:
        raise ValueError("prolongation_scale must be finite and nonzero")
    Y = scale * np.asarray(Y6, dtype=float)
    if Y.ndim != 2 or Y.shape[1] != 6:
        raise ValueError("Y6 must have six columns (A and B triplets)")
    M0Y = M1 @ Y
    gram = _sym(Y.T @ M0Y)
    rhs = np.asarray(d0.T @ M0Y)
    exact_coeff = splu(M0.tocsc()).solve(rhs)
    H_exact = _sym(rhs.T @ exact_coeff)
    curl = d1 @ Y
    H_coexact = _sym(curl.T @ (M2 @ curl))
    H_total = _sym(H_exact + H_coexact)

    blocks = {}
    for name, sl in (("A", slice(0, 3)), ("B", slice(3, 6))):
        Gs = gram[sl, sl]
        W = _invsqrt_spd(Gs)
        blocks[name] = {
            "gram": Gs,
            "exact": _sym(W @ H_exact[sl, sl] @ W),
            "coexact": _sym(W @ H_coexact[sl, sl] @ W),
            "total": _sym(W @ H_total[sl, sl] @ W),
            "whitener": W,
        }
    WA, WB = blocks["A"]["whitener"], blocks["B"]["whitener"]
    metric_cross = WA @ gram[:3, 3:] @ WB
    hodge_cross = WA @ H_total[:3, 3:] @ WB
    relative = float(np.linalg.norm(hodge_cross, "fro") /
        max(np.sqrt(np.linalg.norm(blocks["A"]["total"], "fro")**2 +
                    np.linalg.norm(blocks["B"]["total"], "fro")**2), 1e-30))
    return {
        "blocks": blocks,
        "metric_cross": metric_cross,
        "hodge_cross": hodge_cross,
        "relative_hodge_cross": relative,
        "raw_gram": gram,
        "raw_exact": H_exact,
        "raw_coexact": H_coexact,
        "raw_total": H_total,
    }


def audit_global_prolongation_scale_covariance(Y6, M0, M1, M2, d0, d1,
                                                scales=(1.0, 0.25, 4.0)):
    """Verify whitening invariance under P1 -> c P1 at fixed mesh level."""
    scales = tuple(float(c) for c in scales)
    if not scales or any(not np.isfinite(c) or c == 0.0 for c in scales):
        raise ValueError("scales must be finite and nonzero")
    reference = whitened_hodge_blocks(Y6, M0, M1, M2, d0, d1, scales[0])
    rows = []
    for c in scales:
        current = whitened_hodge_blocks(Y6, M0, M1, M2, d0, d1, c)
        errors = {}
        for sector in ("A", "B"):
            for component in ("exact", "coexact", "total"):
                errors[f"{sector}_{component}"] = float(np.linalg.norm(
                    current["blocks"][sector][component] -
                    reference["blocks"][sector][component], "fro"))
        errors["metric_cross"] = float(np.linalg.norm(
            current["metric_cross"] - reference["metric_cross"], "fro"))
        errors["hodge_cross"] = float(np.linalg.norm(
            current["hodge_cross"] - reference["hodge_cross"], "fro"))
        errors["relative_hodge_cross"] = abs(
            current["relative_hodge_cross"] - reference["relative_hodge_cross"])
        rows.append({
            "scale": c,
            "raw_gram_scale_ratio": float(
                np.linalg.norm(current["raw_gram"], "fro") /
                np.linalg.norm(reference["raw_gram"], "fro")),
            "raw_exact_scale_ratio": float(
                np.linalg.norm(current["raw_exact"], "fro") /
                max(np.linalg.norm(reference["raw_exact"], "fro"), 1e-30)),
            "raw_coexact_scale_ratio": float(
                np.linalg.norm(current["raw_coexact"], "fro") /
                max(np.linalg.norm(reference["raw_coexact"], "fro"), 1e-30)),
            "whitened_invariance_errors": errors,
        })
    return {
        "status": "GLOBAL_PROLONGATION_SCALE_COVARIANCE_TEST",
        "scales": list(scales),
        "rows": rows,
        "interpretation": (
            "For a fixed mesh and consistent scaling of Y=cP1Y0, Gram and raw "
            "quadratic Hodge forms scale as c^2; sector whitening cancels c. "
            "This does not compare different mesh levels, where P1's geometric "
            "image and FEEC operators also change."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="axis-transport JSON report")
    parser.add_argument("--output", required=True, help="scaling JSON output")
    args = parser.parse_args()
    source = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = audit_hodge_scaling(source)
    Path(args.output).write_text(json.dumps(result, indent=2, allow_nan=False)+"\n",
                                 encoding="utf-8")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
