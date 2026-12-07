#!/usr/bin/env python3
"""Antipodal FEEC intertwiner: recursive phase-dressed lift.

Finding (d0 block):  J1 d0^U J0 = diag(phi_e) d0^{sigma*U} with
phi_e = const * U_{sigma e}  (link variable on the image edge).
So S1 = Phi1 J1 with Phi1 diagonal connection-dependent phases —
the discrete analog of the Gamma_* factor in U_R = P_v x Gamma_*.

Recursion: given S_k = Phi_k J_k, the intertwining condition for
d_k is
    Phi_{k+1} J_{k+1} d_k^U = d_k^{sigma*U} Phi_k J_k
<=>  E_k Phi_k^{-1} = Phi_{k+1}^{-1} d_k^{sigma*U}
which holds iff E_k Phi_k^{-1} is constant on each row support
(row-phase).  Test per block k=0,1,2.

If all three close, S = (+)J0 + Phi-corrected J's gives
S d^U = d^{sigma*U} S and hence the Hodge-Dirac intertwining.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import (
    Setup, build_index, J_matrices, covariant_d0, covariant_d1,
    covariant_d2)
from scripts.audit_q6_dirac_index import rand_config
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback


def row_phases(E, R):
    """If E = diag(phi) R on the common support, return phi per
    row (phase).  Returns (phi array, max row-std residual)."""
    mask = (np.abs(E) > 1e-12) & (np.abs(R) > 1e-12)
    idx = np.argwhere(mask)
    phi = np.ones(E.shape[0], dtype=complex)
    worst = 0.0
    # group by row
    rows = {}
    for i, j in idx:
        rows.setdefault(i, []).append((j, E[i, j] / R[i, j]))
    for i, vals in rows.items():
        r0 = vals[0][1]
        phi[i] = r0 / abs(r0)
        dev = max(abs(v / r0 - 1.0) for _, v in vals)
        worst = max(worst, dev)
    return phi, worst


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    rng = np.random.default_rng(41)
    ph = rand_config(rng, S)
    ph_p = sigma_pullback(S, ph, -1.0)

    def dk(k, p):
        if k == 0:
            return covariant_d0(S, p)
        if k == 1:
            return covariant_d1(S, p)
        return covariant_d2(S, p, fidx, cells)

    res = {}
    # S_0 = J_0 (no correction needed at vertex level: test)
    Phi = [np.ones(S.nv, dtype=complex)]
    for k in range(3):
        dU = dk(k, ph)
        dP = dk(k, ph_p)
        # E_k = J_{k+1} d_k^U J_k^{-1}; want E_k = Phi_{k+1}^{-1} dP Phi_k
        Jk = Js[k]
        Jk1 = Js[k + 1]
        E = Jk1 @ dU @ Jk.T
        # right side candidate: dP @ diag(Phi_k)
        R = dP * Phi[k][None, :]
        phi_next, worst = row_phases(E, R)
        res[f"d{k}"] = {
            "row_phase_residual": float(worst),
            "n_rows": int(np.count_nonzero(np.abs(phi_next) > 0)),
        }
        # row_phases returns Phi_{k+1}^{-1}; store the phase itself
        Phi.append(np.conj(phi_next))
    return res, Phi


def main():
    result, _ = run()
    out = Path("audits/Q6_FEEC_INTERTWINER.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
