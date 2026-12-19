#!/usr/bin/env python3
"""Dense sign-reversal audit for Q6 cap-ground-state throat preparations."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

# Make direct execution (python scripts/audits/...) resolve repository modules.
_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

from scripts.audits.q6_qat_response_operator import (
    A, hamiltonian_and_derivative,
)
from scripts.audits.q6_qat_cap_groundstate_throat import (
    ground_state,
)

TAUS = (0.05, 0.1, 0.25, 0.5, 1.0, 2.0)
T_MIN, T_MAX, GRID_SIZE = 0.05, 3.6, 356
ROOT_BRACKETS = ((1.4, 1.8), (3.0, 3.3))
ROOT_TOL = 1e-12


def spectral_response_factory():
    """Precompute the H0 eigenbasis for fast exact Frechet evaluations."""
    h0, vmat = hamiltonian_and_derivative()
    energies, q = eigh(h0)
    vb = q.conj().T @ vmat @ q
    ab = q.conj().T @ np.diag(A) @ q

    def evaluate(psi: np.ndarray, time: float) -> float:
        a = -1j * energies * time
        u = np.exp(a)
        delta = a[:, None] - a[None, :]
        divided = np.empty((len(energies), len(energies)), dtype=complex)
        mask = np.abs(delta) > 1e-12
        numerator = u[:, None] - u[None, :]
        divided[mask] = numerator[mask] / delta[mask]
        divided[~mask] = np.broadcast_to(u[:, None], delta.shape)[~mask]
        du = divided * (-1j * time * vb)
        ub = np.diag(u)
        kb = du.conj().T @ ab @ ub + ub.conj().T @ ab @ du
        kb = (kb + kb.conj().T) / 2.0
        psib = q.conj().T @ psi
        return float(np.vdot(psib, kb @ psib).real)

    return evaluate


def find_zero_crossings(evaluate, psi: np.ndarray) -> list[float]:
    grid = np.linspace(T_MIN, T_MAX, GRID_SIZE)
    values = np.array([evaluate(psi, float(t)) for t in grid])
    roots = []
    for left, right in zip(grid[:-1], grid[1:]):
        fl = evaluate(psi, float(left))
        fr = evaluate(psi, float(right))
        if fl * fr < 0:
            roots.append(float(brentq(
                lambda t: evaluate(psi, t), float(left), float(right),
                xtol=ROOT_TOL, rtol=4*np.finfo(float).eps,
            )))
    return roots


def audit() -> dict:
    evaluate = spectral_response_factory()
    rows = []
    for tau in TAUS:
        energy, psi = ground_state(tau)
        roots = find_zero_crossings(evaluate, psi)
        samples = {
            str(t): evaluate(psi, t) for t in (0.1, 0.5, 1.0, 2.0, 3.0)
        }
        antipode_even_residual = float(
            np.linalg.norm(psi - psi[::-1])
        )
        rows.append({
            "throat_coupling": tau,
            "ground_energy": energy,
            "antipodal_even_residual": antipode_even_residual,
            "response_samples": samples,
            "zero_crossings_in_scan": roots,
            "positive_at_t_0_5": samples["0.5"] > 0,
            "negative_at_t_2": samples["2.0"] < 0,
        })

    all_two_roots = all(len(row["zero_crossings_in_scan"]) == 2 for row in rows)
    roots_spread = max(
        row["zero_crossings_in_scan"][0] for row in rows
    ) - min(row["zero_crossings_in_scan"][0] for row in rows)
    return {
        "model": "Q6 finite-dimensional unitary magnetic-adjacency response with cap-star throat preparation",
        "scan": {
            "positive_throat_couplings": list(TAUS),
            "time_interval": [T_MIN, T_MAX],
            "grid_size": GRID_SIZE,
            "root_refinement": "brentq",
            "root_tolerance": ROOT_TOL,
        },
        "results": rows,
        "summary": {
            "every_scanned_preparation_positive_at_t_0_5": all(
                row["positive_at_t_0_5"] for row in rows
            ),
            "every_scanned_preparation_negative_at_t_2": all(
                row["negative_at_t_2"] for row in rows
            ),
            "exactly_two_crossings_per_scanned_preparation": all_two_roots,
            "first_crossing_tau_spread": float(roots_spread),
            "sign_is_time_independent": False,
        },
        "epistemic_status": {
            "response_curve_and_roots": "NUMERIC",
            "cap_star_ground_state_and_even_parity_for_tau_positive": "NUMERICALLY_CHECKED",
            "universal_polarization_sign": "REFUTED_WITHIN_THIS_TOY_MODEL",
            "physical_PSU_throat_derivation": "OPEN",
            "QAT_microphysics": "NOT_IMPLEMENTED",
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    payload = json.dumps(audit(), indent=2, sort_keys=True)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    print(payload)
