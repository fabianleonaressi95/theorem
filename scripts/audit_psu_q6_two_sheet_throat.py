#!/usr/bin/env python3
"""Finite PSU/Anti-Twin x Q6 two-sheet throat audit.

This is a finite-dimensional model, not a derived Lorentzian spacetime theory.
It combines:
  * the cubical Q6 two-skeleton (64 vertices, 192 edges, 240 faces);
  * the unweighted combinatorial Hodge-Dirac operator on C0+C1+C2;
  * the existing six-dimensional Clifford graph Dirac operator (8 spin
    components per vertex, 512 dimensions per sheet);
  * two conjugate gauge sheets and an explicit inter-sheet throat term.

The PSU length is ell_PSU=lambda_PSU*l_P.  Sheet locations are l=+-ell/2;
the throat is l=0.  The dimensionless throat coupling kappa is not fitted
to particle data.  Physical energies scale as (hbar*c/ell_PSU)*eigenvalue.

The script intentionally does NOT claim a continuum limit, a Lorentzian
metric, a physical particle identification, or a derived value of lambda.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_clifford_graph_dirac import (
    gamma6, chirality, gauged_graph_dirac,
)

HBAR = 1.054571817e-34
C_LIGHT = 299792458.0
G_NEWTON = 6.67430e-11
J_PER_GEV = 1.602176634e-10
L_PLANCK = np.sqrt(HBAR * G_NEWTON / C_LIGHT**3)


def q6_incidence():
    """Return canonical cubical d0 (192x64), d1 (240x192), and cells.

    Edges are oriented from bit i=0 to bit i=1.  Faces use orientation
    e_i wedge e_j, i<j, with the standard four-edge boundary.
    """
    edges = []
    edge_index = {}
    for i in range(6):
        for v in range(64):
            if ((v >> i) & 1) == 0:
                edge_index[(i, v)] = len(edges)
                edges.append((i, v))

    d0 = np.zeros((192, 64), dtype=float)
    for ei, (i, v) in enumerate(edges):
        d0[ei, v] = -1.0
        d0[ei, v ^ (1 << i)] = 1.0

    faces = []
    d1 = np.zeros((240, 192), dtype=float)
    fi = 0
    for i in range(6):
        for j in range(i + 1, 6):
            for v in range(64):
                if ((v >> i) & 1) or ((v >> j) & 1):
                    continue
                d1[fi, edge_index[(i, v)]] += 1.0
                d1[fi, edge_index[(j, v ^ (1 << i))]] += 1.0
                d1[fi, edge_index[(i, v ^ (1 << j))]] -= 1.0
                d1[fi, edge_index[(j, v)]] -= 1.0
                faces.append((i, j, v))
                fi += 1

    assert len(edges) == 192 and len(faces) == 240
    return d0, d1, edges, faces


def hodge_dirac_q6():
    """Unweighted combinatorial Hodge-Dirac on C0(Q6)+C1(Q6)+C2(Q6)."""
    d0, d1, edges, faces = q6_incidence()
    z00 = np.zeros((64, 64))
    z02 = np.zeros((64, 240))
    z20 = np.zeros((240, 64))
    z11 = np.zeros((192, 192))
    z22 = np.zeros((240, 240))
    D = np.block([
        [z00, d0.T, z02],
        [d0, z11, d1.T],
        [z20, d1, z22],
    ])
    degree_grading = np.diag(np.r_[
        np.ones(64), -np.ones(192), np.ones(240)
    ])
    return D, degree_grading, d0, d1, edges, faces


def relative_residual(a, b):
    denom = max(float(np.linalg.norm(b)), 1.0)
    return float(np.linalg.norm(a) / denom)


def run_audit(lambda_psu: float = 1.0, throat_coupling: float = 0.25):
    if not np.isfinite(lambda_psu) or lambda_psu <= 0:
        raise ValueError("lambda_psu must be finite and positive")
    if not np.isfinite(throat_coupling):
        raise ValueError("throat_coupling must be finite")

    # Geometry: minimal two-site truncation of the sheet coordinate l.
    # This is not a resolved radial profile or a solved throat metric.
    ell = lambda_psu * L_PLANCK
    radius = ell / 2.0
    area_eq = np.pi * ell**2 / 4.0
    volume = np.pi * ell**3 / 6.0
    energy_scale_j = HBAR * C_LIGHT / ell
    energy_scale_gev = energy_scale_j / J_PER_GEV

    # Q6 incidence and Hodge-Dirac.
    D_h, Gamma_deg, d0, d1, edges, faces = hodge_dirac_q6()
    I_h = np.eye(D_h.shape[0])
    tau1 = np.array([[0.0, 1.0], [1.0, 0.0]])
    D_h_pair = np.kron(np.eye(2), D_h) + throat_coupling * np.kron(
        tau1, I_h
    )
    J_sheet_h = np.kron(tau1, np.eye(D_h.shape[0]))
    Gamma_pair = np.kron(np.eye(2), Gamma_deg)

    # Existing Clifford graph Dirac, with conjugate PSU/Anti-Twin links.
    phases = np.zeros((6, 64), dtype=float)
    bits = np.asarray([[(v >> i) & 1 for i in range(6)]
                       for v in range(64)], dtype=np.int8)
    for axis in range(6):
        for v in range(64):
            if bits[v, axis] == 0:
                phases[axis, v] = 0.13 * np.sin((axis + 1) * (v + 2))

    D_plus, _ = gauged_graph_dirac(phases)
    D_minus, _ = gauged_graph_dirac(-phases)
    H_plus = 1j * D_plus
    H_minus = 1j * D_minus
    I_s = np.eye(512, dtype=complex)
    H_spin_pair = np.block([
        [H_plus, throat_coupling * I_s],
        [throat_coupling * I_s, H_minus],
    ])

    gam = gamma6()
    Gamma_spin = np.kron(np.eye(64), chirality(gam))
    tau3 = np.diag([1.0, -1.0])
    C_lock = np.kron(tau3, Gamma_spin)
    J_sheet_s = np.kron(tau1, np.eye(512))
    Q_sheet = np.kron(tau3, np.eye(512))

    # Algebraic checks.
    d1d0 = float(np.linalg.norm(d1 @ d0))
    hodge_hermiticity = relative_residual(D_h_pair - D_h_pair.T,
                                         D_h_pair)
    hodge_sheet_exchange = relative_residual(
        J_sheet_h @ D_h_pair - D_h_pair @ J_sheet_h, D_h_pair
    )
    hodge_degree_anticommutator = float(np.linalg.norm(
        Gamma_pair @ D_h_pair + D_h_pair @ Gamma_pair
    ))

    spin_hermiticity = relative_residual(
        H_spin_pair - H_spin_pair.conj().T, H_spin_pair
    )
    spin_lock_anticommutator = float(np.linalg.norm(
        C_lock @ H_spin_pair + H_spin_pair @ C_lock
    ))
    spin_exchange_covariance = float(np.linalg.norm(
        J_sheet_s @ H_spin_pair @ J_sheet_s
        - np.block([
            [H_minus, throat_coupling * I_s],
            [throat_coupling * I_s, H_plus],
        ])
    ))
    charge_flip = float(np.linalg.norm(
        J_sheet_s @ Q_sheet @ J_sheet_s + Q_sheet
    ))

    # The throat term is a mass-like inter-sheet bridge.  It breaks the
    # Hodge degree anticommutation by the exactly predicted amount, while
    # the locked spinor operator remains chirally odd.
    expected_hodge_break = abs(2.0 * throat_coupling) * np.sqrt(
        2.0 * D_h.shape[0]
    )
    hodge_break_formula = abs(
        hodge_degree_anticommutator - expected_hodge_break
    )

    checks = {
        "q6_cell_counts": (len(edges) == 192 and len(faces) == 240),
        "d1_d0_zero": d1d0 < 1e-12,
        "hodge_pair_hermitian": hodge_hermiticity < 1e-12,
        "hodge_sheet_exchange_commutes": hodge_sheet_exchange < 1e-12,
        "hodge_throat_chiral_break_matches_formula":
            hodge_break_formula < 1e-10,
        "spin_pair_hermitian": spin_hermiticity < 1e-11,
        "locked_spinor_chiral_anticommutation":
            spin_lock_anticommutator < 1e-10,
        "anti_twin_conjugate_link_exchange":
            spin_exchange_covariance < 1e-10,
        "sheet_exchange_flips_charge": charge_flip < 1e-12,
    }

    return {
        "status": "FINITE_TWO_SHEET_Q6_MODEL_AUDITED",
        "epistemic_scope": [
            "Exact finite incidence identity d1*d0=0.",
            "Numerical matrix residual checks for the stated finite operators.",
            "No continuum, Lorentzian, particle-spectrum, or QFT claim.",
            "Unit cochain masses are the transparent combinatorial baseline; "
            "Whitney/FEEC mass matrices remain a separate refinement.",
        ],
        "geometry": {
            "lambda_PSU": float(lambda_psu),
            "ell_PSU_m": float(ell),
            "sheet_locations_l_m": [-float(radius), float(radius)],
            "throat_l_m": 0.0,
            "radial_discretization": "two representative sheet sites; no resolved radial profile",
            "r_PSU_m": float(radius),
            "A_eq_m2": float(area_eq),
            "V_PSU_m3": float(volume),
            "energy_unit_GeV": float(energy_scale_gev),
            "throat_energy_scale_GeV": float(
                abs(throat_coupling) * energy_scale_gev
            ),
            "normalization": "ell_PSU=lambda_PSU*l_P; lambda_PSU is free",
        },
        "q6": {
            "vertices": 64,
            "edges": 192,
            "faces": 240,
            "decomposition": "64=1+7+7+49 (labels not identified with particles)",
            "d0_shape": list(d0.shape),
            "d1_shape": list(d1.shape),
            "d1_d0_residual": d1d0,
            "hodge_dirac_dimension_per_sheet": int(D_h.shape[0]),
            "hodge_pair_dimension": int(D_h_pair.shape[0]),
            "hodge_pair_hermiticity_relative_residual": hodge_hermiticity,
            "hodge_sheet_exchange_relative_residual": hodge_sheet_exchange,
            "hodge_degree_anticommutator_norm": hodge_degree_anticommutator,
            "expected_throat_break_norm": float(expected_hodge_break),
            "throat_break_formula_residual": float(hodge_break_formula),
        },
        "spinor": {
            "dimension_per_sheet": 512,
            "dimension_two_sheet": 1024,
            "link_relation": "U_minus=conjugate(U_plus); phases_minus=-phases_plus",
            "throat_operator": "kappa * tau_1 tensor I_512",
            "locked_chirality": "C_lock=tau_3 tensor Gamma_star",
            "hermiticity_relative_residual": spin_hermiticity,
            "locked_chiral_anticommutator_norm":
                spin_lock_anticommutator,
            "sheet_exchange_covariance_norm": spin_exchange_covariance,
            "charge_flip_norm": charge_flip,
        },
        "checks": {k: bool(v) for k, v in checks.items()},
        "pass": bool(all(checks.values())),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lambda-psu", type=float, default=1.0)
    parser.add_argument("--throat-coupling", type=float, default=0.25)
    parser.add_argument("--output", default="audits/PSU_Q6_TWO_SHEET_THROAT.json")
    args = parser.parse_args()
    result = run_audit(args.lambda_psu, args.throat_coupling)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
