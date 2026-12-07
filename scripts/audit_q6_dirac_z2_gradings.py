"""Z2 gradings of the Q6 Clifford graph Dirac operator D_Q6.

On the 512-dim space C^64 (vertices) x C^8 (Cl(6) spinor):
  D_Q6 = (1/2) sum_i K_i (x) Gamma_i,  K_i = oriented partial shift.

Three independent involutions, all ANTICOMMUTING with D_Q6
({O,D}=0 exactly):
  O1 = P_v (x) I    vertex antipode v -> 1-v  (the J0/J1 lift)
  O2 = G_v (x) I    Hamming weight parity diag((-1)^|x|)
  O3 = I    (x) G_* spinor chirality Gamma_* of T149
while O1*O2 COMMUTES with D (bosonic product).

This is the fermionic-side analogue of the edge-space grading J1:
J1 commutes with the Hodge operator A1 (bosonic Laplacian-type),
while its vertex shadow P_v anticommutes with D_Q6 — the
chirality-type role. Which factor of C_RL = gamma^5 (x) tau_3
this corresponds to remains OPEN (needs the Lorentzian frame).
"""
from __future__ import annotations

import numpy as np

from scripts.audit_q6_clifford_graph_dirac import (
    graph_dirac, chirality, gamma6, q6_bits)


def run():
    D = graph_dirac()
    gs = chirality(gamma6())
    bits = q6_bits()
    Pv = np.zeros((64, 64))
    for v in range(64):
        Pv[(~v) & 63, v] = 1.0
    gv = np.array([1.0 if bin(v).count("1") % 2 == 0 else -1.0
                   for v in range(64)])
    Gv = np.diag(gv)
    I8, I64 = np.eye(8), np.eye(64)
    ops = {
        "P_v_antipode": np.kron(Pv, I8),
        "G_v_weight_parity": np.kron(Gv, I8),
        "Gamma_star_chirality": np.kron(I64, gs),
    }
    out = {}
    for nm, O in ops.items():
        out[nm] = {
            "commutator_norm": float(np.linalg.norm(O @ D - D @ O)),
            "anticommutator_norm": float(np.linalg.norm(O @ D + D @ O)),
        }
    prod = ops["P_v_antipode"] @ ops["G_v_weight_parity"]
    out["P_v_times_G_v"] = {
        "commutator_norm": float(np.linalg.norm(prod @ D - D @ prod)),
    }
    # also: vertex parity vs antipode commute? (6 even => yes)
    out["Pv_Gv_commute"] = float(np.linalg.norm(Pv @ Gv - Gv @ Pv))
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=1))
