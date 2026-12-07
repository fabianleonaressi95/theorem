#!/usr/bin/env python3
"""Index/chirality audit E1-E6 for gauged Q6 Dirac + FEEC Hodge.

Three DISTINCT questions (kept separate per program):
  E1  {Gamma_*, D_U} = 0 chirality of the gauged Dirac;
  E2  antipode covariance (certified elsewhere; spot recheck);
  E3  [J1, A1^U] on the covariant FEEC edge Laplacian
      A1^U = M1 d0^U M0^-1 (d0^U)^* M1 + (d1^U)^* M2 d1^U;
  E4  chirality content of near-zero Dirac eigenvalues;
  E5  chiral supertrace Tr(Gamma_* e^{-t H^2}), H = i D_U —
      the correct finite index candidate (NOT tr(G sign(D)));
  E6  DT monopole content vs small Dirac eigenvalues.

Caveats: d_U^2 != 0 off flat connections; ordinary index on a
finite chirally symmetric complex is 0 absent defect/boundary/
Ginsparg-Wilson structure — zero is itself informative.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_clifford_graph_dirac import (
    gauged_graph_dirac, chirality, gamma6, q6_bits)
from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_dirac_monopoles import (
    dt_charges, charge_stats)

PI = np.pi


def tv(t):
    return sum(int(b) << i for i, b in enumerate(t))


class Setup:
    def __init__(self):
        c = build_q6_two_skeleton_refinement(1)
        self.c = c
        self.vmap = [tv(v) for v in c.vertices]
        self.vidx = {tuple(v): i for i, v in enumerate(c.vertices)}
        self.ne = len(c.edges)
        self.nv = len(c.vertices)
        self.nf = len(c.faces)
        # FEEC edge -> (axis, canonical tail int, head int, feec idx)
        self.einfo = []
        for ei, e in enumerate(c.edges):
            ta, tb = self.vmap[self.vidx[e[0]]], self.vmap[self.vidx[e[1]]]
            ax = [i for i in range(6)
                  if ((ta >> i) ^ (tb >> i)) & 1][0]
            tail, head = (ta, tb) if ((ta >> ax) & 1) == 0 else (tb, ta)
            self.einfo.append((ax, tail, head))
        self.eidx = {(ax, tl): ei for ei, (ax, tl, _) in
                     enumerate(self.einfo)}
        # vertex idx -> int and reverse
        self.int2vidx = {v: i for i, v in enumerate(self.vmap)}
        # masses
        M0sp, M1sp, M2sp = assemble_l2_masses(c)
        self.M0i = np.linalg.inv(M0sp.toarray().astype(float))
        self.M1 = M1sp.toarray().astype(float)
        self.M2 = M2sp.toarray().astype(float)
        # d1 signs for faces (real incidence)
        self.d1 = c.d1.toarray()

    def edge_mask(self):
        bits = q6_bits()
        m = np.zeros((6, 64))
        for a in range(6):
            for v in range(64):
                if bits[v, a] == 0:
                    m[a, v] = 1.0
        return m


def covariant_d0(S, phases):
    """(d0^U psi)_e = U_e psi_head - psi_tail ; U=1 -> d0."""
    D = np.zeros((S.ne, S.nv), dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        u = np.exp(1j * phases[ax, tl])
        D[ei, S.int2vidx[hd]] = u
        D[ei, S.int2vidx[tl]] = -1.0
    return D


def face_cycle(face_ints):
    """Boundary cycle of a square face (given as 4 corner ints):
    returns verts [V0..V3] in canonical order and per-edge
    (axis, canonical_tail, traverse_dir)."""
    corners = sorted(set(face_ints))
    u = 0
    for x in corners:
        u |= x
    inter = corners[0]
    for x in corners[1:]:
        inter &= x
    axes = [i for i in range(6) if ((u >> i) & 1) and not ((inter >> i) & 1)]
    a_ax, b_ax = axes
    # base = corner with both axis bits 0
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


def covariant_d1(S, phases):
    """d1^U[f,e] = d1[f,e] * transport(base -> canonical tail of e
    along the face boundary cycle).  U=1 -> d1."""
    DU = np.zeros((S.nf, S.ne), dtype=complex)
    for fi, face in enumerate(S.c.faces):
        ints = [S.vmap[S.vidx[v]] for v in face]
        V, cyc = face_cycle(ints)
        # oriented phase of each cycle edge
        u = [td * phases[ax, tl] for ax, tl, td in cyc]
        pref = [0.0]
        for x in u:
            pref.append(pref[-1] + x)
        # vertex positions in cycle order
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            # transport to canonical tail vertex tl:
            # if td=+1 tail=V[j] (before edge j) -> pref[j]
            # if td=-1 tail=V[j+1] (after edge j)  -> pref[j+1]
            t = pref[j] if td == +1 else pref[j + 1]
            sgn = int(S.d1[fi, ei])
            DU[fi, ei] = sgn * np.exp(1j * t)
    return DU


def gauged_A1(S, phases):
    d0U = covariant_d0(S, phases)
    d1U = covariant_d1(S, phases)
    A = (S.M1 @ d0U @ S.M0i @ d0U.conj().T @ S.M1
         + d1U.conj().T @ S.M2 @ d1U)
    return (A + A.conj().T) / 2


def J1_matrix(S):
    """J1 = -P_e : FEEC edge permutation under vertex antipode."""
    perm = np.zeros(S.ne, dtype=int)
    pos = {(ax, tl): ei for ei, (ax, tl, _) in enumerate(S.einfo)}
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        itl, ihd = tl ^ 63, hd ^ 63
        itail = itl if ((itl >> ax) & 1) == 0 else ihd
        perm[ei] = pos[(ax, itail)]
    J = np.zeros((S.ne, S.ne))
    for j, i in enumerate(perm):
        J[i, j] = -1.0
    return J


def rand_config(rng, S, sym=False):
    bits = q6_bits()
    mask = S.edge_mask()
    if not sym:
        return rng.uniform(-PI, PI, (6, 64)) * mask
    out = np.zeros((6, 64))
    seen = set()
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0 and (a, v) not in seen:
                nw = (v ^ (1 << a)) ^ 63
                val = rng.uniform(-PI, PI)
                out[a, v] = val
                out[a, nw] = -val
                seen.add((a, v))
                seen.add((a, nw))
    return out * mask


def run():
    S = Setup()
    rng = np.random.default_rng(23)
    mask = S.edge_mask()
    # pure gauge: phases = gradient of random vertex potential -> flat
    chi = rng.uniform(-PI, PI, 64)
    bits = q6_bits()
    pure = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0:
                pure[a, v] = chi[v ^ (1 << a)] - chi[v]
    pure *= mask
    configs = {
        "cold": rng.uniform(-0.2, 0.2, (6, 64)) * mask,
        "pure_gauge": pure,
        "hot": rand_config(rng, S),
        "hot_sym": rand_config(rng, S, sym=True),
    }
    gs = chirality(gamma6())
    G512 = np.kron(np.eye(64), gs)
    J = J1_matrix(S)
    out = {"e1_chirality": {}, "e3_J1_A1U": {},
           "e4_e5_dirac": {}, "e6_dt": {}}
    for name, ph in configs.items():
        D, _ = gauged_graph_dirac(ph)
        out["e1_chirality"][name] = float(
            np.linalg.norm(G512 @ D + D @ G512))
        # Dirac spectrum + chirality weights + supertrace
        H = 1j * D
        H = (H + H.conj().T) / 2
        ev, V = np.linalg.eigh(H)
        order = np.argsort(np.abs(ev))[:8]
        ch = np.real(np.diag(V.conj().T @ G512 @ V))
        out["e4_e5_dirac"][name] = {
            "small_eigs": [float(abs(ev[i])) for i in order],
            "chirality_weights_small": [float(ch[i]) for i in order],
        }
        for t in (0.5, 2.0, 8.0):
            w = np.exp(-t * ev ** 2)
            out["e4_e5_dirac"][name][f"supertrace_t{t}"] = float(
                np.sum(w * ch))
        # gauged FEEC Hodge + J1
        A1U = gauged_A1(S, ph)
        comm = np.linalg.norm(J @ A1U - A1U @ J)
        out["e3_J1_A1U"][name] = {
            "commutator": float(comm),
            "relative": float(comm / np.linalg.norm(A1U)),
        }
        # DT charges
        m, _, _ = dt_charges(ph)
        st = charge_stats(m)
        out["e6_dt"][name] = {"n_nonzero": st["n_nonzero"],
                              "histogram": st["histogram"]}
    return out


def main():
    result = run()
    out = Path("audits/Q6_DIRAC_INDEX.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
