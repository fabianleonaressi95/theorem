#!/usr/bin/env python3
"""T192: gradient-barycenter susceptibility and polar duality on Q6.

Applies the T170/T171 exact law  dc/dtau = Sigma(tau) g  (barycenter
of exponentially tilted landmark weights) to the Q6 carrier and the
two polar caps, and tests whether the T191 curvature duality psi
(shell0 <-> shell7, same sign index) is compatible with the
barycenter response.

Questions:
  1. Law check: numeric dc/dtau vs Sigma g on cap0, cap7, full X.
  2. Cap covariances: eigenvalues, ratio Sigma7/Sigma0 vs (co/ci)^2.
  3. psi-compatibility: does Dpsi Sigma0 g = Sigma7 Dpsi g ?
     (Dpsi = (co/ci) I on the cap subspace -> predicted failure by
     factor (co/ci)^2, same pattern as torsion.)
  4. Per-shell anisotropy: sqrt eigenvalue ratios (hunt for sqrt3).
  5. tau-sweep: does sqrt(lambda_max/lambda_min) show a distinguished
     crossing at sqrt(3) for random gradients?

Outputs audits/Q6_BARYCENTER_DUALITY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import reconstruct_seed


def weights(P, tau, g):
    z = tau * (P @ g)
    z -= z.max()
    w = np.exp(z)
    return w / w.sum()


def bary(P, w):
    return (P * w[:, None]).sum(axis=0)


def covw(P, w):
    c = bary(P, w)
    D = P - c
    return (D * w[:, None]).T @ D


def run():
    X, _ = reconstruct_seed()
    cap0, cap7 = X[:8], X[56:]
    ci = float(np.abs(cap0[0, 0]))
    co = float(np.abs(cap7[0, 0]))
    c_ratio = co / ci

    rng = np.random.default_rng(192)

    # ---------- 1. law check ------------------------------------------
    law = {}
    for name, P in [("cap0", cap0), ("cap7", cap7), ("full", X)]:
        g = rng.normal(size=3)
        g /= np.linalg.norm(g)
        tau = 0.3
        h = 1e-6
        dc = (bary(P, weights(P, tau + h, g))
              - bary(P, weights(P, tau - h, g))) / (2 * h)
        Sg = covw(P, weights(P, tau, g)) @ g
        law[name] = {
            "rel_err": float(np.linalg.norm(dc - Sg)
                             / np.linalg.norm(Sg)),
        }

    # ---------- 2. cap covariances ------------------------------------
    def eig_report(P):
        S = covw(P, np.ones(len(P)) / len(P))
        lam, U = np.linalg.eigh(S)
        return {"eig": lam.tolist(), "U": U.tolist()}

    e0 = eig_report(cap0)
    e7 = eig_report(cap7)
    lam0 = np.array(e0["eig"])
    lam7 = np.array(e7["eig"])
    cap_cov = {
        "Sigma0_eig": e0["eig"], "Sigma7_eig": e7["eig"],
        "eig_ratio_7_over_0": (lam7 / lam0).tolist(),
        "predicted_(co/ci)^2": float(c_ratio ** 2),
        "isotropic": bool(np.allclose(lam0, lam0[0])
                          and np.allclose(lam7, lam7[0])),
    }

    # ---------- 3. psi compatibility ----------------------------------
    # psi maps cap0 vertex s -> cap7 vertex s; as a linear map on the
    # cap subspace Dpsi = c_ratio * I (positions scale by co/ci).
    # Test with several random g at several tau:
    compat = []
    for _ in range(8):
        g = rng.normal(size=3)
        g /= np.linalg.norm(g)
        for tau in (-1.0, -0.3, 0.3, 1.0):
            w0 = weights(cap0, tau, g)
            # same physical gradient expressed on cap7: vertex s->s,
            # positions scaled by c_ratio, so use g/c_ratio? Test the
            # direct condition Dpsi Sigma0 g ?= Sigma7 Dpsi g with
            # Dpsi = c_ratio I:
            lhs = c_ratio * (covw(cap0, w0) @ g)
            # cap7 weight with gradient g (same direction):
            w7 = weights(cap7, tau, g)
            rhs = covw(cap7, w7) @ (c_ratio * g)
            compat.append({
                "tau": tau,
                "lhs_norm": float(np.linalg.norm(lhs)),
                "rhs_norm": float(np.linalg.norm(rhs)),
                "rel_diff": float(np.linalg.norm(lhs - rhs)
                                  / max(np.linalg.norm(rhs), 1e-12)),
            })
    rel_diffs = [c["rel_diff"] for c in compat]

    # ---------- 4. per-shell anisotropy -------------------------------
    shells = []
    for k in range(8):
        P = X[8 * k:8 * k + 8]
        S = covw(P, np.ones(8) / 8)
        lam = np.linalg.eigvalsh(S)
        shells.append({
            "shell": k,
            "eig": [float(x) for x in lam],
            "sqrt_ratios": [float(np.sqrt(lam[i] / lam[0]))
                            for i in range(3)],
        })

    # ---------- 5. tau-sweep sqrt3 crossings ---------------------------
    crossings = []
    for _ in range(6):
        g = rng.normal(size=3)
        g /= np.linalg.norm(g)
        taus = np.linspace(-3, 3, 121)
        ratios = []
        for tau in taus:
            w = weights(X, tau, g)
            lam = np.linalg.eigvalsh(covw(X, w))
            ratios.append(float(np.sqrt(lam[-1] / max(lam[0], 1e-15))))
        ratios = np.array(ratios)
        # crossings of sqrt(3)
        s3 = np.sqrt(3.0)
        idx = np.where(np.diff(np.sign(ratios - s3)))[0]
        crossings.append({
            "g": g.tolist(),
            "n_crossings": int(len(idx)),
            "crossing_taus": [float(taus[i]) for i in idx],
            "ratio_at_tau0": float(ratios[60]),
            "ratio_max": float(ratios.max()),
        })

    out = {
        "construction": "T192 barycenter susceptibility + polar "
                        "duality compatibility",
        "law_check": law,
        "cap_covariance": cap_cov,
        "psi_compatibility": {
            "n_tests": len(compat),
            "rel_diff_mean": float(np.mean(rel_diffs)),
            "rel_diff_max": float(np.max(rel_diffs)),
            "predicted_factor_(co/ci)^2": float(c_ratio ** 2),
            "note": "Dpsi = (co/ci) I; compatibility requires "
                    "Sigma7 = (co/ci) Sigma0 but actual "
                    "Sigma7 = (co/ci)^2 Sigma0 -> broken by c_ratio",
        },
        "per_shell": shells,
        "sqrt3_sweep": crossings,
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_BARYCENTER_DUALITY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:5500])


if __name__ == "__main__":
    run()
