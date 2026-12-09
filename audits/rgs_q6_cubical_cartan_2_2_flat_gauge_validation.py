"""Flat-background and finite-gauge validation of the matched Q6 2+2 assembly.

This is a covariance/regression audit of the implemented finite action, not
an independent discrete Stokes theorem.
"""
from __future__ import annotations

import json

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av
from audits import rgs_q6_cubical_cartan_2_2_factorial_ablation as fa


def flat_links():
    return {key: q.I2 for key in q.LINKS}


def finite_gauge():
    return {
        v: q.mm(
            q.boost(v % 3, 0.007 * ((v % 5) + 1)),
            q.rotation((v + 1) % 3, 0.009 * ((v % 7) + 1)),
        )
        for v in range(64)
    }


def _matched(links, edges, key, X, cells):
    return fa.evaluate_configuration(
        links, edges, key, X, cells,
        "aw", "four_face", "cell", "full",
    )


def run_validation():
    basis = q.lorentz_sl2_basis()
    sample = fa.representative_links()
    identity = flat_links()
    flat_residuals = []
    for key, _weight in sample:
        cells = fa.incident_cells(key)
        for X in basis:
            result = _matched(identity, q.EDGE_COFRAMES, key, X, cells)
            flat_residuals.append(result["absolute_residual"])

    gauge = finite_gauge()
    transformed_links = q.gauge_transform_links(q.LINKS, gauge)
    transformed_edges = q.gauge_transform_coframe(q.EDGE_COFRAMES, gauge)
    gauge_pairing_residuals = []
    gauge_target_residuals = []
    gauge_matched_residuals = []
    for key, _weight in sample:
        cells = fa.incident_cells(key)
        source = key[0]
        for X in basis:
            Xp = q.mm(q.mm(gauge[source], X), q.inv(gauge[source]))
            before = _matched(q.LINKS, q.EDGE_COFRAMES, key, X, cells)
            after = _matched(transformed_links, transformed_edges, key, Xp, cells)
            gauge_pairing_residuals.append(abs(before["pairing"] - after["pairing"]))
            gauge_target_residuals.append(abs(
                before["palatini_curvature_sector"]
                - after["palatini_curvature_sector"]))
            gauge_matched_residuals.append(after["absolute_residual"])

    return {
        "flat_background": {
            "cases": len(flat_residuals),
            "max_abs_matched_vs_curvature_sector": max(flat_residuals, default=0.0),
            "mean_abs_matched_vs_curvature_sector": sum(flat_residuals) / max(1, len(flat_residuals)),
        },
        "finite_gauge_transform": {
            "cases": len(gauge_pairing_residuals),
            "max_abs_pairing_scalar_change": max(gauge_pairing_residuals, default=0.0),
            "max_abs_target_scalar_change": max(gauge_target_residuals, default=0.0),
            "max_abs_matched_identity_residual_after_transform": max(gauge_matched_residuals, default=0.0),
        },
        "scope": (
            "24 representative links x 6 generators; ten incident 4-cells "
            "per link; flat identity-link background and one deterministic "
            "finite vertex gauge transform of the configured non-flat background"
        ),
        "interpretation": (
            "Numerical covariance and matched-assembly regression checks for "
            "the implemented 80-term Log action only; not a general theorem."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_validation(), indent=2))
