#!/usr/bin/env python3
"""Finite-level scaling diagnostics for the archived RGS-Q6 defect channels.

This is descriptive regression only. It does not infer a continuum limit.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Iterable


def ols(x: Iterable[float], y: Iterable[float]) -> dict[str, float]:
    x = [float(v) for v in x]
    y = [float(v) for v in y]
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("OLS requires matching arrays with at least three points")
    xm = sum(x) / len(x)
    ym = sum(y) / len(y)
    sxx = sum((v - xm) ** 2 for v in x)
    if sxx == 0:
        raise ValueError("regression abscissae must not be constant")
    slope = sum((a - xm) * (b - ym) for a, b in zip(x, y)) / sxx
    intercept = ym - slope * xm
    residuals = [b - (intercept + slope * a) for a, b in zip(x, y)]
    sse = sum(v * v for v in residuals)
    sst = sum((v - ym) ** 2 for v in y)
    return {
        "slope": slope,
        "intercept": intercept,
        "r_squared": 1.0 - sse / sst if sst else 1.0,
        "sse": sse,
    }


def analyze(source: dict) -> dict:
    levels = sorted(
        (row for row in source["levels"] if int(row["n"]) >= 2),
        key=lambda row: int(row["n"]),
    )
    ns = [int(row["n"]) for row in levels]
    if ns != list(range(2, 9)):
        raise ValueError(f"expected exactly refinement levels 2..8, got {ns}")

    channels = []
    for j in range(3):
        values = [float(row["cross_singular_values_descending"][j]) for row in levels]
        if any(v <= 0 for v in values):
            raise ValueError("power-law diagnostics require positive singular values")
        linear = ols(ns, values)
        log_fit = ols([math.log(n) for n in ns], [math.log(v) for v in values])
        windows = []
        for start in range(2, 6):
            pairs = [(n, v) for n, v in zip(ns, values) if n >= start]
            fit = ols([math.log(n) for n, _ in pairs], [math.log(v) for _, v in pairs])
            windows.append({
                "n_min": start,
                "n_max": 8,
                "power_exponent": fit["slope"],
                "log_space_r_squared": fit["r_squared"],
            })
        channels.append({
            "channel": j + 1,
            "singular_values": values,
            "linear_fit_sigma_vs_n": linear,
            "global_power_fit": {
                "prefactor": math.exp(log_fit["intercept"]),
                "exponent": log_fit["slope"],
                "log_space_r_squared": log_fit["r_squared"],
            },
            "window_power_exponents": windows,
            "sigma_over_n": [v / n for n, v in zip(ns, values)],
            "sigma_over_n_increase_factor_n2_to_n8": (values[-1] / 8) / (values[0] / 2),
        })

    coupling = [float(row["relative_cross_coupling"]) for row in levels]
    coupling_fit = ols(ns, coupling)
    transport = [
        {
            "from_n": int(row["from_n"]),
            "to_n": int(row["to_n"]),
            "minimum_mean_channel_overlap": float(row["minimum_mean_channel_overlap"]),
        }
        for row in source["adjacent_level_transport"]
    ]
    return {
        "title": "RGS-Q6 finite-level defect-channel scaling diagnostics",
        "date": "2026-12-05",
        "source_report": "reports/RGS_Q6_DEFECT_CROSS_CHANNEL_TRANSPORT_N8_2026-12-05.json",
        "source_archive_sha256": source["archive_sha256"],
        "status": "DESCRIPTIVE_FINITE_LEVEL_REGRESSION; NO_ASYMPTOTIC_OR_CONTINUUM_CLAIM",
        "levels_used": ns,
        "method": {
            "linear": "ordinary least squares sigma_j(n) = a*n + b",
            "power": "ordinary least squares in log coordinates log(sigma_j) = log(A) + p*log(n)",
            "window_sensitivity": "power exponent refit on n_min..8 for n_min=2,3,4,5",
            "r_squared_warning": "R-squared values are descriptive and are not model-selection proof; linear and log-space fits use different response coordinates",
            "coordinates": "uses the fixed sector-whitened A/B coordinates and singular-channel ordering in the source report",
        },
        "channels": channels,
        "relative_coupling": {
            "values": coupling,
            "linear_fit_vs_n": coupling_fit,
            "net_change_n2_to_n8": coupling[-1] - coupling[0],
        },
        "channel_transport": transport,
        "interpretation": [
            "All three singular values increase at every observed level.",
            "Affine fits in sigma versus n have high descriptive R-squared on n=2..8.",
            "Global power exponents are window-sensitive; they decrease materially when early levels are excluded.",
            "sigma_j/n increases throughout the observed window, so the data do not show a plateau in these normalized quantities.",
            "Relative cross-coupling decreases over the observed window, but its finite-level trend is not an asymptotic limit.",
            "Stable adjacent-level channel overlaps support finite-level direction matching, not continuum convergence.",
        ],
        "limitations": [
            "Only seven positive-rank levels are used.",
            "No uncertainty model or independent replicate ensemble is available in this report.",
            "No continuum extrapolation, asymptotic exponent, conserved-mode interpretation, or physical identification is established.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("reports/RGS_Q6_DEFECT_CROSS_CHANNEL_TRANSPORT_N8_2026-12-05.json"))
    parser.add_argument("--output", type=Path, default=Path("reports/RGS_Q6_DEFECT_SCALING_N2_N8_2026-12-05.json"))
    args = parser.parse_args()
    source = json.loads(args.input.read_text(encoding="utf-8"))
    result = analyze(source)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
