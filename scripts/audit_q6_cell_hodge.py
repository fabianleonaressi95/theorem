#!/usr/bin/env python3
"""T197: the Q6 carrier as a cubical cell complex + combinatorial Hodge.

Item 1 -- which complex is Q6?
  The 64-site carrier with 192 edges and 240 coordinate squares is
  the 2-SKELETON of the 6-dimensional hypercube.  The full cubical
  complex of the 6-cube has f-vector
      f_k = C(6,k) * 2^(6-k),  k = 0..6
  = (64, 192, 240, 160, 60, 12, 1), Euler characteristic 1.
  The boundary (k<6 cells) has chi = 0 (S^5).
  The flag/clique complex of the 1-skeleton collapses to the graph
  itself (max clique = 2), so the cubical complex is the right
  cellular structure, NOT a derived simplicial one.

Item 2 -- combinatorial Hodge theory.
  Boundary maps d_k: C_k -> C_{k-1} built with the standard cubical
  incidence (free axes ordered, alternating +- faces).  Verify
      d_{k-1} d_k = 0   exactly
  for k = 1..6, compute ranks, Betti numbers (expect contractible:
  b0 = 1, all others 0), and the spectrum of the 0-Laplacian
  L0 = d1 d1^T (graph Laplacian of Q6: eigenvalues 2j with
  multiplicity C(6,j) -- verified numerically).
  Also homology of the 2-SKELETON only (d1, d2) -- the part that
  T190-T196 actually uses.

Outputs audits/Q6_CELL_HODGE.json.
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC


def faces_by_dim(n=6):
    """All cubical k-faces of the n-cube.

    A k-face = (free_axes tuple sorted, fixed_bits int) where fixed_bits
    gives the values of the NON-free axes.  Returns dict k -> list.
    """
    out = {k: [] for k in range(n + 1)}
    for k in range(n + 1):
        for S in itertools.combinations(range(n), k):
            free = set(S)
            fixed_axes = [a for a in range(n) if a not in free]
            for assign in range(1 << len(fixed_axes)):
                fixed = 0
                for i, a in enumerate(fixed_axes):
                    if (assign >> i) & 1:
                        fixed |= (1 << a)
                out[k].append((S, fixed))
    return out


def boundary_matrix(k, faces):
    """d_k: C_k -> C_{k-1} as dense matrix (rows=(k-1)-faces)."""
    lower = faces[k - 1]
    index = {f: i for i, f in enumerate(lower)}
    M = np.zeros((len(lower), len(faces[k])))
    for j, (S, fixed) in enumerate(faces[k]):
        S = list(S)
        for i, s in enumerate(S):
            sign = -1.0 if i % 2 else 1.0
            for val in (0, 1):
                S2 = tuple(x for x in S if x != s)
                # fixed bits of the subface: axis s -> val, other
                # non-free axes keep their fixed values
                nonfree = [a for a in range(6) if a not in S2]
                fb = 0
                for a in nonfree:
                    if a == s:
                        if val:
                            fb |= (1 << a)
                    elif (fixed >> a) & 1:
                        fb |= (1 << a)
                row = index.get((S2, fb))
                if row is None:
                    raise AssertionError("subface not found")
                M[row, j] += sign * val_sign(val)
    return M


def val_sign(val):
    return 1.0 if val == 1 else -1.0


def rank_svd(M, tol=1e-9):
    if M.size == 0:
        return 0
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * s[0]).sum()) if s[0] > 0 else 0


def run():
    faces = faces_by_dim(6)
    counts = {k: len(faces[k]) for k in faces}
    euler_full = sum(((-1) ** k) * counts[k] for k in counts)
    euler_boundary = sum(((-1) ** k) * counts[k] for k in counts
                         if k < 6)

    # boundary matrices d1..d6
    D = {}
    ddmax = 0.0
    for k in range(1, 7):
        D[k] = boundary_matrix(k, faces)
        if k >= 2:
            prod = D[k - 1] @ D[k]
            ddmax = max(ddmax, float(np.abs(prod).max()))

    ranks = {k: rank_svd(D[k]) for k in D}
    betti_full = {}
    for k in range(7):
        ck = counts[k]
        rk = ranks.get(k, 0)      # rank d_k : C_k -> C_{k-1}
        rk1 = ranks.get(k + 1, 0)  # rank d_{k+1}
        betti_full[k] = ck - rk - rk1

    # 2-skeleton homology (only d1, d2)
    b0 = counts[0] - ranks[1]
    b1 = counts[1] - ranks[1] - ranks[2]
    b2 = counts[2] - ranks[2]

    # 0-Laplacian spectrum (graph Laplacian of Q6)
    L0 = D[1] @ D[1].T
    eig = np.linalg.eigvalsh(L0)
    eig_r = np.round(eig, 6)
    # group by value
    uniq, mult = np.unique(eig_r, return_counts=True)
    lap_spec = {str(int(u)) if u == int(u) else str(u): int(m)
                for u, m in zip(uniq, mult)}
    expected = {str(2 * j): math.comb(6, j) for j in range(7)}

    out = {
        "f_vector_cubical_6cube": counts,
        "euler_full": euler_full,
        "euler_boundary_S5": euler_boundary,
        "boundary_squared_max": ddmax,
        "ranks_dk": {str(k): ranks[k] for k in ranks},
        "betti_full_complex": {str(k): betti_full[k]
                               for k in betti_full},
        "two_skeleton": {"b0": int(b0), "b1": int(b1), "b2": int(b2)},
        "L0_spectrum": lap_spec,
        "L0_expected_hypercube": expected,
        "L0_matches": lap_spec == expected,
        "flag_complex_note": "max clique in Q6 graph = 2, so the "
                             "clique/flag complex IS the graph; "
                             "the cubical complex is the correct "
                             "cellular structure",
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CELL_HODGE.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()
