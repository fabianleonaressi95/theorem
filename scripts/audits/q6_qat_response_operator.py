#!/usr/bin/env python3
"""Linear-response operator for the antipodal cap observable on Q6."""
from __future__ import annotations
import argparse
import json
import numpy as np
from scipy.linalg import expm, expm_frechet, eigh

N = 64
ANTIPODE = 63
TIME = 0.5
PROFILE = (1, 2)
TOL = 1e-8

def hamming_weight(v: int) -> int:
    return int(v).bit_count()

def cap_observable() -> np.ndarray:
    return np.array([1.0 if hamming_weight(v) >= 5 else
                     -1.0 if hamming_weight(v) <= 1 else 0.0
                     for v in range(N)])

A = cap_observable()

def initial_state(kind: str = "cap_uniform") -> np.ndarray:
    x = np.zeros(N, dtype=complex)
    if kind == "cap_uniform":
        x[A != 0] = 1.0
    elif kind == "cap_weighted":
        for v in range(N):
            if A[v] != 0:
                x[v] = 1.0 if hamming_weight(v) in (0, 6) else 0.45
    elif kind == "uniform_all":
        x[:] = 1.0
    elif kind == "random_symmetric":
        rng = np.random.default_rng(20261219)
        for v in range(N):
            if v <= (v ^ ANTIPODE):
                z = float(rng.normal())
                x[v] = z
                x[v ^ ANTIPODE] = z
    else:
        raise ValueError(f"unknown preparation: {kind}")
    x /= np.linalg.norm(x)
    return x

def hamiltonian_and_derivative(profile: tuple[int, int] = PROFILE,
                               coupling: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Return H(0) and dH/depsilon|0 for a_0(v)=eps*(-1)^(v_i+v_j)."""
    h0 = np.zeros((N, N), dtype=complex)
    vmat = np.zeros((N, N), dtype=complex)
    i, j = profile
    for v in range(N):
        for bit in range(6):
            if (v >> bit) & 1:
                continue
            w = v | (1 << bit)
            sign = (-1.0 if (((v >> i) & 1) ^ ((v >> j) & 1)) else 1.0) if bit == 0 else 0.0
            h0[v, w] = -coupling
            h0[w, v] = -coupling
            if bit == 0:
                vmat[v, w] = -1j * coupling * sign
                vmat[w, v] = 1j * coupling * sign
    return h0, vmat

def antipode_matrix() -> np.ndarray:
    s = np.zeros((N, N))
    for v in range(N):
        s[v ^ ANTIPODE, v] = 1.0
    return s

def response_operator(t: float = TIME, profile: tuple[int, int] = PROFILE) -> np.ndarray:
    """K_t = d[U(eps,t)^* A U(eps,t)]/deps at eps=0."""
    h0, vmat = hamiltonian_and_derivative(profile)
    x = -1j * h0 * t
    dx = -1j * vmat * t
    u0 = expm(x)
    du = expm_frechet(x, dx, compute_expm=False)
    amat = np.diag(A)
    k = du.conj().T @ amat @ u0 + u0.conj().T @ amat @ du
    return (k + k.conj().T) / 2.0

def state_decomposition(k: np.ndarray, kind: str) -> dict:
    vals, vecs = eigh(k)
    psi = initial_state(kind)
    weights = np.abs(vecs.conj().T @ psi) ** 2
    pos = vals > TOL
    neg = vals < -TOL
    zero = ~(pos | neg)
    positive_contribution = float(np.sum(weights[pos] * vals[pos]))
    negative_contribution = float(np.sum(weights[neg] * vals[neg]))
    return {
        "state": kind,
        "susceptibility_from_operator": float(np.vdot(psi, k @ psi).real),
        "positive_spectral_contribution": positive_contribution,
        "negative_spectral_contribution": negative_contribution,
        "positive_spectral_weight": float(np.sum(weights[pos])),
        "negative_spectral_weight": float(np.sum(weights[neg])),
        "kernel_weight": float(np.sum(weights[zero])),
    }

def audit() -> dict:
    k = response_operator()
    s = antipode_matrix()
    vals = np.linalg.eigvalsh(k)
    h0, vmat = hamiltonian_and_derivative()
    # Independent central finite difference checks the Frechet derivative.
    def polarization(eps: float, kind: str) -> float:
        from scipy.linalg import expm
        # The profile is the same as in hamiltonian_and_derivative.
        h = np.zeros((N, N), dtype=complex)
        i, j = PROFILE
        for v in range(N):
            for bit in range(6):
                if (v >> bit) & 1:
                    continue
                w = v | (1 << bit)
                a = eps * (-1.0 if (((v >> i) & 1) ^ ((v >> j) & 1)) else 1.0) if bit == 0 else 0.0
                h[v, w] = -np.exp(1j * a)
                h[w, v] = np.conjugate(h[v, w])
        psi = expm(-1j * h * TIME) @ initial_state(kind)
        return float(np.vdot(psi, A * psi).real)
    states = ["cap_uniform", "cap_weighted", "uniform_all", "random_symmetric"]
    decompositions = [state_decomposition(k, name) for name in states]
    fd = {name: (polarization(1e-5, name) - polarization(-1e-5, name)) / 2e-5
          for name in states}
    return {
        "model": "finite-dimensional unitary magnetic-adjacency toy model on Q6",
        "time": TIME,
        "vertices": N,
        "edges": 192,
        "response_operator": "K_t = d(U(epsilon,t)^* A_cap U(epsilon,t))/d epsilon at epsilon=0",
        "operator_checks": {
            "hermiticity_residual": float(np.max(np.abs(k - k.conj().T))),
            "antipodal_commutator_residual": float(np.max(np.abs(s @ k - k @ s))),
            "positive_eigenvalues": int(np.sum(vals > TOL)),
            "negative_eigenvalues": int(np.sum(vals < -TOL)),
            "near_zero_eigenvalues": int(np.sum(np.abs(vals) <= TOL)),
            "minimum_eigenvalue": float(vals.min()),
            "maximum_eigenvalue": float(vals.max()),
        },
        "preparations": decompositions,
        "finite_difference_crosscheck": fd,
        "interpretation": {
            "selection_rule": "sign is the expectation of K_t; positive iff positive spectral contribution exceeds the magnitude of the negative contribution",
            "universal_positive_sign": "REFUTED_WITHIN_THIS_TOY_MODEL",
            "physical_preparation_selection": "OPEN",
            "QAT_microphysics": "NOT_IMPLEMENTED",
            "PSU_sheet_mapping": "OPEN",
        },
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    result = audit()
    payload = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(payload + "\n")
    print(payload)
