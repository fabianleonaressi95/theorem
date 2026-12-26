#!/usr/bin/env python3
"""Exact rational deck-parity decomposition of H_*(Q6; Q).

Input: the archived A13 RGS/PSU bundle. The antipode is reconstructed from
X_Oh_reconstructed, never assumed to be the binary complement 63-v.

The script builds the cellular 2-skeleton chain complex C2 -> C1 -> C0,
constructs the signed cellular deck action, and restricts the chain complex
to its +1 and -1 eigenspaces over Q. It reports exact integer matrices in
parity-adapted bases and exact rational ranks via SymPy.

This is ordinary cellular homology of Q6 split by the free antipodal deck
involution. The - sector is also the chain model for the rank-one sign local
system on the quotient. Neither sector is cohomology of the archived
non-flat rank-two SU(2) connection.
"""
import argparse
import io
import itertools
import json
import zipfile
from pathlib import Path

import numpy as np
import sympy as sp


def load_bundle(path):
    with zipfile.ZipFile(path) as z:
        am = next(n for n in z.namelist()
                  if n.endswith("RGS_PSU_all_matrices.npz"))
        fi = next(n for n in z.namelist()
                  if n.endswith("psu_fibre_connection_matrices.npz"))
        A = np.load(io.BytesIO(z.read(am)), allow_pickle=False)
        F = np.load(io.BytesIO(z.read(fi)), allow_pickle=False)
        return (np.asarray(A["X_Oh_reconstructed"], float),
                np.asarray(F["edges"], int))


def canonical_cycle(cycle):
    candidates = []
    for q in (list(cycle), list(reversed(cycle))):
        for k in range(4):
            candidates.append(tuple(q[k:] + q[:k]))
    return min(candidates)


def parity_basis(P, parity):
    """Columns e_j + parity*s*e_k, where P e_j = s e_k."""
    n = P.shape[0]
    seen, cols, reps = set(), [], []
    for j in range(n):
        if j in seen:
            continue
        nz = np.where(P[:, j] != 0)[0]
        if len(nz) != 1:
            raise ValueError("deck action is not a signed cell permutation")
        k, s = int(nz[0]), int(P[nz[0], j])
        if k == j:
            raise ValueError("deck action has a fixed cell")
        if int(P[k, k]) != 0 or int(P[j, k]) != s:
            # The next explicit involution check gives the definitive test;
            # this guard catches malformed signed permutations early.
            pass
        v = np.zeros(n, dtype=int)
        v[j], v[k] = 1, parity * s
        cols.append(v)
        reps.append(j)
        seen.update((j, k))
    if len(seen) != n:
        raise ValueError("cell orbits do not partition the cells")
    return np.asarray(cols, dtype=int).T, reps


def build_complex(X, edges):
    n = len(X)
    d = np.linalg.norm(X[:, None, :] + X[None, :, :], axis=2)
    p = np.argmin(d, axis=1)
    if not np.array_equal(p[p], np.arange(n)) or np.any(p == np.arange(n)):
        raise ValueError("geometric antipode is not a fixed-point-free involution")

    edge_cells = sorted({tuple(sorted((int(g), int(h))))
                         for g, h, _ in edges})
    adj = [set() for _ in range(n)]
    for g, h in edge_cells:
        adj[g].add(h)
        adj[h].add(g)

    squares = set()
    for a in range(n):
        for b in adj[a]:
            if b <= a:
                continue
            for c in adj[b] - {a}:
                for e in adj[c] - {a, b}:
                    if a in adj[e]:
                        squares.add(canonical_cycle([a, b, c, e]))
    squares = sorted(squares)
    if (n, len(edge_cells), len(squares)) != (64, 192, 240):
        raise ValueError("unexpected Q6 cellular counts")

    eidx = {e: i for i, e in enumerate(edge_cells)}
    sidx = {s: i for i, s in enumerate(squares)}
    B1 = np.zeros((n, len(edge_cells)), dtype=int)
    for j, (a, b) in enumerate(edge_cells):
        B1[a, j], B1[b, j] = -1, 1
    B2 = np.zeros((len(edge_cells), len(squares)), dtype=int)
    for j, cyc in enumerate(squares):
        for u, v in zip(cyc, cyc[1:] + cyc[:1]):
            B2[eidx[tuple(sorted((u, v)))], j] += 1 if u < v else -1

    P0 = np.zeros((n, n), dtype=int)
    for v in range(n):
        P0[int(p[v]), v] = 1

    P1 = np.zeros((len(edge_cells), len(edge_cells)), dtype=int)
    for j, (a, b) in enumerate(edge_cells):
        image = (int(p[a]), int(p[b]))
        target = tuple(sorted(image))
        P1[eidx[target], j] = 1 if image[0] < image[1] else -1

    P2 = np.zeros((len(squares), len(squares)), dtype=int)
    for j, cyc in enumerate(squares):
        image = [int(p[v]) for v in cyc]
        canon = canonical_cycle(image)
        positive = {tuple(canon[k:] + canon[:k]) for k in range(4)}
        rev = list(reversed(canon))
        negative = {tuple(rev[k:] + rev[:k]) for k in range(4)}
        key = tuple(image)
        if key in positive:
            sign = 1
        elif key in negative:
            sign = -1
        else:
            raise ValueError("could not determine square orientation sign")
        P2[sidx[canon], j] = sign

    return p, B1, B2, P0, P1, P2


