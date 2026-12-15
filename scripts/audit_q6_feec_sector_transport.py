#!/usr/bin/env python3
"""FEEC/cochain compatibility of the Q6 ANOVA sector decomposition.

The 64 vertices of the cubical 6-cube ARE the states T_L x T_R
(6 bits = two trigrammi of 3 bits).  We test how the four
ANOVA sectors {1, 7_L, 7_R, 49} of vertex functions behave under
the coboundary maps of the cubical complex:

  d0 : C^0 -> C^1   (vertices -> edges, 64 -> 192)
  d1 : C^1 -> C^2   (edges -> faces, 192 -> 240)

built from the exact signed incidence of
audit_q6_cubical_chain_complex (boundary matrices transposed).

Edge refinement: an edge = (direction i, base vertex y with
bit_i = 0).  The 5 free bits split into same-factor bits
(2 bits) and other-factor bits (3 bits), giving per-direction
edge sectors "same" (function of same-factor bits only, dim 4)
and "mixed" (dim 28).

Face refinement: a face = (direction pair {i,j}, base vertex).
Types: LL (3 pairs), LR (9 pairs), RR (3 pairs).

Questions certified:
  Q1: does d0 preserve factor purity?  (expected EXACT grading:
      7_L -> L-edges/same only; 7_R -> R/same; 49 -> mixed on
      both direction blocks; 1 -> 0)
  Q2: does d1 preserve it?  (Künneth predicts leakage of pure
      edge cochains into mixed LL/LR/RR faces)
  Q3: d1 d0 = 0 sanity.

Output: audits/Q6_FEEC_SECTOR_TRANSPORT.json
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_cubical_chain_complex import cells, boundary

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_FEEC_SECTOR_TRANSPORT.json"

N = 8
LBITS = {0, 1, 2}      # first trigram = L factor
RBITS = {3, 4, 5}      # second trigram = R factor
rng = np.random.default_rng(9)

# ---------- vertex sector bases (64-dim, flat a*8+b) -----------------
def mean_zero_basis():
    cols = []
    for a in range(7):
        v = -np.full(N, 1.0 / N)
        v[a] += 1.0
        cols.append(v)
    return np.array(cols).T


U = mean_zero_basis()
ONES8 = np.ones(N)


def vertex_sector_bases():
    """Vertex int v = a + 8*b  (a = bits 0-2 = L, b = bits 3-5 = R).
    kron(ones, u) puts u on the LOW bits = L factor."""
    sectors = {"1": np.ones((64, 1))}
    cols = [np.kron(ONES8, U[:, j]) for j in range(7)]
    sectors["7_L"] = np.array(cols).T
    cols = [np.kron(U[:, j], ONES8) for j in range(7)]
    sectors["7_R"] = np.array(cols).T
    cols = [np.kron(U[:, i], U[:, j])
            for i in range(7) for j in range(7)]
    sectors["49"] = np.array(cols).T
    return sectors


# ---------- coboundary matrices --------------------------------------
def coboundaries():
    d0 = boundary(1).T.astype(float)          # 192 x 64
    d1 = boundary(2).T.astype(float)          # 240 x 192
    return d0, d1


# ---------- edge bookkeeping ------------------------------------------
def edge_table():
    """cells(1) -> list of (direction i, base int)."""
    return [(axes[0], base) for base, axes in cells(1)]


def face_table():
    """cells(2) -> (pair (i,j), base int, type)."""
    out = []
    for base, axes in cells(2):
        i, j = axes
        t = ("LL" if i in LBITS and j in LBITS else
             "RR" if i in RBITS and j in RBITS else "LR")
        out.append(((i, j), base, t))
    return out


def bit(v, k):
    return (v >> k) & 1


def edge_coords(direction, base):
    """Return (same_bits, other_bits) as two ints: the free bits of
    `base` split by factor.  base has bit `direction` = 0."""
    free = [k for k in range(6) if k != direction]
    same_set = (LBITS if direction in LBITS else RBITS) - {direction}
    other_set = (RBITS if direction in LBITS else LBITS)
    same = other = 0
    for k in free:
        if k in same_set:
            same |= bit(base, k) << same_set_sorted(same_set, k)
        else:
            other |= bit(base, k) << other_set_sorted(other_set, k)
    return same, other


def same_set_sorted(s, k):
    return sorted(s).index(k)


def other_set_sorted(s, k):
    return sorted(s).index(k)


def edge_same_mixed_projs():
    """For each direction i, projector (32x32) onto 'same' edge
    sector (constant in other-factor bits) within that direction's
    32 edges.  Returns dict i -> (Q_same, edge_positions)."""
    et = edge_table()
    by_dir = {i: [] for i in range(6)}
    for pos, (i, base) in enumerate(et):
        by_dir[i].append((pos, base))
    result = {}
    for i in range(6):
        entries = by_dir[i]
        # coordinate sizes
        same_set = (LBITS if i in LBITS else RBITS) - {i}
        other_set = (RBITS if i in LBITS else LBITS)
        ns, no = 1 << len(same_set), 1 << len(other_set)
        # index map: (same,other) -> position within direction block
        coord = []
        for pos, base in entries:
            s, o = edge_coords(i, base)
            coord.append((s, o))
        # sanity: all (s,o) pairs present exactly once
        assert len(set(coord)) == len(coord) == ns * no
        # build projector in (s,o) space then map back
        # average over 'other' -> same sector
        Q = np.zeros((len(entries), len(entries)))
        for a, (s1, o1) in enumerate(coord):
            for b, (s2, o2) in enumerate(coord):
                if s1 == s2:
                    Q[a, b] += 1.0 / no
        positions = [p for p, _ in entries]
        result[i] = (Q, positions, coord)
    return result


# ---------- main --------------------------------------------------------
def main():
    d0, d1 = coboundaries()
    et = edge_table()
    ft = face_table()
    vbases = vertex_sector_bases()

    # sanity: d1 d0 = 0
    nilp = float(np.max(np.abs(d1 @ d0)))

    # ---- Q1: d0 sector x direction x purity --------------------------
    em = edge_same_mixed_projs()
    q1 = {}
    for sname, B in vbases.items():
        W = d0 @ B                       # 192 x d
        for i in range(6):
            pos = em[i][1]
            Wi = W[pos, :]               # edges of direction i
            Qi, _, _ = em[i]
            same_norm = float(np.linalg.norm(Qi @ Wi))
            mixed_norm = float(np.linalg.norm(Wi - Qi @ Wi))
            dirtype = "L" if i in LBITS else "R"
            key = f"{sname}|dir_{dirtype}{i % 3}"
            q1[key] = {
                "same_norm": same_norm,
                "mixed_norm": mixed_norm,
                "nonzero": same_norm > 1e-9 or mixed_norm > 1e-9,
            }

    # ---- Q2: d1 of d0-images, by face type ----------------------------
    face_pos = {"LL": [], "LR": [], "RR": []}
    for idx, (_, _, t) in enumerate(ft):
        face_pos[t].append(idx)
    q2 = {}
    for sname, B in vbases.items():
        E = d1 @ (d0 @ B)                # 240 x d  (should be ~0!)
        # NOTE: d1 d0 = 0 means this is trivially zero; the real
        # question is d1 on GENERAL edge cochains in each purity
        # class.  We therefore also test generic edge cochains:
        q2[sname] = {"d1_d0_max": float(np.max(np.abs(E)))}

    # generic edge-sector inputs: for each direction i and purity
    # (same/mixed), random cochain supported on direction-i edges
    # lying in same or mixed subspace.
    q2_generic = {}
    for i in range(6):
        pos, Qi, coord = em[i][1], em[i][0], em[i][2]
        dim_same = len(set(c[0] for c in coord))
        dim_tot = len(pos)
        dirtype = "L" if i in LBITS else "R"
        for purity, Quse in (("same", Qi),
                             ("mixed", np.eye(dim_tot) - Qi)):
            # random vector in subspace: apply Quse to random
            trials = []
            for _ in range(4):
                g = np.zeros(192)
                r = rng.normal(size=dim_tot)
                g[pos] = Quse @ r
                h = d1 @ g
                norms = {t: float(np.linalg.norm(h[idx]))
                         for t, idx in face_pos.items()}
                trials.append(norms)
            # aggregate: max norm per face type
            agg = {t: max(tr["LL" if False else t] if False else
                          tr[t] for tr in trials)
                   for t in ("LL", "LR", "RR")}
            q2_generic[f"dir_{dirtype}{i % 3}|{purity}"] = {
                "face_norms": agg,
                "nonzero_faces": [t for t, v in agg.items()
                                  if v > 1e-9],
            }

    res = {
        "complex": "cubical 6-cube, C0=64 vertices = T_L x T_R, "
                   "C1=192 edges, C2=240 faces",
        "nilpotence_d1d0_max": nilp,
        "Q1_d0_vertex_sector_x_edge": q1,
        "Q2_d1_d0_images": q2,
        "Q2_generic_edge_inputs": q2_generic,
        "interpretation": {
            "Q1": "d0 grading: which (vertex sector, edge direction "
                  "type, edge purity) channels are open",
            "Q2": "d1 on generic pure/mixed edge cochains: which "
                  "face types (LL/LR/RR) are reached -- tests "
                  "Künneth leakage across factors",
        },
    }
    OUT.write_text(json.dumps(res, indent=2, default=str))
    print(json.dumps({k: v for k, v in res.items()
                      if k != "Q1_d0_vertex_sector_x_edge"},
                     indent=2, default=str)[:3000])
    print("--- Q1 nonzero entries ---")
    for k, v in q1.items():
        if v["nonzero"]:
            print(f"{k}: same={v['same_norm']:.3f} "
                  f"mixed={v['mixed_norm']:.3f}")


if __name__ == "__main__":
    main()
