#!/usr/bin/env python3
"""T185: Q6 curvature-Hodge-Dirac spectral coupling.

Projects the T184 relative-curvature 2-cochain onto the spectrum of the
covariant Hodge-Dirac operator D_HD of T174 (audit_q6_hodge_dirac.py),
built with the STRUCTURED PSU/Anti-Twin link phases
(phases[a,v] = 0.13 sin((a+1)(v+2)), bit_a(v)=0) and lumped masses.

Operator: D on C0(64)+C1(192)+C2(240)+C3(160), M-selfadjoint.
Hermitian representative: H = M^{1/2} D M^{-1/2}; eigenproblem
D v = lambda M v  <=>  H u = lambda u with v = M^{-1/2} u.
The curvature field f lives in the C2 block (indices 256:496) as the
relative plaquette angle a_f (T184 convention).

Spectral weights: w_k = |u_k^dag (M^{1/2} f)|^2, normalized by
f^dag M f.  ker(D) = harmonic spinors (lambda ~ 0).

Sector analysis: faces grouped by axis pair (i,j) -- 15 types -- and
by Hamming weight of the face's minimal vertex (base), reporting the
share of M-norm curvature energy in each sector.

Outputs audits/Q6_CURVATURE_HODGE_DIRAC.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_dirac_index import Setup, tv
from scripts.audit_q6_dirac_monopoles import cube_cells
from scripts.audit_q6_hodge_dirac import build_index, build_D
from scripts.audit_q6_covariant_hodge import lumped_masses
from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
import scripts.audit_q6_covariant_plaquette_holonomy as T183

PHASE_AMP = 0.13


def structured_phases():
    ph = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if not ((v >> a) & 1):
                ph[a, v] = PHASE_AMP * np.sin((a + 1) * (v + 2))
    return ph


def face_curvature_field():
    """Return (a_rel array in q6_squares order, squares list)."""
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    Q, _, _, _ = T181.coframe_frames(X)
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]
    eidx, links3 = T181.oriented_edge_data(X, edges)
    phases = T181.link_phases()
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, len(X))
    S = [T181.so3_to_su2(Q[i]) for i in range(len(X))]
    R = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T for (a, b) in um}
    Wp = T183.plaquette_product(up, squares)
    Wr = T183.plaquette_product(R, squares)
    a_rel = np.empty(len(squares))
    for i, (W1, W2) in enumerate(zip(Wp, Wr)):
        Qf = W1 @ W2.conj().T
        tr2 = float(np.real(np.trace(Qf)) / 2.0)
        a_rel[i] = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
    return a_rel, squares


def hamming(v):
    return bin(v).count("1")


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    phases = structured_phases() * S.edge_mask()
    M0i_l, M1l, M2l = lumped_masses(S)
    # mirror audit_q6_hodge_dirac.run(): masses are 1-D diagonal values
    m0 = 1.0 / np.diag(M0i_l)
    m1 = np.diag(M1l)
    m2 = np.diag(M2l)
    m3 = np.ones(len(cells))
    Mall = np.diag(np.concatenate([m0, m1, m2, m3]))
    D, _ = build_D(S, phases, fkeys, fidx, cells, [m0, m1, m2, m3])

    # Hermitian representative
    sqM = np.sqrt(np.diag(Mall))
    isqM = 1.0 / sqM
    H = (sqM[:, None] * D) * isqM[None, :]
    H = (H + H.conj().T) / 2

    lam, U = np.linalg.eigh(H)
    # curvature field in S.c.faces order
    a_rel, squares = face_curvature_field()
    # map squares -> S.c.faces order via vertex-int key
    def key_of_face_ints(ints):
        u = 0
        for x in ints:
            u |= x
        inter = ints[0]
        for x in ints[1:]:
            inter &= x
        axes = [i for i in range(6)
                if ((u >> i) & 1) and not ((inter >> i) & 1)]
        i, j = axes
        base = min(ints, key=lambda x: ((x >> i) & 1)
                   + ((x >> j) & 1))
        return (i, j, base)
    sq_key = {}
    for idx, sq in enumerate(squares):
        sq_key[key_of_face_ints(list(sq))] = idx
    fC2 = np.zeros(S.nf)
    for fi, fk in enumerate(fkeys):
        fC2[fi] = a_rel[sq_key[fk]]

    f = np.zeros(656, dtype=complex)
    f[256:496] = fC2
    g = sqM * f  # M^{1/2} f
    w = np.abs(U.conj().T @ g) ** 2
    norm = float(np.real(g.conj() @ g))
    w /= norm

    tol = 1e-8
    ker = np.abs(lam) < tol
    # spectral buckets
    buckets = {"ker": float(w[ker].sum()),
               "low_<0.5": float(w[(np.abs(lam) > tol)
                                  & (np.abs(lam) < 0.5)].sum()),
               "mid_0.5-2": float(w[(np.abs(lam) >= 0.5)
                                    & (np.abs(lam) < 2.0)].sum()),
               "high_>=2": float(w[np.abs(lam) >= 2.0].sum())}
    lam_min = float(np.min(np.abs(lam)))
    ker_dim = int(ker.sum())

    # sector analysis: axis pair (i,j) and base hamming weight
    pair_energy = {}
    ham_energy = {}
    for fi, fk in enumerate(fkeys):
        i, j, base = fk
        e = fC2[fi] ** 2
        pair_energy.setdefault(f"{i}{j}", 0.0)
        pair_energy[f"{i}{j}"] += float(e)
        ham_energy.setdefault(hamming(base), 0.0)
        ham_energy[hamming(base)] += float(e)
    tot = sum(pair_energy.values())
    pair_frac = {k: v / tot for k, v in sorted(pair_energy.items())}
    ham_frac = {str(k): v / tot for k, v in
                sorted(ham_energy.items())}

    out = {
        "operator": "covariant D_HD, structured phases, lumped masses",
        "D_shape": list(D.shape),
        "ker_dim_lambda<1e-8": ker_dim,
        "min_abs_eigenvalue": lam_min,
        "spectral_weights": buckets,
        "n_eigs": len(lam),
        "sector_axis_pair_energy_frac": pair_frac,
        "sector_base_hamming_energy_frac": ham_frac,
        "note": "w_k normalized spectral measure of curvature field; "
                "sectors are face axis-pair and base Hamming weight, "
                "not the certified vertex V_k sectors",
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CURVATURE_HODGE_DIRAC.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()
