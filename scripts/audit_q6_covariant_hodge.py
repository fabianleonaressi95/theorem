#!/usr/bin/env python3
"""Covariant FEEC Hodge Laplacian with LUMPED (diagonal) masses.

Resolution of the E3 obstruction: consistent Whitney masses M_k
are not gauge-invariant under the cell-diagonal gauge action
G_k = diag(g_{ref(cell)}^{-1}), so A1^U built with them cannot
satisfy A1^{U'} = G1 A1^U G1†.  With lumped masses
M_k -> diag(M_k) the gauge factors are M-unitary and exact
covariance holds (verified ~1e-16 for pure gauge).

Tests:
  C1  [J1, A1l] = 0 at U=1 (grading survives lumping);
  C2  A1l^{g.U} = G1 A1l^U G1^{-1} for hot U + random gauge g;
  C3  antipode covariance J1 A1l^U J1 =? A1l^{sigma*U}
      (conj/plain pullback laws) on generic hot U;
  C4  [J1, A1l^U] on antipode-symmetric hot config — the money
      test: does the grading survive on symmetric backgrounds?
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_dirac_index import (
    Setup, covariant_d0, covariant_d1, J1_matrix, rand_config)
from scripts.audit_q6_clifford_graph_dirac import q6_bits
from scripts.audit_q6_gauge_transport_j1 import (
    sigma_pullback, vertex_potential_config)

PI = np.pi


def lumped_masses(S):
    M0i_l = np.diag(np.diag(S.M0i))
    M1l = np.diag(np.diag(S.M1))
    M2l = np.diag(np.diag(S.M2))
    return M0i_l, M1l, M2l


def A1_lumped(S, ph, masses):
    M0i_l, M1l, M2l = masses
    d0U = covariant_d0(S, ph)
    d1U = covariant_d1(S, ph)
    A = (M1l @ d0U @ M0i_l @ d0U.conj().T @ M1l
         + d1U.conj().T @ M2l @ d1U)
    return (A + A.conj().T) / 2


def gauge_transform_phases(ph, chi):
    """U'_{t->h} = g_h U g_t^{-1}: phases[a,v] += chi[v^a]-chi[v]."""
    bits = q6_bits()
    out = ph.copy()
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0:
                out[a, v] += chi[v ^ (1 << a)] - chi[v]
    return out


def G1_edge(S, chi):
    g = np.zeros(S.ne, dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        g[ei] = np.exp(-1j * chi[tl])
    return np.diag(g)


def run():
    S = Setup()
    rng = np.random.default_rng(31)
    mask = S.edge_mask()
    masses = lumped_masses(S)
    J = J1_matrix(S)
    zero = np.zeros((6, 64))
    res = {}

    # C1
    A0 = A1_lumped(S, zero, masses)
    res["c1_J1_A1l_U1"] = float(
        np.linalg.norm(J @ A0 - A0 @ J) / np.linalg.norm(A0))

    # C2: hot base + random gauge transform
    ph_hot = rand_config(rng, S)
    chi = rng.uniform(-PI, PI, 64)
    ph_g = gauge_transform_phases(ph_hot, chi) * mask
    AU = A1_lumped(S, ph_hot, masses)
    AG = A1_lumped(S, ph_g, masses)
    G1 = G1_edge(S, chi)
    res["c2_gauge_covariance"] = float(
        np.linalg.norm(AG - G1 @ AU @ G1.conj().T)
        / np.linalg.norm(AG))

    # C3: antipode covariance on generic hot
    res["c3_antipode"] = {}
    for sgn, tag in ((-1.0, "conj"), (+1.0, "plain")):
        ph_pull = sigma_pullback(S, ph_hot, sgn)
        AP = A1_lumped(S, ph_pull, masses)
        lhs = J @ AU @ J.T
        res["c3_antipode"][tag] = float(
            np.linalg.norm(lhs - AP) / np.linalg.norm(AU))

    # C4: symmetric config direct commutator (lumped)
    ph_sym = rand_config(rng, S, sym=True)
    AS = A1_lumped(S, ph_sym, masses)
    res["c4_sym_comm"] = float(
        np.linalg.norm(J @ AS - AS @ J) / np.linalg.norm(AS))
    # also antipode covariance on sym (should coincide if sigma*U=U)
    ph_pull = sigma_pullback(S, ph_sym, -1.0)
    d = np.abs(((ph_pull - ph_sym + PI) % (2 * PI)) - PI)
    res["c4_sym_phase_diff"] = float(d[mask.astype(bool)].max())
    AP = A1_lumped(S, ph_pull, masses)
    res["c4_sym_anti_cov"] = float(
        np.linalg.norm(J @ AS @ J.T - AP) / np.linalg.norm(AS))
    return res


def main():
    result = run()
    out = Path("audits/Q6_COVARIANT_HODGE_LUMPED.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
