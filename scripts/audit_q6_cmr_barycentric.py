#!/usr/bin/env python3
"""Authentic CMR barycentric incidence transport for Q6 FEEC.

T_{f,e} = Hol( gamma_{b(e) -> b(f)} ), path inside face f:
  mid(e) --half-link--> canonical tail vertex
       --boundary path--> face base vertex
       --radial (flat interior)--> face barycenter.

Gauge is defined AT BARYCENTERS (CMR fiber picture):
  g_{b(edge)}  = exp(i (chi_tail + chi_head)/2)
  g_{b(face)}  = exp(i mean_{corners} chi)
so half-link factors telescope against barycentric gauges.
This is the candidate that may reconcile gauge covariance with
antipodal equivariance — tested, not assumed.

Tests: U=1 reduction, flat nilpotence, gauge covariance with
barycentric G_k, monomial S2 matching.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import (
    Setup, build_index, J_matrices, covariant_d0)
from scripts.audit_q6_dirac_index import rand_config
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_covariant_hodge import gauge_transform_phases
from scripts.audit_q6_feec_intertwiner_d1 import (
    solve_phi1, monomial_match)

PI = np.pi


def face_cycle_data(S, face):
    ints = [S.vmap[S.vidx[v]] for v in face]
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
    return V, cyc


def covariant_d1_bary(S, phases):
    """T_{f,e_j} = exp(i t_j):
    t_j = (transport mid(e_j) -> tail(e_j))  [half-link]
        + (transport tail -> face base V0 along boundary)
        + 0  [flat radial to barycenter].
    mid->tail: if edge forward in cycle (td=+1), midpoint is
    u_j/2 BEFORE tail?  tail=V_j for td=+1: mid->tail along
    traversal = +u_j/2; for td=-1 tail=V_{j+1}: mid->tail =
    -(u_j/2) reversed -> use -u_j/2?  We parametrize by the
    canonical tail vertex: phase from midpoint to tail =
    +phi_j/2 if tail is the cycle-head... define via oriented
    canonical edge phase phi_j=phases[ax,tl] (tl->hd):
    midpoint->tail = -phi_j/2 ; midpoint->head = +phi_j/2."""
    DU = np.zeros((S.nf, S.ne), dtype=complex)
    for fi, face in enumerate(S.c.faces):
        V, cyc = face_cycle_data(S, face)
        u = [td * phases[ax, tl] for ax, tl, td in cyc]
        pref = [0.0]
        for x in u:
            pref.append(pref[-1] + x)
        base = V[0]
        # vertex position index in cycle V0..V3
        vpos = {v: j for j, v in enumerate(V)}
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            phi_j = phases[ax, tl]          # canonical tail->head
            # midpoint -> canonical tail = -phi_j/2
            half = -0.5 * phi_j
            # boundary transport tail -> base V0 along cycle:
            # tail vertex is V[j] if td=+1 else V[j+1]
            tail_v = V[j] if td == +1 else V[(j + 1) % 4]
            tp = vpos[tail_v]
            # oriented phase sum from V0 to vertex at position tp
            # = pref[tp] (edges 0..tp-1)
            t = half + pref[tp]
            t = (t + PI) % (2 * PI) - PI
            sgn = int(S.d1[fi, ei])
            DU[fi, ei] = sgn * np.exp(1j * t)
    return DU


def bary_gauges(S, fkeys, cells, chi):
    """Barycentric gauge factors g_{b(cell)}^{-1}?  We need the
    convention matching cochain transform alpha -> g_bary alpha.
    From d0: psi'_v = g_v^{-1} psi_v and edge factor g_t^{-1};
    generalize: k-cochain factor = g_{barycenter}^{-1}.
    For edge: g_mid = exp(i(chi_t+chi_h)/2) -> factor = its -1.
    For face: g_center = exp(i mean corners chi)."""
    ge = np.zeros(S.ne, dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        ge[ei] = np.exp(-0.5j * (chi[tl] + chi[hd]))
    gf = np.zeros(S.nf, dtype=complex)
    for fi, (i, j, v) in enumerate(fkeys):
        corners = [v, v ^ (1 << i), v ^ (1 << j),
                   v ^ (1 << i) ^ (1 << j)]
        gf[fi] = np.exp(-1j * np.mean([chi[c] for c in corners]))
    return ge, gf


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    rng = np.random.default_rng(41)
    mask = S.edge_mask()
    ph = rand_config(rng, S)
    ph_p = sigma_pullback(S, ph, -1.0)
    out = {}

    d1b = covariant_d1_bary(S, ph)
    d1bp = covariant_d1_bary(S, ph_p)
    d0z = covariant_d0(S, np.zeros((6, 64)))
    d1b0 = covariant_d1_bary(S, np.zeros((6, 64)))

    out["U1_reduction"] = float(np.linalg.norm(d1b0 - np.asarray(S.d1)))
    out["flat_nilpotence"] = float(np.linalg.norm(d1b0 @ d0z))
    out["sparsity_same"] = bool(np.array_equal(
        np.abs(d1b) > 1e-12, np.abs(covariant_d1_import(S, ph)) > 1e-12))

    # gauge covariance with BARYCENTRIC gauges:
    # d1^{gU} =? G2_bary d1^U G1_bary^{-1}
    chi = rng.uniform(-PI, PI, 64)
    ph_g = gauge_transform_phases(ph, chi) * mask
    d1g = covariant_d1_bary(S, ph_g)
    ge, gf = bary_gauges(S, fkeys, cells, chi)
    G2b = np.diag(gf)
    G1b = np.diag(ge)
    out["gauge_cov_bary"] = float(np.linalg.norm(
        d1g - G2b @ d1b @ G1b.conj().T) / np.linalg.norm(d1g))
    # also vertex-based for comparison
    G2v = np.diag([np.exp(-1j * chi[v]) for (i, j, v) in fkeys])
    out["gauge_cov_vertexface"] = float(np.linalg.norm(
        d1g - G2v @ d1b @ G1b.conj().T) / np.linalg.norm(d1g))

    # monomial matching
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    T1 = d1bp @ S1
    perm2, ph2, err2 = monomial_match(T1, d1b)
    out["monomial_S2"] = perm2 is not None
    out["match_residual"] = None if err2 == float("inf") \
        else float(err2)
    return out


def covariant_d1_import(S, ph):
    from scripts.audit_q6_dirac_index import covariant_d1
    return covariant_d1(S, ph)


def main():
    result = run()
    out = Path("audits/Q6_CMR_BARYCENTRIC.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
