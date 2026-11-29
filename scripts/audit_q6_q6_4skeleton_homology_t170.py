#!/usr/bin/env python3
"""Exact rational homology audit of the Q6 cubical 4-skeleton."""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json


def cells(k):
    out = []
    for axes in combinations(range(6), k):
        fixed = [i for i in range(6) if i not in axes]
        for bits in range(1 << len(fixed)):
            base = 0
            for j, axis in enumerate(fixed):
                if (bits >> j) & 1:
                    base |= 1 << axis
            out.append((base, tuple(axes)))
    return out


def boundary(k):
    lower = cells(k - 1)
    upper = cells(k)
    index = {cell: i for i, cell in enumerate(lower)}
    matrix = [[0 for _ in upper] for _ in lower]
    for col, (base, axes) in enumerate(upper):
        for j, axis in enumerate(axes):
            face_axes = tuple(a for a in axes if a != axis)
            low = (base, face_axes)
            high = (base | (1 << axis), face_axes)
            sign = 1 if j % 2 == 0 else -1
            matrix[index[high]][col] += sign
            matrix[index[low]][col] -= sign
    return matrix


def rank_over_q(matrix):
    """Exact Gaussian elimination over Q; matrices here are at most 240x160."""
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    nrows, ncols = len(a), len(a[0])
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(pivot_row + 1, nrows):
            if a[r][col]:
                factor = a[r][col]
                for c in range(col, ncols):
                    a[r][c] -= factor * a[pivot_row][c]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def audit():
    counts = [len(cells(k)) for k in range(5)]
    ranks = {k: rank_over_q(boundary(k)) for k in range(1, 6)}
    b4 = counts[4] - ranks[4]
    b3 = counts[3] - ranks[3] - ranks[4]
    b2 = counts[2] - ranks[2] - ranks[3]
    b1 = counts[1] - ranks[1] - ranks[2]
    b0 = counts[0] - ranks[1]
    betti = [b0, b1, b2, b3, b4]
    euler = sum((1 if k % 2 == 0 else -1) * counts[k] for k in range(5))
    return {
        "status": "EXACT_Q6_CUBICAL_4_SKELETON_HOMOLOGY",
        "cell_counts_C0_to_C4": counts,
        "boundary_ranks_d1_to_d5": {str(k): ranks[k] for k in ranks},
        "betti_numbers_H0_to_H4": betti,
        "euler_characteristic": euler,
        "H4_rank": b4,
        "connected_compact_4_manifold_top_homology_rank_bound": 1,
        "homotopy_equivalent_connected_4_manifold_possible": bool(b4 <= 1),
        "interpretation": (
            "The raw Q6 cubical 4-skeleton has H4=Z^11. A connected compact "
            "4-manifold has top integral homology rank 0 if it has boundary, "
            "and rank at most 1 if closed. No connected PL 4-manifold can be "
            "homotopy equivalent to this raw 4-skeleton."
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["cell_counts_C0_to_C4"] != [64, 192, 240, 160, 60]:
        raise SystemExit("unexpected Q6 4-skeleton cell counts")
    if report["boundary_ranks_d1_to_d5"] != {"1": 63, "2": 129, "3": 111, "4": 49, "5": 11}:
        raise SystemExit("exact boundary rank mismatch")
    if report["betti_numbers_H0_to_H4"] != [1, 0, 0, 0, 11]:
        raise SystemExit("Q6 4-skeleton Betti numbers mismatch")
    if report["homotopy_equivalent_connected_4_manifold_possible"]:
        raise SystemExit("unexpectedly compatible with a connected 4-manifold")
