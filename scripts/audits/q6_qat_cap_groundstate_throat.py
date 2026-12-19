#!/usr/bin/env python3
"""Geometric cap-ground-state and throat-coupling audit for Q6."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Make the repository root importable when this file is executed as a script.
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import numpy as np
from scipy.linalg import eigh

from scripts.audits.q6_qat_response_operator import (
    A, N, response_operator,
)

CENTER_PLUS = 63
CENTER_MINUS = 0
LEAVES_PLUS = (31, 47, 55, 59, 61, 62)
LEAVES_MINUS = (1, 2, 4, 8, 16, 32)
TIMES = (0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0)
THROAT_COUPLINGS = (0.0, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0)
TOL = 1e-9


def cap_adjacency() -> np.ndarray:
    """Adjacency of the induced 14-vertex cap graph: two disjoint K_{1,6}."""
    adjacency = np.zeros((N, N), dtype=float)
    for center, leaves in (
        (CENTER_PLUS, LEAVES_PLUS),
        (CENTER_MINUS, LEAVES_MINUS),
    ):
        for leaf in leaves:
            adjacency[center, leaf] = adjacency[leaf, center] = 1.0
    return adjacency


def cap_ground_states() -> tuple[np.ndarray, np.ndarray]:
    """Normalized Perron ground states of -A on the two cap stars."""
    gp = np.zeros(N, dtype=complex)
    gm = np.zeros(N, dtype=complex)
    for state, center, leaves in (
        (gp, CENTER_PLUS, LEAVES_PLUS),
        (gm, CENTER_MINUS, LEAVES_MINUS),
    ):
        state[center] = 1.0 / np.sqrt(2.0)
        state[list(leaves)] = 1.0 / np.sqrt(12.0)
    return gp, gm


def preparation_hamiltonian(throat: float = 0.0) -> np.ndarray:
    """H_prep = -A(cap graph) - throat*(|0><63| + |63><0|)."""
    h = -cap_adjacency().astype(complex)
    h[CENTER_MINUS, CENTER_PLUS] = -float(throat)
    h[CENTER_PLUS, CENTER_MINUS] = -float(throat)
    return h


def ground_state(throat: float) -> tuple[float, np.ndarray]:
    """Return lowest eigenvalue and normalized lowest eigenvector."""
    vals, vecs = eigh(preparation_hamiltonian(throat))
    psi = vecs[:, 0].astype(complex)
    # Fix the irrelevant global phase for reproducible JSON output.
    pivot = int(np.argmax(np.abs(psi)))
    if abs(psi[pivot]) > 0:
        psi *= np.exp(-1j * np.angle(psi[pivot]))
    return float(vals[0]), psi


def response(psi: np.ndarray, time: float) -> float:
    k = response_operator(t=time)
    return float(np.vdot(psi, k @ psi).real)


def mixture_response(gp: np.ndarray, gm: np.ndarray, time: float) -> float:
    k = response_operator(t=time)
    # Equal incoherent mixture: rho = (|g+><g+| + |g-><g-|)/2.
    return float(0.5 * (np.vdot(gp, k @ gp).real +
                         np.vdot(gm, k @ gm).real))


def audit() -> dict:
    adjacency = cap_adjacency()
    gp, gm = cap_ground_states()
    ge = (gp + gm) / np.sqrt(2.0)
    go = (gp - gm) / np.sqrt(2.0)
    h0 = preparation_hamiltonian(0.0)
    evals0 = np.linalg.eigvalsh(h0)
    ground_mult = int(np.sum(np.abs(evals0 - evals0[0]) <= TOL))

    cap_vertices = np.flatnonzero(A != 0)
    induced_edges = int(np.sum(adjacency) // 2)
    support_ok = bool(
        np.count_nonzero(gp) == 7 and np.count_nonzero(gm) == 7
        and np.all(A[np.flatnonzero(gp)] == 1)
        and np.all(A[np.flatnonzero(gm)] == -1)
    )

    time_scan = []
    for t in TIMES:
        k = response_operator(t=t)
        time_scan.append({
            "time": t,
            "cap_plus_ground": float(np.vdot(gp, k @ gp).real),
            "cap_minus_ground": float(np.vdot(gm, k @ gm).real),
            "antipodal_even": float(np.vdot(ge, k @ ge).real),
            "antipodal_odd": float(np.vdot(go, k @ go).real),
            "incoherent_two_cap_mixture": float(
                0.5 * (np.vdot(gp, k @ gp).real + np.vdot(gm, k @ gm).real)
            ),
        })

    throat_scan = []
    for tau in THROAT_COUPLINGS:
        energy, psi = ground_state(tau)
        throat_scan.append({
            "throat_coupling": tau,
            "ground_energy": energy,
            "ground_state_response_by_time": [
                {"time": t, "response": response(psi, t)} for t in TIMES
            ],
            "antipodal_even_residual": float(np.linalg.norm(psi - (psi + psi[::-1]) / 2.0)),
            "cap_support_probability": float(np.sum(np.abs(psi[cap_vertices]) ** 2)),
        })

    # At zero throat coupling, the two cap ground states are degenerate.
    # A finite throat term is a model assumption, not a derived PSU interaction.
    tau_positive = [row for row in throat_scan if row["throat_coupling"] > 0]
    all_positive = all(
        item["response"] > 0
        for row in tau_positive
        for item in row["ground_state_response_by_time"]
    )
    return {
        "model": "Q6 finite-dimensional toy preparation Hamiltonian",
        "cap_graph": {
            "vertices": int(len(cap_vertices)),
            "edges": induced_edges,
            "components": 2,
            "component_types": ["K1,6", "K1,6"],
            "support_matches_two_caps": support_ok,
        },
        "internal_cap_ground_state": {
            "single_star_ground_energy": float(-np.sqrt(6.0)),
            "center_amplitude": float(1.0 / np.sqrt(2.0)),
            "leaf_amplitude": float(1.0 / np.sqrt(12.0)),
            "two_component_ground_multiplicity_at_zero_throat": ground_mult,
            "even_state_response_t05": response(ge, 0.5),
            "odd_state_response_t05": response(go, 0.5),
            "plus_cap_response_t05": response(gp, 0.5),
            "minus_cap_response_t05": response(gm, 0.5),
            "incoherent_mixture_response_t05": mixture_response(gp, gm, 0.5),
            "inter_cap_matrix_element_t05": float(
                np.vdot(gp, response_operator(t=0.5) @ gm).real
            ),
        },
        "time_scan_without_throat": time_scan,
        "throat_ground_state_scan": throat_scan,
        "robustness_summary": {
            "positive_for_every_positive_tau_and_scanned_time": bool(all_positive),
            "scanned_times": list(TIMES),
            "scanned_positive_throat_couplings": list(THROAT_COUPLINGS[1:]),
        },
        "interpretation": {
            "internal_cap_geometry_selects_local_coherent_ground_states": "NUMERIC_WITHIN_TOY_PREPARATION",
            "zero_throat_global_ground_state_is_unique": False,
            "positive_throat_selects_even_combination": "NUMERIC_WITHIN_THIS_HAMILTONIAN",
            "positive_response_is_universal": "NOT_ESTABLISHED",
            "throat_term_is_derived_from_PSU": "OPEN",
            "PSU_sheet_mapping": "OPEN",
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
