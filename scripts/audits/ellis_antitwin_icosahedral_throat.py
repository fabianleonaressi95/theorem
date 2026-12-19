#!/usr/bin/env python3
"""Analytic Ellis--Bronnikov throat with an icosahedral angular mesh.

The continuum metric is an exact GR solution sourced by a phantom scalar.
The icosahedral mesh is only an angular sampling of its S^2 sections; it is
not a convergent discretization or a microscopic derivation of the source.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


def standard_icosahedron() -> np.ndarray:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    points = []
    for a, b in itertools.product((-1.0, 1.0), repeat=2):
        points.extend(((0.0, a, b * phi), (a, b * phi, 0.0), (a * phi, 0.0, b)))
    out = np.asarray(points, dtype=float)
    out /= np.linalg.norm(out, axis=1)[:, None]
    return out


def antipodal_permutation(points: np.ndarray) -> list[int]:
    gram = points @ points.T
    p = [int(np.argmin(np.abs(gram[i] + 1.0))) for i in range(len(points))]
    if any(abs(gram[i, p[i]] + 1.0) > 1e-12 for i in range(len(points))):
        raise AssertionError("each icosahedron vertex must have an antipode")
    if any(p[p[i]] != i for i in range(len(points))):
        raise AssertionError("icosahedral antipode must be an involution")
    adjacency = np.isclose(gram, 1.0 / math.sqrt(5.0), atol=1e-12, rtol=0.0)
    np.fill_diagonal(adjacency, False)
    if not np.array_equal(adjacency[np.ix_(p, p)], adjacency):
        raise AssertionError("antipodal map must preserve icosahedral adjacency")
    return p


def geometry(l: float, b: float) -> dict[str, float]:
    if b <= 0:
        raise ValueError("throat radius b must be positive")
    r2 = l * l + b * b
    r = math.sqrt(r2)
    return {
        "r": r,
        "r_prime": l / r,
        "r_second": b * b / (r * r * r),
        "phi": math.atan(l / b),
        "phi_prime": b / r2,
        "phi_second": -2.0 * b * l / (r2 * r2),
        "ricci_ll": -2.0 * b * b / (r2 * r2),
        "ricci_scalar": -2.0 * b * b / (r2 * r2),
        "kretschmann": 12.0 * b**4 / (r2**4),
        "einstein_tt": -b * b / (r2 * r2),
        "einstein_ll": -b * b / (r2 * r2),
        "einstein_theta_theta": b * b / r2,
        "phantom_scalar_wave_residual": -2.0 * b * l / (r2 * r2) + 2.0 * (l / r2) * (b / r2),
        "ricci_scalar_equation_residual": -2.0 * b * b / (r2 * r2) - (-2.0 * (b / r2) ** 2),
        "einstein_ll_scalar_source_residual": -b*b/(r2*r2) - (-2.0*(b/r2)**2 + (b/r2)**2),
    }


def audit() -> dict:
    points = standard_icosahedron()
    antipode = antipodal_permutation(points)
    gram = points @ points.T
    adjacency = np.isclose(gram, 1.0 / math.sqrt(5.0), atol=1e-12, rtol=0.0)
    np.fill_diagonal(adjacency, False)
    if (len(points), int(adjacency.sum() // 2), int(adjacency.sum(axis=1).min()), int(adjacency.sum(axis=1).max())) != (12, 30, 5, 5):
        raise AssertionError("angular mesh is not the regular icosahedral graph")

    b = 1.0
    samples = np.linspace(-10.0, 10.0, 41)
    residuals = [geometry(float(l), b) for l in samples]
    residual_keys = [
        "phantom_scalar_wave_residual",
        "ricci_scalar_equation_residual",
        "einstein_ll_scalar_source_residual",
    ]
    max_residuals = {k: max(abs(x[k]) for x in residuals) for k in residual_keys}
    if max(max_residuals.values()) > 1e-12:
        raise AssertionError(f"field-equation residual too large: {max_residuals}")

    throat = geometry(0.0, b)
    if not (math.isclose(throat["r"], b) and math.isclose(throat["r_prime"], 0.0) and math.isclose(throat["r_second"], 1.0 / b)):
        raise AssertionError("throat conditions failed")
    if any(not math.isclose(geometry(float(l), b)["r"], geometry(float(-l), b)["r"]) for l in samples):
        raise AssertionError("radial metric is not even under sheet exchange")
    if any(not math.isclose(geometry(float(l), b)["phi"], -geometry(float(-l), b)["phi"]) for l in samples):
        raise AssertionError("phantom scalar is not odd under sheet exchange")

    angular_chord_unit = math.sqrt(2.0 - 2.0 / math.sqrt(5.0))
    return {
        "schema": "ellis-antitwin-icosahedral-throat-audit-v1",
        "epistemic_status": {
            "ellis_metric_and_scalar": "EXACT_KNOWN_ANALYTIC_SOLUTION",
            "icosahedral_angular_mesh": "EXACT_REGULAR_POLYHEDRAL_GEOMETRY",
            "finite_sample_residuals": "NUMERICALLY_CHECKED",
            "psu_microphysical_interpretation": "OPEN"
        },
        "metric": "ds^2=-c^2*dt^2+dl^2+(l^2+b^2)*dOmega_2^2",
        "lapse": "alpha(l)=1",
        "areal_radius": "r(l)=sqrt(l^2+b^2)",
        "throat": {
            "r_at_zero": throat["r"],
            "r_prime_at_zero": throat["r_prime"],
            "r_second_at_zero": throat["r_second"],
            "minimum_radius": b
        },
        "source_field": {
            "type": "massless phantom scalar",
            "phi": "atan(l/b)",
            "field_equation_convention": "R_mu_nu=-2*partial_mu(phi)*partial_nu(phi)",
            "action_convention": "S=(1/(16*pi*G))*integral sqrt(-g)*(R+2*(nabla phi)^2) d^4x"
        },
        "curvature": {
            "ricci_scalar": "-2*b^2/(l^2+b^2)^2",
            "kretschmann": "12*b^4/(l^2+b^2)^4"
        },
        "stress_energy_orthonormal": {
            "rho": "-b^2/(8*pi*G*(l^2+b^2)^2)",
            "p_radial": "-b^2/(8*pi*G*(l^2+b^2)^2)",
            "p_tangential": "+b^2/(8*pi*G*(l^2+b^2)^2)",
            "radial_null_energy": "-b^2/(4*pi*G*(l^2+b^2)^2)",
            "energy_condition_warning": "Radial NEC is violated; this is exotic phantom matter, not ordinary matter."
        },
        "angular_icosahedron": {
            "vertices": 12,
            "edges": 30,
            "degree": 5,
            "adjacent_dot_product": "1/sqrt(5)",
            "unit_sphere_edge_chord": "sqrt(2-2/sqrt(5))",
            "physical_edge_chord": "r(l)*sqrt(2-2/sqrt(5))",
            "throat_edge_chord": "b*sqrt(2-2/sqrt(5))",
            "antipodal_vertex_permutation": antipode,
            "antipodal_involution": True
        },
        "anti_twin": {
            "map": "(l,Omega,i) -> (-l,-Omega,p(i))",
            "squared_map": "identity",
            "metric_invariant": True,
            "phantom_scalar_odd": True,
            "interpretation": "Exact sheet-exchange isometry of this symmetric Ellis background and antipodal automorphism of the icosahedral angular mesh."
        },
        "numerical_checks": {
            "radial_samples": len(samples),
            "max_abs_residuals": max_residuals,
            "all_below_1e-12": True
        },
        "model_assumption": {
            "b": "free positive throat scale",
            "optional_psu_choice": "b=ell_P/2 is a separate model assumption, not derived by the Ellis solution."
        },
        "warning": "This embeds the icosahedral link as a finite angular sampling of an exact continuum Ellis wormhole. It does not derive the phantom source from PSU, does not identify the Jitterbug motion with r(l), and does not prove a finite-element convergence result."
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
