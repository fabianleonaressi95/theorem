#!/usr/bin/env python3
"""Gauge transport of the antipodal grading J1.

Preliminary decisive tests before concluding J1 cannot be
gauge-covariant:

  T1  pure-gauge covariance of the covariant FEEC operator:
          A1^U =? G1 A1 G1^{-1}
      for U = gradient of vertex potential chi.  If this holds,
      the transported grading J1^g = G1 J1 G1^{-1} commutes with
      A1^U automatically: [J1^g, A1^U] = 0.

  T2  antipode covariance for arbitrary U:
          J1 A1^U J1^{-1} =? A1^{sigma*U}
      where sigma*U is the pullback of the link phases under the
      vertex antipode (candidate laws tested: sign/conjugate).
      For antipode-symmetric U this reduces to [J1,A1^U]=0.

  T3  on the symmetric hot config: residual of both laws.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_dirac_index import (
    Setup, gauged_A1, J1_matrix, rand_config, tv)
from scripts.audit_q6_clifford_graph_dirac import q6_bits

PI = np.pi


def vertex_potential_config(rng):
    chi = rng.uniform(-PI, PI, 64)
    bits = q6_bits()
    ph = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0:
                ph[a, v] = chi[v ^ (1 << a)] - chi[v]
    return ph, chi


def G1_candidates(S, chi):
    """Edge-diagonal gauge factors g_e = exp(i * f_e) for the
    1-cochain gauge transformation, several conventions."""
    g_head = np.zeros(S.ne, dtype=complex)
    g_tail = np.zeros(S.ne, dtype=complex)
    g_ratio = np.zeros(S.ne, dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        g_head[ei] = np.exp(1j * chi[hd])
        g_tail[ei] = np.exp(1j * chi[tl])
        g_ratio[ei] = np.exp(1j * (chi[hd] - chi[tl]))
    return {"g_head": np.diag(g_head),
            "g_tail": np.diag(g_tail),
            "g_ratio": np.diag(g_ratio),
            "g_tail_inv": np.diag(1.0 / g_tail),
            "g_head_inv": np.diag(1.0 / g_head)}


def sigma_pullback(S, ph, sign):
    """Pullback of edge phases under vertex antipode v->v^63.
    Image edge of (ax,tl,hd) is (ax, hd^63 tail-canonicalized).
    sign=-1 implements the conjugate-type law found for D_U."""
    out = np.zeros_like(ph)
    pos = {(ax, tl): ei for ei, (ax, tl, _) in enumerate(S.einfo)}
    for a in range(6):
        for v in range(64):
            if q6_bits()[v, a] == 1:
                continue
            hd = v ^ (1 << a)
            # image endpoints
            itl, ihd = v ^ 63, hd ^ 63
            itail = itl if ((itl >> a) & 1) == 0 else ihd
            out[a, itail] = sign * ph[a, v]
    return out


def run():
    S = Setup()
    rng = np.random.default_rng(7)
    mask = S.edge_mask()
    res = {}

    # ---------- T1: pure gauge ----------
    ph_pure, chi = vertex_potential_config(rng)
    ph_pure *= mask
    A0 = gauged_A1(S, np.zeros((6, 64)))
    AU = gauged_A1(S, ph_pure)
    J = J1_matrix(S)
    res["t1"] = {}
    for name, G in G1_candidates(S, chi).items():
        Ginv = G.conj().T
        cov = np.linalg.norm(AU - G @ A0 @ Ginv)
        Jg = G @ J @ Ginv
        comm = np.linalg.norm(Jg @ AU - AU @ Jg)
        res["t1"][name] = {
            "cov_residual": float(cov),
            "comm_Jg_A1U": float(comm),
            "comm_rel": float(comm / np.linalg.norm(AU)),
        }

    # ---------- T2: antipode covariance on random hot ----------
    ph_hot = rand_config(rng, S)
    AU_hot = gauged_A1(S, ph_hot)
    res["t2"] = {}
    for sgn, tag in ((-1.0, "conj"), (+1.0, "plain")):
        ph_pull = sigma_pullback(S, ph_hot, sgn)
        AU_pull = gauged_A1(S, ph_pull)
        lhs = J @ AU_hot @ J.T          # J real, J^2=I -> J^-1=J^T=J
        res["t2"][tag] = float(np.linalg.norm(lhs - AU_pull))
        res["t2"][tag + "_scale"] = float(np.linalg.norm(AU_hot))

    # ---------- T3: symmetric config ----------
    ph_sym = rand_config(rng, S, sym=True)
    AU_sym = gauged_A1(S, ph_sym)
    res["t3"] = {}
    for sgn, tag in ((-1.0, "conj"), (+1.0, "plain")):
        ph_pull = sigma_pullback(S, ph_sym, sgn)
        # is ph_pull == ph_sym (possibly up to sign convention)?
        diff = np.abs(((ph_pull - ph_sym + PI) % (2 * PI)) - PI)
        diff = diff[mask.astype(bool)]
        AU_pull = gauged_A1(S, ph_pull)
        lhs = J @ AU_sym @ J.T
        res["t3"][tag] = {
            "phase_diff_max": float(diff.max()),
            "comm_residual": float(np.linalg.norm(lhs - AU_pull)),
            "comm_rel": float(np.linalg.norm(lhs - AU_pull)
                              / np.linalg.norm(AU_sym)),
            "direct_comm": float(np.linalg.norm(J @ AU_sym - AU_sym @ J)
                                 / np.linalg.norm(AU_sym)),
        }
    return res


def main():
    result = run()
    out = Path("audits/Q6_GAUGE_TRANSPORT_J1.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
