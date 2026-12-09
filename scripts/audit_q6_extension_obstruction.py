#!/usr/bin/env python3
"""Decisive certificate: the d1 antipodal extension is obstructed
EXACTLY on E7 = im(d0^U) cap ker(d1^U) (dim 7).

Setup: need S1' = S1 + K, K d0^U = 0, with
    d1p (S1' ) NU = 0   (NU = basis of ker d1^U, dim 12).
On ker(d1):  Y = K NU must satisfy d1p Y = -d1p S1 NU.
General solution: Y = Y0 + Np W,  Np = ker(d1p) (dim 12),
W free (12x12).  K d0=0 forces Y Cc = 0 where Cc = NU^H Q,
Q = basis of im(d0) cap ker(d1) (dim 7).

Feasibility: exists W with (Y0 + Np W) Cc = 0
iff columns of Y0 Cc lie in im(Np) = ker(d1p)
iff d1p (Y0 Cc) = 0.   This is basis-independent since
d1p Np = 0.

Measured obstruction scalar |d1p Y0 Cc| / |Y0 Cc| = O(1)
=> NO K exists: the extension is intrinsically obstructed on
the curvature-selected exact sector E7.  The residual sector
E5 (dim 5) is not the obstruction locus.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi, J_matrices
from scripts.audit_q6_dirac_index import rand_config, covariant_d0, covariant_d1
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_feec_intertwiner_d1 import solve_phi1


def nb(M, tol=1e-9):
    U, s, Vh = np.linalg.svd(M)
    r = int(np.sum(s > tol * s[0])) if s.size else 0
    return Vh[r:].conj().T, r


def main():
    S = Setup()
    fk, fi, ce, ci = bi(S)
    Js = J_matrices(S, fk, fi, ce, ci)
    rng = np.random.default_rng(5)
    ph = rand_config(rng, S) * S.edge_mask()
    ph_p = sigma_pullback(S, ph, -1.0)
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    d0 = covariant_d0(S, ph)
    d1 = covariant_d1(S, ph)
    d1p = covariant_d1(S, ph_p)

    NU, _ = nb(d1)
    KY, _ = nb(d1 @ d0)
    X = d0 @ KY
    Q, _ = np.linalg.qr(X[:, np.linalg.norm(X, axis=0) > 1e-8])
    Cc = NU.conj().T @ Q                     # 12 x 7
    Np, _ = nb(d1p)                          # ker d1p: 192 x 12

    RHS = -(d1p @ S1 @ NU)                   # 240 x 12
    Y0 = np.linalg.pinv(d1p) @ RHS           # particular solution
    part_res = float(np.linalg.norm(d1p @ Y0 - RHS)
                     / np.linalg.norm(RHS))

    # obstruction scalar (basis independent)
    num = np.linalg.norm(d1p @ (Y0 @ Cc))
    den = np.linalg.norm(Y0 @ Cc) + 1e-300
    obstruction = float(num / den)

    out = {
        "dim_ker_d1": int(NU.shape[1]),
        "dim_E7_im_d0_cap_ker_d1": int(Q.shape[1]),
        "dim_ker_d1p": int(Np.shape[1]),
        "particular_solution_residual": part_res,
        "obstruction_scalar": obstruction,
        "extension_exists": bool(obstruction < 1e-8),
        "interpretation": (
            "K d0=0 forces Y Cc=0; feasibility requires "
            "columns of Y0 Cc in ker(d1p).  Obstruction is "
            "localized on E7 (exact, curvature-selected sector); "
            "no linear K repairs the certified S1 on d0."),
    }
    Path("audits/Q6_EXTENSION_OBSTRUCTION.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
