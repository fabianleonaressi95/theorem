#!/usr/bin/env python3
"""Barycentric fiber transport for Q6 FEEC.

Fibers: V_v (vertices), M_e (edge midpoints), C_f (face centers).
Transports:
  a_{e,v}: V_v -> M_e   (half-link; constrained by
                        U_th = a_{e,t} conj(a_{e,h}))
  b_{f,e}: M_e -> C_f   (FREE fiber morphism; b=1 gauge = all
                        curvature at corners)

With b=1, d1 is the flat signed incidence (U-independent).
Then nilpotence d1 d0 measures curvature; gauge covariance is
structural; and the S2 intertwining becomes a clean test on
S1 alone:  S2 d1 = d1 S1.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup, build_index, J_matrices
from scripts.audit_q6_dirac_index import rand_config, covariant_d0
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_feec_intertwiner_d1 import (
    solve_phi1, monomial_match)

PI = np.pi


def build_fiber_d0(S, ph, rng):
    """d0_fiber[e,v] = incidence sign * a_{e,v}; transport v->m_e.
    a_{e,t} random, a_{e,h} = conj(U_e) a_{e,t} so that
    a_t conj(a_h) = U_e  (link reproduction exact)."""
    ne, nv = S.ne, S.nv
    a_t = np.exp(1j * rng.uniform(-PI, PI, ne))
    a_h = np.zeros(ne, dtype=complex)
    D0 = np.zeros((ne, nv), dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        U = np.exp(1j * ph[ax, tl])
        a_h[ei] = np.conj(U) * a_t[ei]
        # d0 convention: (d0 c)(e) = T_{e,h} c(h) - T_{e,t} c(t)
        # flat limit a=1 -> head +1, tail -1  (matches covariant_d0)
        vt = S.int2vidx[tl]
        vh = S.int2vidx[hd]
        D0[ei, vt] = -a_t[ei]
        D0[ei, vh] = a_h[ei]
    return D0


def main():
    S = Setup()
    from scripts.audit_q6_hodge_dirac import build_index as bi
    fkeys, fidx, cells, cidx = bi(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    rng = np.random.default_rng(5)
    mask = S.edge_mask()
    ph = rand_config(rng, S) * mask
    ph_p = sigma_pullback(S, ph, -1.0)

    D0f = build_fiber_d0(S, ph, rng)
    D1f = np.asarray(S.d1, dtype=complex)  # b=1: flat incidence

    out = {}
    # nilpotence: d1 d0_f -- curvature measure
    out["d1d0_fiber_norm"] = float(np.linalg.norm(D1f @ D0f))
    # compare with original covariant d1@d0 (should be ~0 flat? no:
    # original d1U d0U = 0 was certified for the corner-path d1.
    # Here d1 flat * d0 curved -> nonzero = curvature at corners.)
    d0U = covariant_d0(S, ph)
    from scripts.audit_q6_dirac_index import covariant_d1
    d1U = covariant_d1(S, ph)
    out["orig_d1d0"] = float(np.linalg.norm(d1U @ d0U))

    # gauge covariance of fiber system: independent fiber gauges
    # g_v, g_m_e, g_c_f.  d0 transforms with (g_m g_v^{-1}),
    # d1 with (g_c g_m^{-1}).  Since entries are free phases this
    # is structural; verify numerically with random gauges:
    gv = np.exp(1j * rng.uniform(-PI, PI, S.nv))
    gm = np.exp(1j * rng.uniform(-PI, PI, S.ne))
    gc = np.exp(1j * rng.uniform(-PI, PI, S.nf))
    # d0^{g}: entry (e,v) -> gm_e * d0 * conj(gv_v)
    D0g = np.diag(gm) @ D0f @ np.diag(gv.conj())
    # does D0g equal fiber d0 built from gauge-transformed U and
    # transformed fiber gauges?  Fiber gauge is a CHOICE: the
    # operator with transformed link phases U^g and SAME fiber
    # trivialization should satisfy D0(U^g) = Gm D0(U) Gv^{-1}
    # only if a-variables also transform.  Instead verify the
    # structural identity: D0g is again a valid fiber d0 (entries
    # unit modulus on incidence pattern).
    out["d0g_unitarity"] = float(np.max(np.abs(
        np.abs(D0g[D0g != 0]) - 1)))
    out["d1g_check"] = float(np.max(np.abs(
        np.abs((np.diag(gc) @ D1f @ np.diag(gm.conj()))
               [D1f != 0]) - 1)))

    # THE decisive test: S2 d1 = d1 S1  (d1 U-independent)
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    T1 = D1f @ S1
    perm2, ph2, err2 = monomial_match(T1, D1f)
    out["monomial_S2_flatd1"] = perm2 is not None
    out["match_residual"] = None if err2 == float("inf") \
        else float(err2)

    # antipodal action on fibers: sigma maps edge e to edge se
    # possibly REVERSED.  Check reversal pattern:
    rev = 0
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        # sigma edge: antipodal vertex map v->v^63 flips all bits
        tlp = tl ^ 63
        hdp = hd ^ 63
        # find edge index of (ax, min oriented) -- edges keyed by
        # (axis, tail); sigma preserves axis, swaps endpoints
        se = S.eidx.get((ax, tlp))
        if se is not None:
            _, tl2, hd2 = S.einfo[se]
            if tl2 == tlp and hd2 == hdp:
                pass  # orientation preserved tail->head
            elif tl2 == hdp and hd2 == tlp:
                rev += 1  # reversed
    out["sigma_edge_reversed_count"] = rev
    out["sigma_edge_total"] = S.ne

    Path("audits/Q6_FIBER_TRANSPORT.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
