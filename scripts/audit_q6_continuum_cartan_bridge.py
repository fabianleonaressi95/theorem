"""Reproducible audit for the non-periodic Q6 continuum / Cartan bridge."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Running ``python scripts/<name>.py`` puts scripts/, not the repository
# root, on sys.path. Add the checkout root so ``src`` imports are stable in CI.
_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import numpy as np

from src.q6_continuum_limit import (
    cell_counts, cube_bianchi_residuals, curvature_shadow,
    holonomy_expansion_check, make_links, smooth_so2_connection,
    smooth_so3_connection, covariant_laplacian_spectrum,
)
from src.q6_discrete_cartan import cartan_bianchi_identities_report


def build_report():
    q6_counts = cell_counts(6, 1)
    q6_links = make_links(6, 1, smooth_so3_connection(), n_sub=12)
    q6_bianchi = cube_bianchi_residuals(6, 1, links=q6_links)

    expansion = holonomy_expansion_check(
        3, [3, 5, 8], smooth_so2_connection(), n_squares=16, n_sub=48
    )
    shadow_rows = []
    for n in (2, 3, 4):
        links = make_links(3, n, smooth_so2_connection(), n_sub=16)
        shadow_rows.append({
            "n": n,
            **curvature_shadow(3, n, links, max_cubes=128),
        })

    theta = np.array([0.3, -0.2])
    spectrum = {
        str(n): covariant_laplacian_spectrum(2, n, theta, n_eig=8)
        for n in (4, 6, 8)
    }
    cartan = cartan_bianchi_identities_report()

    return {
        "schema": "Q6_CONTINUUM_CARTAN_AUDIT_V1",
        "epistemic_status": {
            "q6_cell_counts": "EXACT_COMBINATORIAL",
            "cube_groupoid_bianchi": "NUMERICALLY_VERIFIED_LATTICE_IDENTITY",
            "face_holonomy_expansion": "NUMERIC",
            "curvature_shadow_decay": "NUMERIC",
            "dirichlet_covariant_spectrum": "NUMERIC",
            "cartan_se3_cube_identity": "NUMERIC_LATTICE_CARTAN_STRUCTURE",
            "continuum_analytic_convergence": "OPEN",
            "separated_differential_cartan_bianchi": "OPEN",
            "spacetime_or_physiological_identification": "OPEN",
        },
        "q6_unit_cube_counts": q6_counts,
        "q6_so3_bianchi": {
            "n_cubes": len(q6_bianchi),
            "max_residual": max(q6_bianchi, default=0.0),
            "all_below_1e-10": all(x < 1e-10 for x in q6_bianchi),
        },
        "holonomy_expansion": expansion,
        "curvature_shadow": shadow_rows,
        "dirichlet_covariant_spectrum": spectrum,
        "discrete_cartan": cartan,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build_report()
    payload = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)


if __name__ == "__main__":
    main()
