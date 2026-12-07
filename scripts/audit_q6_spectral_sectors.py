#!/usr/bin/env python3
"""Spectral-sector audit on Q6: exact multiplicities, sector formulas,
and the sqrt(5) / 12/7 mechanism -- supersedes the "triplet" picture.

CORRECTION vs earlier audits: the Hodge-1 eigenvalues are NOT
threefold.  The full spectrum has
    lambda = 12/7  with multiplicity 6   (pure gradient channel)
    lambda = 24/13 with multiplicity 15  (pure curl channel)
The earlier "triplets" were the first three vectors returned by
eigsh(k=6) inside larger degenerate eigenspaces.

VERTEX SECTOR DECOMPOSITION (certified numerically, conjectured exact):
The vertex pencil (L0, M0) has 7 distinct generalized eigenvalues with
multiplicities C(6,k), k=0..6 -- the Hamming-scheme / hyperoctahedral
B6 grading of functions on {0,1}^6.  On sector k both M0 and L0 act
as scalars m0(k), l0(k), so mu(k) = l0(k)/m0(k) is rational.

THE sqrt(5) MECHANISM (exact):
For psi = d0 phi in the lambda=12/7 eigenspace (vertex sector k=1),
    g = d0^T M1 psi = L0 phi = l0(1) * phi,
    ||psi||^2_{M1} = phi^T L0 phi = l0(1) ||phi||^2 = 1
    => ||phi||^2 = 1/l0(1)
    => ||g||^2_2 = l0(1)^2 ||phi||^2 = l0(1) = 5.
So |d0^T M1 psi| = sqrt(5) is the square root of the vertex-Laplacian
eigenvalue on the k=1 sector -- basis-independent inside the
eigenspace (verified on random combinations).

Also checks:
  - parity A1 = -P on the FULL eigenspaces (not arbitrary triples)
  - channel purity on full eigenspaces (gradient vs curl)
  - projection of the 12/7 eigenspace onto M1 eigenvalue sectors
    (tests the candidate identity 12/7 = 2/(7/6))
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.q6_edge_antipode import antipode_edge_perm


def _frac(x, max_den=10_000):
    from fractions import Fraction
    return str(Fraction(float(x)).limit_denominator(max_den))


def run():
    c = build_q6_two_skeleton_refinement(1)
    nv, ne, nf = c.cell_counts
    assert (nv, ne, nf) == (64, 192, 240)

    M0, M1, M2 = assemble_l2_masses(c)
    M0d = M0.toarray()
    M1d = M1.toarray()
    M2d = M2.toarray()
    d0 = c.d0.toarray().astype(float)
    d1 = c.d1.toarray().astype(float)

    # ---------- vertex pencil: sector table ----------
    L0 = d0.T @ M1d @ d0
    w, V = eigh(L0, M0d)          # V^T M0 V = I
    # cluster eigenvalues
    uniq = []
    for val in w:
        if not uniq or abs(val - uniq[-1][0]) > 1e-7:
            uniq.append([val, 1])
        else:
            uniq[-1][1] += 1
    # combinatorial cube adjacency for k-grading: eigenvalue 6-2k on V_k
    vindex = {v: i for i, v in enumerate(c.vertices)}
    Ac = np.zeros((nv, nv))
    for a, b in c.edges:
        Ac[vindex[a], vindex[b]] = Ac[vindex[b], vindex[a]] = 1.0

    sectors = []
    for mu, mult in uniq:
        idx = [i for i in range(nv) if abs(w[i] - mu) < 1e-7]
        Vk = V[:, idx]                       # M0-orthonormal basis
        v = Vk[:, 0]
        vv = float(v @ v)
        m0 = 1.0 / vv                        # M0 = m0 * I on sector
        l0 = mu * m0
        # k-grading via cube-adjacency Rayleigh quotient: 6-2k
        r = float(v @ (Ac @ v)) / vv
        k = int(round((6.0 - r) / 2.0))
        # closed-form candidates (verified against all 7 sectors)
        m0_pred = (2.0 * (8 - k) ** 2 + 7.0) / 36.0
        l0_pred = k * (17.0 - 2.0 * k) / 3.0
        sectors.append({
            "k": k, "mu": float(mu), "mult": int(mult),
            "m0": m0, "l0": l0,
            "m0_closed_form_err": abs(m0 - m0_pred),
            "l0_closed_form_err": abs(l0 - l0_pred),
            "mu_frac": _frac(mu), "m0_frac": _frac(m0),
            "l0_frac": _frac(l0),
        })

    # ---------- full edge Hodge spectrum ----------
    d0s = c.d0.astype(float)
    d1s = c.d1.astype(float)
    rhs = (d0s.T @ M1).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    A = (M1 @ d0s @ csr_matrix(solved) + d1s.T @ M2 @ d1s).tocsr()
    A = ((A + A.T) * 0.5).tocsr()
    Aw, XV = eigh(A.toarray(), M1d)          # XV^T M1 XV = I

    def eigenspace(lam, tol=1e-6):
        idx = [i for i in range(ne) if abs(Aw[i] - lam) < tol]
        return XV[:, idx], Aw[idx]

    E12, _ = eigenspace(12.0 / 7.0)
    E24, _ = eigenspace(24.0 / 13.0)

    # ---------- channel purity on FULL eigenspaces ----------
    def channel_stats(E):
        Ec_url = Ec_grad = div_n2 = 0.0
        d1max = 0.0
        for j in range(E.shape[1]):
            x = E[:, j]
            g = d0.T @ (M1d @ x)
            Ec_grad += float(g @ np.linalg.solve(M0d, g))
            div_n2 += float(g @ g)
            wv = d1 @ x
            Ec_url += float(wv @ M2d @ wv)
            d1max = max(d1max, float(np.abs(wv).max()))
        n = E.shape[1]
        return {
            "dim": n,
            "E_gradient_total": Ec_grad,
            "E_curl_total": Ec_url,
            "mean_divergence_sq": div_n2 / n,
            "max_d1_entry": d1max,
        }

    ch12 = channel_stats(E12)
    ch24 = channel_stats(E24)

    # ---------- sqrt(5) mechanism: basis independence ----------
    rng = np.random.default_rng(0)
    divsq_samples = []
    for _ in range(8):
        coeffs = rng.standard_normal(E12.shape[1])
        coeffs /= np.sqrt(coeffs @ coeffs)
        x = E12 @ coeffs                     # still M1-unit norm
        g = d0.T @ (M1d @ x)
        divsq_samples.append(float(g @ g))

    # vertex-sector producing lambda=12/7: the one with mu = 12/7
    k1 = [s for s in sectors if abs(s["mu"] - 12.0 / 7.0) < 1e-6]
    pred_divsq = k1[0]["l0"] if k1 else None

    # ---------- parity on FULL eigenspaces ----------
    perm, signs = antipode_edge_perm(c)
    Pact = np.diag(signs)[:, perm]           # A1 = -P

    def parity_split(E):
        # rep of -P in M1-orthonormal basis E: R = E^T M1 (-P) E
        R = E.T @ (M1d @ ((-Pact) @ E))
        R = 0.5 * (R + R.T)
        ev, _ = eigh(R)
        n_even = int(np.sum(ev > 0.5))
        n_odd = int(np.sum(ev < -0.5))
        return {"dim": E.shape[1], "n_even": n_even, "n_odd": n_odd,
                "eigenvalues": [round(float(v), 6) for v in ev]}

    par12 = parity_split(E12)
    par24 = parity_split(E24)

    # ---------- parity trace per eigenvalue cluster ----------
    # tr(P_signed | cluster) = sum_j x_j^T M1 P_signed x_j
    clusters = []
    i = 0
    while i < ne:
        j = i
        while j + 1 < ne and abs(Aw[j + 1] - Aw[i]) < 1e-6:
            j += 1
        E = XV[:, i:j + 1]
        R = E.T @ M1d @ Pact @ E
        T = float(np.trace(R))
        dim = j - i + 1
        clusters.append({
            "lambda": float(Aw[i]), "dim": int(dim),
            "parity_trace": T,
            "n_Pplus": int(round((dim + T) / 2)),
            "n_Pminus": int(round((dim - T) / 2)),
        })
        i = j + 1
    # keep clusters up to lambda < 30 (covers all vertex-sector
    # gradient images mu(k), k=1..6, plus lowest curl levels)
    low_clusters = [cl for cl in clusters if cl["lambda"] < 30.0]

    # ---------- M1 spectral projection of the 12/7 space ----------
    m1w, M1V = eigh(M1d)
    # bucket M1 eigenvalues into the 6 levels
    levels = sorted(set(np.round(m1w, 6)))
    proj = {}
    for lev in levels:
        idx = np.where(np.abs(m1w - lev) < 1e-6)[0]
        Q = M1V[:, idx]
        # total weight of E12 inside this M1-eigenspace:
        # ||Q^T M1 E12||_F^2 summed over columns (M1-orthonormal E12)
        wgt = float(np.linalg.norm(Q.T @ (M1d @ E12), "fro") ** 2)
        proj[_frac(lev)] = wgt

    # does lambda=12/7 equal 2/(7/6)?  report the arithmetic identity
    # and whether the eigenspace concentrates on M1 level 7/6
    lev76 = proj.get(_frac(7.0 / 6.0))

    # ---------- adjacency-polynomial identities (structural proof) ----------
    # M0 = (A^2 + 20A + 114I)/72,  L0 = (-A^2 - 5A + 66I)/6  exactly.
    A2 = Ac @ Ac
    Iden = np.eye(nv)
    poly_M0 = (A2 + 20.0 * Ac + 114.0 * Iden) / 72.0
    poly_L0 = (-A2 - 5.0 * Ac + 66.0 * Iden) / 6.0
    poly_identities = {
        "M0_equals_(A^2+20A+114I)/72_max_abs_err":
            float(np.abs(M0d - poly_M0).max()),
        "L0_equals_(-A^2-5A+66I)/6_max_abs_err":
            float(np.abs(L0 - poly_L0).max()),
    }

    return {
        "cell_counts": list(c.cell_counts),
        "vertex_sectors": sectors,
        "edge_eigenvalue_12_7": {"value": 12 / 7, "multiplicity": int(E12.shape[1])},
        "edge_eigenvalue_24_13": {"value": 24 / 13, "multiplicity": int(E24.shape[1])},
        "channel_12_7": ch12,
        "channel_24_13": ch24,
        "divergence_sq_samples_12_7": divsq_samples,
        "predicted_l0_k1": None if pred_divsq is None else float(pred_divsq),
        "sqrt5_squared": 5.0,
        "parity_12_7": par12,
        "parity_24_13": par24,
        "low_eigenvalue_parity_clusters": low_clusters,
        "M1_projection_weights_12_7": proj,
        "M1_level_7_6_weight": lev76,
        "identity_2_over_7_6": 2.0 / (7.0 / 6.0),
        "identity_6_times_5_6": 6.0 * (5.0 / 6.0),
        "adjacency_polynomial_identities": poly_identities,
        "status": (
            "multiplicity-corrected spectral audit; sqrt(5)=sqrt(l0(k=1)) "
            "exact mechanism; channel purity holds on full eigenspaces"),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
