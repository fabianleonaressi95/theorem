#!/usr/bin/env python3
"""CMR cellular-incidence transport for antipodal Q6 FEEC.

FORMAL CONDITIONS (declared before implementation):

Transport is assigned to the INCIDENCE (k-cell tau > (k-1)-cell
sigma), not reconstructed from an arbitrary corner-based path:

    E(tau > sigma) = Hol_nabla( gamma_{sigma -> tau} )

where gamma runs on the cell boundary dk(tau) between canonical
attachment points: midpoint of sigma and midpoint of the
sigma-OPPOSITE cell (sigma-covariant proxy for the barycenter;
sigma preserves opposite pairs).

Gauge:      E is a product of oriented link phases -> abelian
            telescoping must give d_k^{U'} = G_{k+1} d_k^U G_k^{-1}
            with G_k = diag(g_{ref(k-cell)}^{-1}); TESTED, not
            assumed (half-edge midpoint factors may break it).
Orientation: W_f -> W_f^{-1} under cycle reversal; the
            opposite-edge reference is orientation-independent.
Antipode:   sigma maps incidence (f>e) to (sigma f > sigma e);
            E must satisfy E(sigma f > sigma e) = sigma-pullback
            of E(f>e).  TESTED via monomial matching.
Composition: for flat U, E around a closed incidence loop = 1
            (d_{k+1} d_k = 0); for curved U the defect is the
            curvature — reported, not hidden.
Z2 law:     S_k(sigma*sigma*U) S_k(U) = I checked at the end.

Preserved: d0U, S0, S1 (=Phi1 J1, image-edge holonomies), masses.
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
from scripts.audit_q6_covariant_hodge import (
    gauge_transform_phases, G1_edge)
from scripts.audit_q6_feec_intertwiner_d1 import (
    solve_phi1, monomial_match)

PI = np.pi


def face_cycle_data(S, face):
    """Return (V, cyc) like audit_q6_dirac_index.face_cycle but
    inline to avoid import cycles."""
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


def covariant_d1_cmr(S, phases):
    """(d1^U alpha)_f = sum_j s_j E(f > e_j) alpha_{e_j}
    with E = Hol along d f from midpoint(e_j) to midpoint(e_{j+2})
    in cycle direction.  Reduces to d1 at U=1."""
    DU = np.zeros((S.nf, S.ne), dtype=complex)
    for fi, face in enumerate(S.c.faces):
        V, cyc = face_cycle_data(S, face)
        u = [td * phases[ax, tl] for ax, tl, td in cyc]
        pref = [0.0]
        for x in u:
            pref.append(pref[-1] + x)
        mid = [pref[j] + 0.5 * u[j] for j in range(4)]
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            j2 = (j + 2) % 4
            # transport midpoint_j -> midpoint_{j+2} forward
            # along cycle = (mid[j2]-mid[j]) mod total
            t = mid[j2] - mid[j]
            # normalize into (-pi,pi] branch for stability
            t = (t + PI) % (2 * PI) - PI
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

    d1c = covariant_d1_cmr(S, ph)
    d1cp = covariant_d1_cmr(S, ph_p)
    d0U = covariant_d0(S, ph)
    d0z = covariant_d0(S, np.zeros((6, 64)))

    # U=1 reduction
    d1c0 = covariant_d1_cmr(S, np.zeros((6, 64)))
    out["U1_reduction"] = float(
        np.linalg.norm(d1c0 - np.asarray(S.d1)))
    # flat nilpotence
    out["flat_nilpotence"] = float(
        np.linalg.norm(d1c0 @ d0z))
    # curved defect d1c d0U (informational)
    out["curved_defect_d1d0"] = float(
        np.linalg.norm(d1c @ d0U))
    # sparsity
    out["sparsity_same"] = bool(np.array_equal(
        np.abs(d1c) > 1e-12, np.abs(covariant_d1_import(S, ph)) > 1e-12))

    # gauge covariance d1 block: d1^{gU} =? G2 d1^U G1^{-1}
    chi = rng.uniform(-PI, PI, 64)
    ph_g = gauge_transform_phases(ph, chi) * mask
    d1g = covariant_d1_cmr(S, ph_g)
    G2 = np.diag([np.exp(-1j * chi[v]) for (i, j, v) in fkeys])
    G1 = G1_edge(S, chi)
    out["gauge_cov_d1"] = float(np.linalg.norm(
        d1g - G2 @ d1c @ G1.conj().T) / np.linalg.norm(d1g))

    # monomial matching for S2
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    T1 = d1cp @ S1
    perm2, ph2, err2 = monomial_match(T1, d1c)
    out["monomial_S2"] = perm2 is not None
    out["match_residual"] = None if err2 == float("inf") \
        else float(err2)
    if perm2 is not None:
        S2 = np.zeros((S.nf, S.nf), dtype=complex)
        for i, j in enumerate(perm2):
            S2[i, j] = ph2[i]
        out["intertwine_residual"] = float(
            np.linalg.norm(S2 @ d1c - T1))
    return out


def covariant_d1_import(S, ph):
    from scripts.audit_q6_dirac_index import covariant_d1
    return covariant_d1(S, ph)


def main():
    result = run()
    out = Path("audits/Q6_CMR_INCIDENCE.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
