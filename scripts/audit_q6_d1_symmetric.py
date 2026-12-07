#!/usr/bin/env python3
"""Symmetric-transport covariant d1 and monomial S2 matching.

covariant_d1_sym: transport to edge MIDPOINT along the face
boundary cycle:  T_j = pref[j] + u_j/2  (oriented phases).
Optional W_f^{wexp} factor per boundary-edge position keeps the
operator gauge-covariant (W_f is gauge-invariant).

Tests:
  G  U(1) gauge covariance of full Hodge-Dirac with d1_sym
     (midpoint half-edge term may break telescoping -> check);
  N  d1_sym d0U = 0 on flat connection;
  M  monomial row-matching for S2 = Pi2 Phi2 J2 against
     d1^{sigma*U}_sym S1  (S1 certified);
  O  if matching fails: residual holonomy certificate.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import (
    Setup, build_index, J_matrices, covariant_d0)
from scripts.audit_q6_dirac_index import (
    covariant_d1, rand_config)
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_covariant_hodge import (
    lumped_masses, gauge_transform_phases, G1_edge)
from scripts.audit_q6_feec_intertwiner_d1 import (
    solve_phi1, monomial_match)

PI = np.pi


def covariant_d1_sym(S, phases, wexp=0.0):
    """Midpoint transport.  wexp: exponent of W_f applied to the
    j-th boundary edge as W_f^{wexp*(j-1.5)} (antisymmetric under
    cycle reversal for wexp!=0)."""
    DU = np.zeros((S.nf, S.ne), dtype=complex)
    for fi, face in enumerate(S.c.faces):
        ints = [S.vmap[S.vidx[v]] for v in face]
        # reuse face_cycle logic inline (imported name unavailable)
        corners = sorted(set(ints))
        u_or = 0
        for x in corners:
            u_or |= x
        inter = corners[0]
        for x in corners[1:]:
            inter &= x
        axes = [i for i in range(6)
                if ((u_or >> i) & 1) and not ((inter >> i) & 1)]
        a_ax, b_ax = axes
        base = min(corners, key=lambda x: ((x >> a_ax) & 1)
                   + ((x >> b_ax) & 1))
        V = [base, base ^ (1 << a_ax),
             base ^ (1 << a_ax) ^ (1 << b_ax), base ^ (1 << b_ax)]
        cyc = []
        for j in range(4):
            x, y = V[j], V[(j + 1) % 4]
            ax = a_ax if ((x ^ y) >> a_ax) & 1 else b_ax
            tl = x if ((x >> ax) & 1) == 0 else y
            cyc.append((ax, tl, +1 if x == tl else -1))
        u = [td * phases[ax, tl] for ax, tl, td in cyc]
        pref = [0.0]
        for x in u:
            pref.append(pref[-1] + x)
        Wf = np.exp(1j * pref[4])          # plaquette holonomy
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            # midpoint transport: pref[j] + u_j/2
            t = pref[j] + 0.5 * u[j]
            # optional W_f weighting antisymmetric in j
            t = t + wexp * (j - 1.5) * pref[4]
            sgn = int(S.d1[fi, ei])
            DU[fi, ei] = sgn * np.exp(1j * t)
    return DU


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    rng = np.random.default_rng(41)
    mask = S.edge_mask()
    ph = rand_config(rng, S)
    ph_p = sigma_pullback(S, ph, -1.0)
    out = {}

    for wexp in (0.0, 0.25, -0.25, 0.5):
        d1s = covariant_d1_sym(S, ph, wexp)
        d1sp = covariant_d1_sym(S, ph_p, wexp)
        d0U = covariant_d0(S, ph)
        # N: flat nilpotence
        flat = covariant_d1_sym(S, np.zeros((6, 64)), wexp)
        d0z = covariant_d0(S, np.zeros((6, 64)))
        nilp = float(np.linalg.norm(flat @ d0z))
        # sparsity same as d1
        sp = bool(np.array_equal(np.abs(d1s) > 1e-12,
                                 np.abs(covariant_d1(S, ph)) > 1e-12))
        # G: gauge covariance quick check on d1 block only:
        # d1^{gU} =? G2 d1^U G1^{-1}  (G2 face gauge g_b^-1,
        # G1 edge gauge g_t^-1)
        chi = rng.uniform(-PI, PI, 64)
        ph_g = gauge_transform_phases(ph, chi) * mask
        d1g = covariant_d1_sym(S, ph_g, wexp)
        G2 = np.diag([np.exp(-1j * chi[v]) for (i, j, v) in fkeys])
        G1 = G1_edge(S, chi)
        gcov = float(np.linalg.norm(
            d1g - G2 @ d1s @ G1.conj().T)
            / np.linalg.norm(d1g))
        # M: monomial matching
        # need S1: rebuild via solve_phi1 (needs Js,ph,ph_p)
        phi1 = solve_phi1(S, Js, ph, ph_p)
        S1 = np.diag(phi1) @ Js[1]
        T1 = d1sp @ S1
        perm2, ph2, err2 = monomial_match(T1, d1s)
        out[f"wexp={wexp}"] = {
            "flat_nilpotence": nilp,
            "sparsity_same": sp,
            "gauge_cov_d1": gcov,
            "monomial_match": perm2 is not None,
            "match_residual": None if err2 == float("inf")
            else float(err2),
        }
    return out


def main():
    result = run()
    out = Path("audits/Q6_D1_SYMMETRIC.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
