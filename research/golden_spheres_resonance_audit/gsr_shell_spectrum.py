"""Independent geometric/spectral audit for a finite golden-sphere hierarchy.

This module deliberately separates:
  * a 2-sphere surface Laplacian,
  * a 3-ball Dirichlet cavity,
  * a 3D spherical shell with Dirichlet conditions at both radii.

All lengths use R_0 = 1 by default. Frequencies are reported in units with
wave speed c = 1; angular frequency is omega = c*k and cyclic frequency is
f = c*k/(2*pi). These are model calculations, not a claim that Pellis chose
these boundary-value problems.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

PHI = (1.0 + math.sqrt(5.0)) / 2.0
PI = math.pi


def hierarchy(r0: float = 1.0, shell_count: int = 10) -> list[dict[str, float | int]]:
    """Return shell_count outer radii and their next inner radii (needs n+1)."""
    if r0 <= 0 or shell_count < 1:
        raise ValueError("r0 and shell_count must be positive")
    rows = []
    for n in range(shell_count):
        outer = r0 * PHI ** (-n)
        inner = r0 * PHI ** (-(n + 1))
        thickness = outer - inner
        rows.append({
            "n": n,
            "outer_radius": outer,
            "inner_radius": inner,
            "thickness": thickness,
            "surface_area_outer": 4.0 * PI * outer**2,
            "surface_area_inner": 4.0 * PI * inner**2,
            "shell_volume": (4.0 * PI / 3.0) * (outer**3 - inner**3),
            "shell_boundary_area": 4.0 * PI * (outer**2 + inner**2),
        })
    return rows


def spectral_rows(r0: float = 1.0, shell_count: int = 10) -> list[dict[str, float | int]]:
    """First nonzero surface mode, ball l=0 fundamental, shell l=0 fundamental."""
    rows = []
    for geom in hierarchy(r0, shell_count):
        n = int(geom["n"])
        R = float(geom["outer_radius"])
        a = float(geom["inner_radius"])
        d = float(geom["thickness"])
        k_surface_l1 = math.sqrt(2.0) / R
        k_ball_l0_q1 = PI / R
        k_shell_l0_q1 = PI / d
        rows.append({
            "n": n,
            "R_outer": R,
            "R_inner": a,
            "shell_thickness": d,
            "k_surface_l1": k_surface_l1,
            "k_ball_l0_q1": k_ball_l0_q1,
            "k_shell_l0_q1": k_shell_l0_q1,
            "A_outer_times_k_ball_l0_q1_squared": 4.0 * PI * R**2 * k_ball_l0_q1**2,
            "omega_surface_l1_c1": k_surface_l1,
            "omega_ball_l0_q1_c1": k_ball_l0_q1,
            "omega_shell_l0_q1_c1": k_shell_l0_q1,
            "f_surface_l1_c1": k_surface_l1 / (2.0 * PI),
            "f_ball_l0_q1_c1": k_ball_l0_q1 / (2.0 * PI),
            "f_shell_l0_q1_c1": k_shell_l0_q1 / (2.0 * PI),
            "surface_l1_degeneracy": 3,
            "ball_l0_q1_degeneracy": 1,
            "shell_l0_q1_degeneracy": 1,
        })
    return rows


def shell_l0_fourier(k: float, inner: float, outer: float) -> float:
    """Radial Fourier amplitude for normalized first l=0 Dirichlet shell mode.

    Convention: psi(x)=sqrt(2/d)*sin(pi*(r-inner)/d)*Y_00/r,
    Y_00=1/sqrt(4*pi), and F(k) is the scalar coefficient in
    psi_hat(k_vec)=F(|k|)*Y_00(k_hat), using exp(-i k.x).
    """
    if not (0.0 <= inner < outer):
        raise ValueError("require 0 <= inner < outer")
    d = outer - inner
    p = PI / d
    prefactor = math.sqrt(8.0 * PI / d)
    if abs(k) < 1e-10:
        return prefactor * (outer + inner) / p
    if abs(abs(k) - p) < 1e-8 * max(1.0, p):
        return prefactor * d * math.cos(p * inner) / (2.0 * p)
    return prefactor * p * (math.sin(k * outer) + math.sin(k * inner)) / (
        k * (p * p - k * k)
    )


def audit(r0: float = 1.0, shell_count: int = 10) -> dict[str, Any]:
    radii = hierarchy(r0, shell_count)
    spectra = spectral_rows(r0, shell_count)
    total_shell_volume = sum(float(x["shell_volume"]) for x in radii)
    area_k2 = [float(x["surface_area_outer"]) * (PI / float(x["outer_radius"]))**2 for x in radii]
    telescoped_volume = (4.0 * PI / 3.0) * (
        r0**3 - (r0 * PHI ** (-shell_count))**3
    )
    return {
        "status": "NUMERIC_WITH_EXACT_SCALING_IDENTITIES",
        "scope": (
            "Independent comparison of three explicitly specified boundary-value "
            "problems; not a transcription of Pellis equations and not a physical "
            "identification of the author's intended cavity."
        ),
        "conventions": {
            "phi": PHI,
            "R_n": "R_0 * phi^(-n)",
            "n_range": [0, shell_count - 1],
            "shell_definition": "R_(n+1) < r < R_n",
            "number_of_shells": shell_count,
            "number_of_boundary_radii_required": shell_count + 1,
            "R_0": r0,
            "wave_speed_for_reported_frequencies": 1.0,
        },
        "exact_scaling_facts": {
            "R_(n+1)/R_n": "phi^(-1)",
            "k_(n+1)/k_n_for_each_fixed_dimensionless_mode": "phi",
            "shell_thickness_over_outer_radius": "phi^(-2)",
            "ball_l0_q1_prefactor": "pi",
            "shell_l0_q1_prefactor": "pi*phi^2",
            "surface_l1_prefactor": "sqrt(2)",
        },
        "geometry": radii,
        "spectrum": spectra,
        "conditional_energy_scaling_diagnostic": {
            "quantity": "A_n * k_(n,m)^2 with A_n=4*pi*R_n^2 and k_(n,m)=m*pi/R_n",
            "m_equals_1_values": area_k2,
            "constant_value": 4.0 * PI**3,
            "interpretation": "This geometric factor is independent of n. If the source energy formula is proportional to A_n*k^2 with level-independent amplitude, geometric area decay is exactly cancelled by k^2 growth; convergence then needs an additional n-dependent amplitude/weight or a different energy formula.",
            "status": "CONDITIONAL_ON_SOURCE_EQUATION_132_AND_LEVEL_INDEPENDENT_AMPLITUDE"
        },
        "volume_sum_check": {
            "sum_of_shell_volumes": total_shell_volume,
            "telescoped_formula": telescoped_volume,
            "absolute_residual": abs(total_shell_volume - telescoped_volume),
        },
        "interpretation": {
            "surface_problem": "Eigenvalue lambda_l=l(l+1)/R^2; first positive l=1 has degeneracy 3.",
            "ball_problem": "Dirichlet ball; l=0 first root is kR=pi; degeneracy 1.",
            "shell_problem": "Dirichlet at both shell radii; l=0 first root is k*(R-a)=pi; degeneracy 1.",
            "not_equivalent": "The shell fundamental differs from the ball fundamental by phi^2.",
        },
    }


def write_outputs(output_dir: Path, report: dict[str, Any]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "gsr_shell_spectrum.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    rows = report["spectrum"]
    with (output_dir / "gsr_shell_spectrum.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--r0", type=float, default=1.0)
    parser.add_argument("--shell-count", type=int, default=10)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    report = audit(args.r0, args.shell_count)
    if args.output_dir:
        write_outputs(args.output_dir, report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
