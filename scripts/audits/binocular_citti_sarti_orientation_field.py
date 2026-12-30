#!/usr/bin/env python3
"""Field-level binocular orientation audit for a finite retinal patch.

This extends the single-segment comparison to smooth local orientation fields.
It is a finite-sample geometric benchmark, not a cortical dynamics or
psychophysical model.
"""
from __future__ import annotations

import json
import math
import numpy as np

from scripts.audits.binocular_citti_sarti_integrated_benchmark import (
    compare_tangent_identifications,
    disparity_at,
    wrap_angle,
)
from scripts.audits.binocular_citti_sarti_panum_gate import panum_gate


METHODS = ("levi_civita", "direct_projection", "gnomonic_chart")


def tangent_field(x, y, kind):
    """Return a smooth scene tangent field on the sampled patch."""
    if kind == "constant":
        return np.array([1.0, 0.0, 0.0])
    if kind == "radial":
        return np.array([x, y, 0.0]) + np.array([1e-3, 0.0, 0.0])
    if kind == "swirl":
        return np.array([-y, x, 0.0]) + np.array([1e-3, 0.0, 0.0])
    raise ValueError(f"unknown field: {kind}")


def field_audit(kind, left, right, fixation, covariance, sigma_orientation,
                xs, ys, depth):
    samples = []
    accum = {method: {"orientation": 0.0, "combined": 0.0}
             for method in METHODS}
    weight_sum = 0.0
    eye_swap = {method: 0.0 for method in METHODS}
    for x in xs:
        for y in ys:
            point = np.array([x, y, depth], dtype=float)
            tangent = tangent_field(float(x), float(y), kind)
            forward = compare_tangent_identifications(
                point, tangent, left, right, fixation
            )
            reverse = compare_tangent_identifications(
                point, tangent, right, left, fixation
            )
            disparity = disparity_at(point, left, right, fixation)
            panum = float(panum_gate(disparity, covariance))
            # Smooth central weighting avoids treating patch-edge samples as
            # equally representative while retaining a deterministic audit.
            weight = math.exp(-0.5 * ((x / 0.035)**2 + (y / 0.035)**2))
            weight_sum += weight
            method_values = {}
            for method in METHODS:
                rf = forward[method + "_residual_rad"]
                rr = reverse[method + "_residual_rad"]
                gf = math.exp(-0.5 * (rf / sigma_orientation)**2)
                gr = math.exp(-0.5 * (rr / sigma_orientation)**2)
                orientation_gate = math.sqrt(gf * gr)
                combined_gate = panum * orientation_gate
                accum[method]["orientation"] += weight * orientation_gate
                accum[method]["combined"] += weight * combined_gate
                # Directly audit the symmetrized score under eye exchange.
                eye_swap[method] = max(
                    eye_swap[method],
                    abs(combined_gate - panum * math.sqrt(gr * gf))
                )
                method_values[method] = {
                    "forward_residual_rad": rf,
                    "reverse_residual_rad": rr,
                    "orientation_gate": orientation_gate,
                    "panum_gate": panum,
                    "combined_gate": combined_gate,
                }
            samples.append({
                "point_m": point.tolist(),
                "weight": weight,
                "disparity_chart": disparity.tolist(),
                "methods": method_values,
            })
    aggregates = {
        method: {
            "mean_orientation_gate": accum[method]["orientation"] / weight_sum,
            "mean_combined_gate": accum[method]["combined"] / weight_sum,
        }
        for method in METHODS
    }
    return {
        "field": kind,
        "sample_count": len(samples),
        "weighted_mean_gates": aggregates,
        "eye_swap_residual": eye_swap,
        "samples": samples,
    }


def run():
    half_baseline = 0.032
    left = np.array([-half_baseline, 0.0, 0.0])
    right = np.array([half_baseline, 0.0, 0.0])
    fixation = np.array([0.0, 0.0, 1.0])
    sigma_arcmin = 5.0
    sigma_disparity = math.radians(sigma_arcmin / 60.0)
    covariance = np.diag([sigma_disparity**2, sigma_disparity**2])
    sigma_orientation_deg = 3.0
    sigma_orientation = math.radians(sigma_orientation_deg)
    xs = np.linspace(-0.025, 0.025, 5)
    ys = np.linspace(-0.020, 0.020, 5)
    fields = [
        field_audit(kind, left, right, fixation, covariance,
                    sigma_orientation, xs, ys, 0.95)
        for kind in ("constant", "radial", "swirl")
    ]
    swapped_fields = [
        field_audit(kind, right, left, fixation, covariance,
                    sigma_orientation, xs, ys, 0.95)
        for kind in ("constant", "radial", "swirl")
    ]
    swap_aggregate_residuals = {}
    for original, swapped in zip(fields, swapped_fields):
        kind = original["field"]
        swap_aggregate_residuals[kind] = {
            method: abs(
                original["weighted_mean_gates"][method]["mean_combined_gate"]
                - swapped["weighted_mean_gates"][method]["mean_combined_gate"]
            )
            for method in METHODS
        }
    return {
        "epistemic_status": "NUMERIC",
        "model": "finite retinal patch; smooth scene orientation fields; three tangent-plane identifications; Panum and angular gates",
        "geometry": {
            "interocular_baseline_m": 2 * half_baseline,
            "fixation_z_m": 1.0,
            "patch_x_m": [-0.025, 0.025],
            "patch_y_m": [-0.020, 0.020],
            "patch_grid": [len(xs), len(ys)],
            "scene_depth_m": 0.95,
            "panum_sigma_arcmin_illustrative": sigma_arcmin,
            "orientation_sigma_degrees_illustrative": sigma_orientation_deg,
        },
        "fields": fields,
        "eye_swapped_fields": swapped_fields,
        "swap_aggregate_residuals": swap_aggregate_residuals,
        "interpretation": [
            "The field-level scores are spatially weighted finite-sample averages.",
            "Constant, radial, and swirl are controlled analytic tangent fields, not measured cortical orientation maps.",
            "The angular widths are illustrative and not psychophysically calibrated.",
            "This is not a full Citti-Sarti cortical PDE, neural dynamics, or a continuum theorem."
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
