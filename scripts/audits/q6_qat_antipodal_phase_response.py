#!/usr/bin/env python3
"""Exploratory Q6 phase-holonomy / antipodal-cap response audit.

This is a finite-dimensional, unitary toy model. It does NOT implement QAT's
microscopic photon-electron dynamics and does not establish an irreversible
arrow of time, gravity, or inertia.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

N_BITS = 6
N_VERTICES = 1 << N_BITS
ANTIPODE = N_VERTICES - 1

def hamming_weight(v: int) -> int:
    return int(v).bit_count()

def cap_observable() -> np.ndarray:
    return np.array([1.0 if hamming_weight(v) >= 5 else
                     -1.0 if hamming_weight(v) <= 1 else 0.0
                     for v in range(N_VERTICES)])

def initial_cap_state() -> np.ndarray:
    support = np.flatnonzero(cap_observable())
    psi = np.zeros(N_VERTICES, dtype=np.complex128)
    psi[support] = 1.0 / np.sqrt(len(support))
    return psi

def edge_phase(v: int, bit: int, epsilon: float) -> float:
    """Phase on canonical edge v -> v+2**bit, where bit(v)=0.

    Only bit-0 edges carry phase. The transverse profile
    (-1)**(v_1+v_2) is invariant under complementing bits 1 and 2.
    """
    if bit != 0:
        return 0.0
    parity = ((v >> 1) & 1) ^ ((v >> 2) & 1)
    return epsilon * (-1.0 if parity else 1.0)

def hamiltonian(epsilon: float, coupling: float = 1.0) -> np.ndarray:
    h = np.zeros((N_VERTICES, N_VERTICES), dtype=np.complex128)
    for v in range(N_VERTICES):
        for bit in range(N_BITS):
            if (v >> bit) & 1:
                continue
            w = v | (1 << bit)
            a = edge_phase(v, bit, epsilon)
            h[v, w] = -coupling * np.exp(1j * a)
            h[w, v] = np.conjugate(h[v, w])
    return h

def plaquette_flux_01(v: int, epsilon: float) -> float:
    if ((v >> 0) & 1) or ((v >> 1) & 1):
        raise ValueError("base vertex must have bits 0 and 1 equal to zero")
    return 2.0 * edge_phase(v, 0, epsilon)

def antipode_permutation_matrix() -> np.ndarray:
    s = np.zeros((N_VERTICES, N_VERTICES), dtype=np.float64)
    for v in range(N_VERTICES):
        s[v ^ ANTIPODE, v] = 1.0
    return s

def evolve(epsilon: float, time: float, coupling: float = 1.0) -> np.ndarray:
    return expm(-1j * hamiltonian(epsilon, coupling) * time) @ initial_cap_state()

def cap_polarization(psi: np.ndarray) -> float:
    return float(np.real(np.vdot(psi, cap_observable() * psi)))

def polarization(epsilon: float, time: float, coupling: float = 1.0) -> float:
    return cap_polarization(evolve(epsilon, time, coupling))

def cap_susceptibility(time: float, epsilon_step: float = 1.0e-4,
                       coupling: float = 1.0) -> float:
    if epsilon_step <= 0:
        raise ValueError("epsilon_step must be positive")
    return (polarization(epsilon_step, time, coupling)
            - polarization(-epsilon_step, time, coupling)) / (2.0 * epsilon_step)

def gauge_transformed_hamiltonian(epsilon: float, alpha: np.ndarray,
                                  coupling: float = 1.0) -> np.ndarray:
    """Rebuild H from a_vw + alpha_v - alpha_w (not by conjugation)."""
    if alpha.shape != (N_VERTICES,):
        raise ValueError("alpha must have 64 entries")
    h = np.zeros((N_VERTICES, N_VERTICES), dtype=np.complex128)
    for v in range(N_VERTICES):
        for bit in range(N_BITS):
            if (v >> bit) & 1:
                continue
            w = v | (1 << bit)
            a = edge_phase(v, bit, epsilon) + alpha[v] - alpha[w]
            h[v, w] = -coupling * np.exp(1j * a)
            h[w, v] = np.conjugate(h[v, w])
    return h

def audit(times: list[float], epsilon_step: float = 1.0e-4) -> dict:
    s = antipode_permutation_matrix()
    h_plus, h_minus = hamiltonian(epsilon_step), hamiltonian(-epsilon_step)
    covariance_error = float(np.max(np.abs(s @ h_plus @ s.T - h_minus)))
    observations = []
    for t in times:
        p_plus = polarization(epsilon_step, t)
        p_minus = polarization(-epsilon_step, t)
        observations.append({
            "time": float(t), "P_plus": p_plus, "P_minus": p_minus,
            "oddness_residual": p_plus + p_minus,
            "chi_cap_central_difference": cap_susceptibility(t, epsilon_step),
        })
    return {
        "model": "unitary magnetic adjacency on Q6",
        "vertices": N_VERTICES, "edges": N_BITS * N_VERTICES // 2,
        "cap_counts": {"W_plus": int(np.sum(cap_observable() > 0)),
                       "W_minus": int(np.sum(cap_observable() < 0)),
                       "intermediate": int(np.sum(cap_observable() == 0))},
        "epsilon_step": epsilon_step,
        "antipodal_hamiltonian_covariance_max_error": covariance_error,
        "observations": observations,
        "epistemic_status": {
            "finite_graph_and_cap_operator": "EXACT",
            "antipodal_covariance_of_this_phase_family": "EXACT",
            "polarization_oddness": "EXACT_CONSEQUENCE_OF_COVARIANCE",
            "nonzero_linear_susceptibility": "NUMERICALLY_TESTED_NOT_ASSUMED",
            "QAT_microphysics": "NOT_IMPLEMENTED",
            "irreversible_time_arrow": "NOT_IMPLEMENTED",
        },
    }

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--times", nargs="+", type=float, default=[0.1, 0.25, 0.5, 1.0])
    parser.add_argument("--epsilon-step", type=float, default=1.0e-4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.times, args.epsilon_step)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
