"""Finite radial-shell and angular-isotropy preflight for the T163 Q6 carrier.

This audit reuses T163/T169 coordinates. It tests low-order angular isotropy
and radial-shell structure only; it does not define a continuum areal radius,
surface area, spherical symmetry at all orders, or a Schwarzschild solution.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

try:\n    from scripts.audit_q6_lorentzian_sl2c_cartan import build_lorentzian_links\nexcept ModuleNotFoundError:  # direct execution: add repository root to import path\n    import sys\n    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))\n    from scripts.audit_q6_lorentzian_sl2c_cartan import build_lorentzian_links\n

def radial_shell_isotropy_audit():
    geometry = build_lorentzian_links()
    spatial = np.asarray(geometry["coordinates"], dtype=float)[:, 1:]
    if spatial.shape != (64, 3):
        raise AssertionError(f"expected (64,3) spatial coordinates, got {spatial.shape}")

    radii = np.linalg.norm(spatial, axis=1)
    if np.any(radii <= 1e-14):
        raise AssertionError("radial direction undefined at a projected vertex")
    directions = spatial / radii[:, None]

    # Group radii at a declared numerical tolerance, retaining exact counts.
    rounded = np.round(radii, 12)
    shell_radii, shell_counts = np.unique(rounded, return_counts=True)

    second = np.einsum("ni,nj->ij", directions, directions) / len(directions)
    fourth = np.einsum(
        "ni,nj,nk,nl->ijkl", directions, directions, directions, directions
    ) / len(directions)
    identity = np.eye(3)
    fourth_isotropic = (
        np.einsum("ij,kl->ijkl", identity, identity)
        + np.einsum("ik,jl->ijkl", identity, identity)
        + np.einsum("il,jk->ijkl", identity, identity)
    ) / 15.0

    # q and q xor 63 are antipodes in the centered Q6 cube.
    antipodal_residual = float(np.max(np.abs(spatial + spatial[np.arange(64) ^ 63])))
    second_moment_residual = float(np.linalg.norm(second - identity / 3.0))
    fourth_moment_residual = float(np.linalg.norm(fourth - fourth_isotropic))
    radial_second_moment = float(np.mean(radii**2))
    radial_fourth_moment = float(np.mean(radii**4))

    checks = {
        "64_spatial_points": spatial.shape == (64, 3),
        "four_radial_shells": len(shell_radii) == 4,
        "shell_populations_12_20_20_12": shell_counts.tolist() == [12, 20, 20, 12],
        "antipodal_pairing": antipodal_residual < 1e-12,
        "isotropic_second_angular_moment": second_moment_residual < 1e-12,
        "isotropic_fourth_angular_moment": fourth_moment_residual < 1e-12,
    }
    report = {
        "status": "FINITE_Q6_RADIAL_SHELL_AND_ANGULAR_ISOTROPY_PREFLIGHT",
        "epistemic_status": "NUMERICALLY_VERIFIED_FINITE_CARRIER_DIAGNOSTIC",
        "source": "existing T163 Lorentzian cut-project coordinates reused by T169",
        "spatial_coordinate_convention": "rows 1:4 of X4=(time,x,y,z); Euclidean norm on (x,y,z)",
        "vertex_count": 64,
        "radial_shells": [
            {"radius": float(radius), "count": int(count)}
            for radius, count in zip(shell_radii, shell_counts)
        ],
        "radial_moments": {
            "mean_r_squared": radial_second_moment,
            "mean_r_fourth": radial_fourth_moment,
            "minimum_radius": float(radii.min()),
            "maximum_radius": float(radii.max()),
        },
        "angular_moments": {
            "second_moment_matrix": second.tolist(),
            "second_moment_isotropic_target": (identity / 3.0).tolist(),
            "second_moment_frobenius_residual": second_moment_residual,
            "fourth_moment_frobenius_residual": fourth_moment_residual,
            "interpretation": "equal-weight directions satisfy the spherical 4-design moment identities to numerical precision",
        },
        "antipodal_pairing_max_residual": antipodal_residual,
        "checks": checks,
        "all_checks_pass": bool(all(checks.values())),
        "limits": [
            "fourth-order angular isotropy is not proof of full continuous spherical symmetry",
            "the four radial shells do not define a continuum radial coordinate",
            "no triangulated 2-surface areas or areal radius sqrt(A/4pi) are constructed",
            "no lapse, mass parameter, field equation, Schwarzschild matching, or Kruskal extension is derived",
            "the T163 branched 4-complex and T166 manifold obstruction remain",
        ],
    }
    if not report["all_checks_pass"]:
        raise AssertionError(f"radial-shell/isotropy audit failed: {checks}")
    return report


def main():
    report = radial_shell_isotropy_audit()
    output = Path("results/json/q6_radial_shell_isotropy_2026-11-30.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    main()