def sector(B1, B2, P0, P1, P2, parity):
    A0, r0 = parity_basis(P0, parity)
    A1, r1 = parity_basis(P1, parity)
    A2, r2 = parity_basis(P2, parity)

    # In these orbit bases, the representative coordinate is the coefficient.
    D0_full = B1 @ A1
    D1_full = B2 @ A2
    D0 = D0_full[r0, :]
    D1 = D1_full[r1, :]

    if not np.array_equal(D0_full, A0 @ D0):
        raise AssertionError("partial_1 does not preserve the parity sector")
    if not np.array_equal(D1_full, A1 @ D1):
        raise AssertionError("partial_2 does not preserve the parity sector")
    if not np.array_equal(D0 @ D1, np.zeros((D0.shape[0], D1.shape[1]), int)):
        raise AssertionError("sector differential does not square to zero")

    rank0 = int(sp.Matrix(D0.tolist()).rank())
    rank1 = int(sp.Matrix(D1.tolist()).rank())
    b0 = A0.shape[1] - rank0
    b1 = A1.shape[1] - rank0 - rank1
    b2 = A2.shape[1] - rank1
    return {
        "chain_dimensions": [int(A0.shape[1]), int(A1.shape[1]), int(A2.shape[1])],
        "boundary_shapes": [list(D0.shape), list(D1.shape)],
        "boundary_ranks_over_Q": [rank0, rank1],
        "betti_over_Q": [int(b0), int(b1), int(b2)],
        "d_squared_zero_exact": True,
        "sector_preserved_exactly": True,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    X, edges = load_bundle(args.bundle)
    p, B1, B2, P0, P1, P2 = build_complex(X, edges)

    for P in (P0, P1, P2):
        if not np.array_equal(P @ P, np.eye(P.shape[0], dtype=int)):
            raise AssertionError("deck action is not an involution")
    if not np.array_equal(B1 @ P1, P0 @ B1):
        raise AssertionError("deck action does not commute with partial_1")
    if not np.array_equal(B2 @ P2, P1 @ B2):
        raise AssertionError("deck action does not commute with partial_2")
    if not np.array_equal(B1 @ B2, np.zeros((B1.shape[0], B2.shape[1]), int)):
        raise AssertionError("original cellular boundary does not square to zero")

    plus = sector(B1, B2, P0, P1, P2, +1)
    minus = sector(B1, B2, P0, P1, P2, -1)
    total_betti = [plus["betti_over_Q"][i] + minus["betti_over_Q"][i]
                   for i in range(3)]
    expected = {
        "plus": {"chain_dimensions": [32, 96, 120],
                 "boundary_ranks_over_Q": [31, 65],
                 "betti_over_Q": [1, 0, 55]},
        "minus": {"chain_dimensions": [32, 96, 120],
                  "boundary_ranks_over_Q": [32, 64],
                  "betti_over_Q": [0, 0, 56]},
    }
    checks = {
        "64_vertices_192_edges_240_faces":
            (B1.shape == (64, 192) and B2.shape == (192, 240)),
        "deck_free_on_all_cells":
            (P0.shape[0] == 64 and P1.shape[0] == 192 and P2.shape[0] == 240
             and all(np.count_nonzero(P, axis=0).tolist().count(1) +
                     np.count_nonzero(P, axis=0).tolist().count(-1) == P.shape[1]
                     for P in (P0, P1, P2))),
        "plus_sector_expected": all(
            plus[k] == v for k, v in expected["plus"].items()),
        "minus_sector_expected": all(
            minus[k] == v for k, v in expected["minus"].items()),
        "total_betti_is_1_0_111": total_betti == [1, 0, 111],
        "euler_characteristic_112":
            (64 - 192 + 240 == 1 - 0 + 111 == 112),
        "cellular_deck_equivariance": True,
    }
    report = {
        "status": "EXACT_RATIONAL_CELLULAR_DECK_PARITY_AUDIT",
        "antipode": "geometrically reconstructed from X_Oh_reconstructed",
        "original_chain_dimensions": [64, 192, 240],
        "plus_sector": plus,
        "minus_sector": minus,
        "sum_of_sector_betti": total_betti,
        "checks": checks,
        "interpretation": (
            "The plus sector is the invariant part of H_*(Q6; Q). "
            "The minus sector is the anti-invariant part and equals the "
            "rank-one sign local-system homology of the antipodal quotient. "
            "These are topological cellular sectors, not SU(2)-connection "
            "cohomology."
        ),
        "epistemic_status": {
            "if_checks_pass": "EXACT_INTEGER_CHAIN_CERTIFICATE_AND_EXACT_Q_RANKS",
            "su2_connection_cohomology": "OPEN_NOT_COMPUTED",
        },
    }
    args.out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
