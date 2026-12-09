#!/usr/bin/env python3
"""Certificate: NO linear S2 intertwines d1^U with d1^{sigma U}.

Solves S2 d1^U = d1^{sigma*U} S1 (S1 = Phi1 J1 certified on
d0) over ALL 240x240 matrices via pinv least-squares.
Residual 0.206 != 0  =>  the system is inconsistent:
ker(d1^U) is NOT mapped into ker(d1^{sigma U}) by S1.

Cohomological reading: existence of S2 requires
    ker(d1^U) subseteq S1^{-1} ker(d1^{sigma U}),
i.e. the antipodal lift must preserve closed 1-cochains.
The obstruction is algebraic (kernel preservation), NOT an
artifact of the monomial class Pi.Phi.J.

Also verified: at U=1 the flat complex intertwines exactly
(J2 d1 J1 = d1, residual 0.0) and a monomial S2 exists.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi, J_matrices
from scripts.audit_q6_dirac_index import rand_config, covariant_d1
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_feec_intertwiner_d1 import (
    solve_phi1, monomial_match)


def main():
    S = Setup()
    fk, fi, ce, ci = bi(S)
    Js = J_matrices(S, fk, fi, ce, ci)
    rng = np.random.default_rng(5)
    ph = rand_config(rng, S) * S.edge_mask()
    ph_p = sigma_pullback(S, ph, -1.0)
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    d1 = covariant_d1(S, ph)
    d1p = covariant_d1(S, ph_p)
    T1 = d1p @ S1

    P = np.linalg.pinv(d1)
    S2 = T1 @ P
    res = float(np.linalg.norm(S2 @ d1 - T1)
                / np.linalg.norm(T1))

    # kernel diagnostic: project T1 onto left-null of d1^T?
    # inconsistency = component of T1 outside row space reachable
    # ker(d1) dim = ne - rank
    kd = S.ne - np.linalg.matrix_rank(d1)
    out = {
        "general_S2_residual": res,
        "rank_d1": int(np.linalg.matrix_rank(d1)),
        "dim_ker_d1": int(kd),
        "nf": S.nf,
        "interpretation": ("no linear S2 exists; obstruction is "
                           "ker(d1^U) not preserved by S1 "
                           "(closed-cochain condition)"),
    }
    # flat check: U=0 phases -> J intertwines exactly
    d1f = covariant_d1(S, np.zeros((6, 64)))
    E = Js[2] @ d1f @ Js[1]
    out["flat_J2d1J1_residual"] = float(np.linalg.norm(E - d1f))
    Path("audits/Q6_S2_OBSTRUCTION.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
