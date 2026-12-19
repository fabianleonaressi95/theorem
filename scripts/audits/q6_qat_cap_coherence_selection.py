#!/usr/bin/env python3
"""Audit whether cap support alone selects the sign of Q6 response."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audits.q6_qat_response_operator import A, ANTIPODE, N, TIME, response_operator

def cap_states():
    indices = np.flatnonzero(A != 0)
    psi = np.zeros(N, dtype=complex)
    psi[indices] = 1.0 / np.sqrt(len(indices))
    rho = np.zeros((N, N), dtype=complex)
    rho[indices, indices] = 1.0 / len(indices)
    return psi, rho

def audit():
    k = response_operator(t=TIME)
    psi, rho0 = cap_states()
    rho1 = np.outer(psi, psi.conj())
    grid = []
    for gamma in (0.0, 0.25, 0.5, 0.75, 1.0):
        rho = (1.0-gamma)*rho0 + gamma*rho1
        grid.append({"gamma": gamma, "trace": float(np.trace(rho).real),
                     "minimum_eigenvalue": float(np.linalg.eigvalsh(rho).min()),
                     "response": float(np.trace(rho @ k).real)})
    even = np.zeros((N, N//2)); odd = np.zeros((N, N//2))
    for j, v in enumerate(range(N//2)):
        even[v,j] = even[v ^ ANTIPODE,j] = 1/np.sqrt(2)
        odd[v,j] = 1/np.sqrt(2); odd[v ^ ANTIPODE,j] = -1/np.sqrt(2)
    parity = {}
    for name, basis in (("even", even), ("odd", odd)):
        vals = np.linalg.eigvalsh(basis.T @ k @ basis)
        parity[name] = {"positive": int(np.sum(vals > 1e-8)),
                        "negative": int(np.sum(vals < -1e-8)),
                        "near_zero": int(np.sum(np.abs(vals) <= 1e-8))}
    cap = np.flatnonzero(A != 0)
    return {
        "model": "Q6 magnetic-adjacency linear-response toy model",
        "time": TIME, "cap_support_size": int(len(cap)),
        "maxent_cap_mixed_response": float(np.trace(rho0 @ k).real),
        "uniform_cap_pure_response": float(np.vdot(psi, k @ psi).real),
        "max_abs_cap_diagonal_of_K": float(np.max(np.abs(np.diag(k)[cap]))),
        "parity_spectrum": parity, "coherence_interpolation": grid,
        "interpretation": {
            "cap_support_alone_selects_positive_sign": False,
            "max_entropy_cap_state": "zero response",
            "pure_uniform_cap_state": "positive response in this toy model",
            "physical_coherence_source": "OPEN",
            "PSU_sheet_mapping": "OPEN", "QAT_microphysics": "NOT_IMPLEMENTED"
        }
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    result = audit()
    payload = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    print(payload)
