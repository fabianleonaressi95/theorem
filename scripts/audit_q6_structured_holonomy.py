#!/usr/bin/env python3
"""T180: structured SU(2)/U(1) holonomy audit on the Q6 two-skeleton.

Unlike audit_q6_holonomy.py (T179), which used independent Haar-random
SU(2) links as a *benchmark*, this audit uses the STRUCTURED connection
of the PSU/Anti-Twin two-sheet model (PR #1114,
scripts/audit_psu_q6_two_sheet_throat.py):

    phases[a, v] = 0.13 * sin((a+1) * (v+2))     for bit_a(v) = 0
    U_link(v -> v^2^a) = exp(i * phases[a, v])    (U(1) phase)
    PSU sheet:        +phases
    Anti-Twin sheet:  -phases   (conjugate links)

This is a U(1) subgroup of SU(2); we embed it as diag(e^{i th}, e^{-i th})
only where an SU(2) trace is requested.  The plaquette holonomy is a
single phase Phi_f; curvature angle = |Phi_f| wrapped to [0, pi].

Relative (two-sheet) plaquette holonomy, with trivial spinor maps S_i=I
(the vertex spinor identification S_i of the PSU program is NOT yet
fixed in the repository -- flagged OPEN):

    W_link = U+_link * (U-_link)^dagger = exp(2 i phases)
    W_f    = product around face = exp(2 i Phi_f)

Outputs audits/Q6_STRUCTURED_HOLONOMY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)

PHASE_AMP = 0.13


def phases_array():
    """Reproduce the two-sheet model's link phases exactly."""
    phases = np.zeros((6, 64), dtype=float)
    bits = np.asarray([[(v >> i) & 1 for i in range(6)]
                       for v in range(64)], dtype=np.int8)
    for axis in range(6):
        for v in range(64):
            if bits[v, axis] == 0:
                phases[axis, v] = PHASE_AMP * np.sin(
                    (axis + 1) * (v + 2))
    return phases


def vtx_int(v):
    return sum(int(b) << k for k, b in enumerate(v))


def face_boundary_steps(face):
    p00, p10, p11, p01 = face
    return [(p00, p10), (p10, p11), (p11, p01), (p01, p00)]


def link_phase(phases, u_int, v_int):
    """U(1) transport phase for traversal u -> v (vertex ints).

    The stored phase lives at the bit=0 endpoint and points bit0->bit1.
    Traversal bit1->bit0 uses the negative phase (U(1) reversal).
    """
    d = u_int ^ v_int
    a = int(round(np.log2(d)))
    assert 1 << a == d, "step is not a single-coordinate edge"
    if (u_int >> a) & 1 == 0:
        return phases[a, u_int]          # u is the bit=0 endpoint
    return -phases[a, v_int]             # v is the bit=0 endpoint


def plaquette_phases(complex_, phases, sheet_sign=+1.0):
    """Total oriented phase around each face (radians, unwrapped sum)."""
    vint = {v: vtx_int(v) for v in complex_.vertices}
    out = []
    for face in complex_.faces:
        tot = 0.0
        for u, v in face_boundary_steps(face):
            tot += sheet_sign * link_phase(phases, vint[u], vint[v])
        out.append(tot)
    return np.array(out)


def wrap_pi(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


def curvature_stats(Phi):
    W = wrap_pi(Phi)          # plaquette angle in [-pi, pi]
    return {
        "plaquettes": len(Phi),
        "flat_count": int(np.sum(np.abs(W) < 1e-12)),
        "angle_min": float(np.min(np.abs(W))),
        "angle_max": float(np.max(np.abs(W))),
        "angle_mean": float(np.mean(np.abs(W))),
        "wilson_like": float(np.sum(1.0 - np.cos(Phi))),
        "exact_flat_identities": int(np.sum(Phi == 0.0)),
    }


def run():
    c = build_q6_two_skeleton_refinement(1)
    nv, ne, nf = c.cell_counts
    assert (nv, ne, nf) == (64, 192, 240)

    phases = phases_array()
    n_stored = int(np.sum(phases != 0.0))
    # each edge has exactly one bit=0 endpoint -> 192 stored phases
    assert n_stored == ne, f"expected {ne} stored phases, got {n_stored}"

    Phi_plus = plaquette_phases(c, phases, +1.0)
    Phi_minus = plaquette_phases(c, phases, -1.0)

    # Anti-Twin links are complex conjugates: Phi_minus = -Phi_plus
    conj_err = float(np.max(np.abs(Phi_minus + Phi_plus)))

    # Relative two-sheet holonomy W_f = exp(2 i Phi_f) (S_i = I)
    Phi_rel = wrap_pi(2.0 * Phi_plus)

    # U(1) gauge covariance spot-check: phases -> phases + chi[v^]-chi[v]
    # must leave all plaquette phases invariant (discrete Stokes).
    rng = np.random.default_rng(20261208)
    chi = rng.normal(size=64)
    phases_g = phases.copy()
    vint = {v: vtx_int(v) for v in c.vertices}
    for a in range(6):
        for v in range(64):
            if (v >> a) & 1 == 0:
                w = v ^ (1 << a)
                phases_g[a, v] += chi[w] - chi[v]
    Phi_g = plaquette_phases(c, phases_g, +1.0)
    gauge_err = float(np.max(np.abs(wrap_pi(Phi_g - Phi_plus))))

    report = {
        "model": "PSU/Anti-Twin two-sheet structured U(1) connection "
                 "(PR #1114 link-phase law)",
        "phase_law": "phases[a,v] = 0.13*sin((a+1)*(v+2)), bit_a(v)=0",
        "stored_link_phases": n_stored,
        "cell_counts": [nv, ne, nf],
        "sheet_conjugation_max_err": conj_err,
        "gauge_covariance_max_err": gauge_err,
        "psu": curvature_stats(Phi_plus),
        "anti_twin": curvature_stats(Phi_minus),
        "relative_W_f": curvature_stats(Phi_rel),
        "spinor_maps_S_i": "OPEN -- vertex spinor identification not "
                           "fixed in repository; W_link computed with "
                           "S_i = I",
        "benchmark_note": "T179 Haar SU(2) benchmark: 0/240 flat "
                          "plaquettes, Wilson ~227-246. Structured "
                          "connection compared in same units below.",
    }
    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_STRUCTURED_HOLONOMY.json"
    out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()
