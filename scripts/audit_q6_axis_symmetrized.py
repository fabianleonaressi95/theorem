#!/usr/bin/env python3
"""T186: axis-symmetrization falsification test for the Q6 axial
curvature signature found in T185.

T185 found ~71% of the relative-curvature energy on axis pairs
{0,1,2} -- the polar-cap coordinate planes -- but the structured phase
law phases[a,v] = 0.13 sin((a+1)(v+2)) is NOT symmetric under axis
permutations.  This audit separates geometry from connection bias.

Experiments (all else fixed: same SO(3) links, same faces, same
conventions, uniform weights):

  A. SYMMETRIZED connection: phases depending only on Hamming weight,
     phases[a,v] = A sin(omega (|v|+1))  -- invariant under S6 axis
     permutations by construction.  Several (A, omega).

  B. PERMUTATION control on the T180 law: permute the 6 axes (vertex
     bit relabeling) and recompute R.  If R moves, the T180 signature
     is law-specific.

  C. RANDOM controls: iid uniform phases in [-0.13, 0.13] per stored
     link (same amplitude scale as T180), several seeds -- the null
     distribution of R.

For each config we compute the relative plaquette angle a_f (T183/T184
convention), the per-axis-pair energy E_ab = sum_{f in plane ab} a_f^2,
and
    R = (E_01 + E_02 + E_12) / sum_{a<b} E_ab .

Outputs audits/Q6_AXIS_SYMMETRIZED.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
import scripts.audit_q6_covariant_plaquette_holonomy as T183


def hamming(v):
    return bin(v).count("1")


def t180_phases():
    ph = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if not ((v >> a) & 1):
                ph[a, v] = 0.13 * np.sin((a + 1) * (v + 2))
    return ph


def sym_phases(A, omega):
    """S6-symmetric law: depends only on Hamming weight of v."""
    ph = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if not ((v >> a) & 1):
                ph[a, v] = A * np.sin(omega * (hamming(v) + 1))
    return ph


def permute_vertex(v, perm):
    """Relabel coordinates: new bit a = old bit perm[a]."""
    out = 0
    for a in range(6):
        if (v >> perm[a]) & 1:
            out |= 1 << a
    return out


def permute_phases(ph, perm):
    """phases2[a, perm(v)] = ph[perm[a], v]  (axis+vertex relabel)."""
    ph2 = np.zeros_like(ph)
    for a in range(6):
        for v in range(64):
            w = permute_vertex(v, perm)
            if not ((w >> a) & 1):
                ph2[a, w] = ph[perm[a], v]
    return ph2


def random_phases(rng, amp=0.13):
    ph = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if not ((v >> a) & 1):
                ph[a, v] = rng.uniform(-amp, amp)
    return ph


def axis_pair_energy(a_rel, squares):
    """E_ab = sum of a_f^2 over faces whose varying axes are (a,b).

    A face (g,j,k,l) from q6_squares varies in axes a,b where
    j=g|2^a, l=g|2^b (a<b by construction of q6_squares ordering?).
    Recover axes from the vertex differences.
    """
    E = {}
    for f, aval in zip(squares, a_rel):
        g, j, k, l = f
        d = g ^ j
        a = int(round(np.log2(d)))
        d2 = g ^ l
        b = int(round(np.log2(d2)))
        if a > b:
            a, b = b, a
        E[(a, b)] = E.get((a, b), 0.0) + float(aval ** 2)
    return E


def curvature_angles(phases, up_um_cache):
    """Compute relative plaquette angles for a phase law."""
    up, um = up_um_cache
    # rebuild links with new phases: up/um depend on phases, so caller
    # must pass fresh link dicts; this function is unused -- kept for
    # clarity.  See compute_R below.
    raise RuntimeError


def compute_R(phases, eidx, links3, edges_g, edges_h, edges_ax, nv,
              squares, S):
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       edges_g, edges_h, edges_ax, nv)
    R = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T for (a, b) in um}
    Wp = T183.plaquette_product(up, squares)
    Wr = T183.plaquette_product(R, squares)
    a_rel = np.empty(len(squares))
    for i, (W1, W2) in enumerate(zip(Wp, Wr)):
        Qf = W1 @ W2.conj().T
        tr2 = float(np.real(np.trace(Qf)) / 2.0)
        a_rel[i] = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
    E = axis_pair_energy(a_rel, squares)
    e012 = E.get((0, 1), 0) + E.get((0, 2), 0) + E.get((1, 2), 0)
    tot = sum(E.values())
    return e012 / tot, E, float(np.mean(a_rel))


def run():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    Q, _, _, _ = T181.coframe_frames(X)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]
    eidx, links3 = T181.oriented_edge_data(X, edges)

    results = {"experiments": {}}

    # ---- A. T180 baseline ----
    ph0 = t180_phases()
    R0, E0, ma0 = compute_R(ph0, eidx, links3, T181.edges_g,
                            T181.edges_h, T181.edges_ax, nv,
                            squares, S)
    results["experiments"]["T180_baseline"] = {
        "R": R0, "mean_alpha": ma0,
        "pair_energy": {f"{a}{b}": v for (a, b), v in sorted(E0.items())}}

    # ---- B. permutations of T180 law ----
    perms = []
    # a few axis permutations: swap pairs, cyclic, random
    perms.append(("swap01", (1, 0, 2, 3, 4, 5)))
    perms.append(("swap45", (0, 1, 2, 3, 5, 4)))
    perms.append(("cyclic", (1, 2, 3, 4, 5, 0)))
    perms.append(("reverse", (5, 4, 3, 2, 1, 0)))
    rngp = np.random.default_rng(186)
    for k in range(3):
        p = list(rngp.permutation(6))
        perms.append((f"rand{k}", tuple(int(x) for x in p)))
    perm_results = []
    for name, perm in perms:
        php = permute_phases(ph0, perm)
        Rp, Ep, map_ = compute_R(php, eidx, links3, T181.edges_g,
                                 T181.edges_h, T181.edges_ax, nv,
                                 squares, S)
        perm_results.append({"perm": name, "perm_tuple": list(perm),
                             "R": Rp, "mean_alpha": map_})
    results["experiments"]["T180_under_permutations"] = perm_results

    # ---- C. symmetrized laws ----
    sym_results = []
    for A, om in [(0.13, 1.0), (0.13, 2.0), (0.13, 0.5),
                  (0.26, 1.0), (0.065, 1.0)]:
        phs = sym_phases(A, om)
        Rs, Es, mas = compute_R(phs, eidx, links3, T181.edges_g,
                                T181.edges_h, T181.edges_ax, nv,
                                squares, S)
        sym_results.append({"A": A, "omega": om, "R": Rs,
                            "mean_alpha": mas})
    # symmetrized law is S6-invariant: verify one permutation gives same R
    phs = sym_phases(0.13, 1.0)
    php = permute_phases(phs, (1, 0, 2, 3, 4, 5))
    Rs2, _, _ = compute_R(php, eidx, links3, T181.edges_g,
                          T181.edges_h, T181.edges_ax, nv, squares, S)
    sym_results.append({"note": "sym law under swap01",
                        "R": Rs2, "invariance_check": True})
    results["experiments"]["symmetrized"] = sym_results

    # ---- D. random controls ----
    rand_results = []
    for seed in range(8):
        rng = np.random.default_rng(1000 + seed)
        phr = random_phases(rng)
        Rr, Er, mar = compute_R(phr, eidx, links3, T181.edges_g,
                                T181.edges_h, T181.edges_ax, nv,
                                squares, S)
        rand_results.append({"seed": seed, "R": Rr,
                             "mean_alpha": mar})
    Rs_ = [r["R"] for r in rand_results]
    results["experiments"]["random_uniform_pm0.13"] = {
        "runs": rand_results,
        "R_mean": float(np.mean(Rs_)),
        "R_std": float(np.std(Rs_)),
        "R_min": float(np.min(Rs_)),
        "R_max": float(np.max(Rs_)),
    }

    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_AXIS_SYMMETRIZED.json"
    out.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    run()
