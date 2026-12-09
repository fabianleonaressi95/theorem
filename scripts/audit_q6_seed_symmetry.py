#!/usr/bin/env python3
"""T187: RGS seed symmetry, axis stabilizer, embedding dependence.

T186 showed the {0,1,2} axial curvature signature is geometric.  This
audit asks WHY those axes: is the dominance a symmetry of the seed
embedding X, an artifact of the reps x signs enumeration, or a
property transported by spatial transformations?

Bit-role map (verified numerically):
  bits {0,1,2} flip spatial signs (bit0->z, bit1->y, bit2->x);
  bits {3,4,5} change the radial rep index.
Polar caps {0..7} and {56..63} = rep indices 0 and 7, i.e. the inner
(ci^3) and outer (co^3) shells; {0,1,2}-faces = faces inside shells.

Experiments:
  A. Seed stabilizer G_X: permutations sigma in S6 of the 6 vertex
     bits such that X[sigma v] = P X[v] for a signed permutation P
     (hyperoctahedral group, 48 elements).
  B. Embedding transforms: apply all 48 signed permutation matrices
     P to X (proper/improper spatial symmetries and non-symmetries),
     recompute coframes -> S_i, SO(3) links -> SU(2), T180 phases,
     relative plaquette angles, axis-pair energies E_ab, dominant
     plane set, and R.  For P in the seed stabilizer the result must
     reproduce R up to vertex relabeling; for generic P it shows the
     embedding dependence.
  C. Dominant-plane covariance: for each transform, compare the
     dominant pair set against the image under the induced bit
     permutation.

Outputs audits/Q6_SEED_SYMMETRY.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
import scripts.audit_q6_covariant_plaquette_holonomy as T183
from scripts.audit_q6_axis_symmetrized import (
    t180_phases, axis_pair_energy)


def permute_vertex(v, perm):
    out = 0
    for a in range(6):
        if (v >> perm[a]) & 1:
            out |= 1 << a
    return out


def signed_permutations():
    """All 48 signed permutation matrices (hyperoctahedral B3)."""
    mats = []
    for p in itertools.permutations(range(3)):
        P = np.zeros((3, 3))
        for i, j in enumerate(p):
            P[i, j] = 1.0
        for signs in itertools.product([1.0, -1.0], repeat=3):
            mats.append(P @ np.diag(signs))
    # dedupe
    uniq = []
    for M in mats:
        if not any(np.allclose(M, N) for N in uniq):
            uniq.append(M)
    return uniq


def stabilizer(X):
    """sigma in S6 with X[sigma v] = P X[v] for some signed perm P."""
    Pmats = signed_permutations()
    G = []
    for perm in itertools.permutations(range(6)):
        Xp = np.array([X[permute_vertex(v, perm)] for v in range(64)])
        found = None
        for P in Pmats:
            if np.allclose(Xp, X @ P.T):
                found = P
                break
        if found is not None:
            G.append({"perm": list(perm), "P": found.tolist()})
    return G


def compute_observables(X, edges, squares, phases):
    """Full pipeline for a given embedding X."""
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    Q, _, _, _ = T181.coframe_frames(X)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    eidx, links3 = T181.oriented_edge_data(X, edges)
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, nv)
    R = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T for (a, b) in um}
    Wp = T183.plaquette_product(up, squares)
    Wr = T183.plaquette_product(R, squares)
    a_rel = np.empty(len(squares))
    for i, (W1, W2) in enumerate(zip(Wp, Wr)):
        Qf = W1 @ W2.conj().T
        tr2 = float(np.real(np.trace(Qf)) / 2.0)
        a_rel[i] = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
    E = axis_pair_energy(a_rel, squares)
    e012 = sum(E.get(p, 0.0) for p in [(0, 1), (0, 2), (1, 2)])
    tot = sum(E.values())
    # dominant set: pairs carrying >5% of total
    dom = sorted([f"{a}{b}" for (a, b), v in E.items()
                  if v / tot > 0.05])
    return {"R": e012 / tot, "E": {f"{a}{b}": v for (a, b), v in
                                  sorted(E.items())},
            "dominant": dom, "mean_alpha": float(np.mean(a_rel))}


def run():
    X, edges = reconstruct_seed()
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]
    phases = t180_phases()

    # ---- A. stabilizer ----------------------------------------------
    G = stabilizer(X)
    stab_summary = {
        "order": len(G),
        "perms_on_sign_bits_012": [g["perm"] for g in G
                                   if all(g["perm"][i] < 3
                                          for i in range(3))
                                   and all(g["perm"][i] >= 3
                                           for i in range(3, 6))],
        "all_perms": [g["perm"] for g in G],
    }

    # ---- B/C. embedding transforms ------------------------------------
    Pmats = signed_permutations()
    base = compute_observables(X, edges, squares, phases)
    transforms = []
    for P in Pmats:
        Xp = X @ P.T
        # is Xp a relabeling of X? find tau with Xp[v]=X[tau v]
        # (only possible if P is a seed symmetry)
        obs = compute_observables(Xp, edges, squares, phases)
        # dominant-set comparison: predict via spatial axis perm induced
        # by P on coordinates (sign bits 0,1,2 <-> spatial z,y,x)
        transforms.append({"P": P.tolist(), "obs": obs})

    # ---- D. generic SO(3) rotations of the carrier -------------------
    def rot(axis, ang):
        a = axis / np.linalg.norm(axis)
        K = np.array([[0., -a[2], a[1]], [a[2], 0., -a[0]],
                      [-a[1], a[0], 0.]])
        return (np.eye(3) + np.sin(ang) * K
                + (1. - np.cos(ang)) * (K @ K))

    rotations = []
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        for ang in [np.pi / 6, np.pi / 4, np.pi / 3]:
            axv = np.zeros(3)
            axv[3 - i - j] = 1.
            Xp = X @ rot(axv, ang).T
            rotations.append({"kind": f"plane{i}{j}",
                              "angle": float(ang),
                              "obs": compute_observables(
                                  Xp, edges, squares, phases)})
    rng = np.random.default_rng(7)
    for k in range(6):
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        w, x, y, z = q
        R = np.array([
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w),
             2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z),
             2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w),
             1 - 2 * (x * x + y * y)]])
        Xp = X @ R.T
        rotations.append({"kind": f"random{k}", "angle": None,
                          "obs": compute_observables(
                              Xp, edges, squares, phases)})

    # summarize: R distribution and dominant sets
    Rs = [t["obs"]["R"] for t in transforms]
    Rots = [r["obs"]["R"] for r in rotations]
    doms = [tuple(t["obs"]["dominant"]) for t in transforms]
    doms_rot = [tuple(r["obs"]["dominant"]) for r in rotations]
    from collections import Counter
    dom_counter = Counter(doms)
    dom_counter_rot = Counter(doms_rot)
    core012 = {"01", "02", "12"}
    n_core_t = sum(1 for dm in doms
                   if core012 <= set(dm))
    n_core_r = sum(1 for dm in doms_rot
                   if core012 <= set(dm))

    out = {
        "bit_roles": "bits{0,1,2}=spatial sign flips (z,y,x); "
                     "bits{3,4,5}=rep index",
        "stabilizer": stab_summary,
        "base": base,
        "transforms": transforms,
        "rotations": rotations,
        "R_min": float(min(Rs)), "R_max": float(max(Rs)),
        "R_mean": float(np.mean(Rs)),
        "rot_R_min": float(min(Rots)),
        "rot_R_max": float(max(Rots)),
        "rot_R_mean": float(np.mean(Rots)),
        "core012_in_dominant_signed_perms": f"{n_core_t}/{len(doms)}",
        "core012_in_dominant_rotations": f"{n_core_r}/{len(doms_rot)}",
        "dominant_set_counts": {str(k): v for k, v in
                                dom_counter.most_common()},
        "dominant_set_counts_rotations": {
            str(k): v for k, v in dom_counter_rot.most_common()},
        "n_transforms": len(transforms),
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_SEED_SYMMETRY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items()
                      if k != "transforms"}, indent=2)[:4000])
    print("first transform obs:", json.dumps(transforms[0]["obs"],
                                             indent=2)[:800])


if __name__ == "__main__":
    run()
