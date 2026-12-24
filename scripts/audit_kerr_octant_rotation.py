#!/usr/bin/env python3
"""Exact sign audit of Kerr frame-dragging projected onto eight octants.

At fixed (r,theta), Kerr ZAMO angular velocity is omega=2*M*a*r/A.
With spin axis +z and octant sign vector n=(sx,sy,sz)/sqrt(3),
the local rotational vector is omega zhat cross n. This is an exact
finite sign certificate, not a full Kerr/FPS field-equation solution.
"""
from __future__ import annotations
import argparse
import json
from collections import Counter
from itertools import product
from pathlib import Path

SIGNS = tuple(product((-1, 1), repeat=3))

def octant_velocity(signs, omega_sign=1):
    sx, sy, _sz = signs
    return (-omega_sign * sy, omega_sign * sx, 0)

def kernel_entry(left, right, left_spin=1, right_spin=1):
    vl = octant_velocity(left, left_spin)
    vr = octant_velocity(right, right_spin)
    return (vl[0] * vr[0] + vl[1] * vr[1]) / 3

def exact_integer_kernel():
    return [[left[0]*right[0] + left[1]*right[1] for right in SIGNS]
            for left in SIGNS]

def rank_over_rationals(matrix):
    a = [list(map(float, row)) for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if abs(a[i][col]) > 1e-12), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x/p for x in a[rank]]
        for i in range(m):
            if i != rank:
                q = a[i][col]
                if abs(q) > 1e-12:
                    a[i] = [x-q*y for x,y in zip(a[i], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank

def build_report():
    b = exact_integer_kernel()
    counts = Counter(x for row in b for x in row)
    return {
        "model": "Kerr ZAMO frame-dragging sign kernel on eight octants",
        "octant_order": [list(s) for s in SIGNS],
        "kernel_times_3": b,
        "row_sums": [sum(row) for row in b],
        "column_sums": [sum(b[i][j] for i in range(8)) for j in range(8)],
        "entry_counts": {str(k): counts[k] for k in sorted(counts)},
        "negative_entries": sum(v for k,v in counts.items() if k < 0),
        "positive_entries": sum(v for k,v in counts.items() if k > 0),
        "zero_entries": counts[0],
        "rank": rank_over_rationals(b),
        "decomposition_dimensions": {"constant": 1, "row": 7, "column": 7, "mixed": 49},
        "kernel_support": "mixed 49-dimensional subspace; row and column means vanish",
        "spin_reversal": "a -> -a reverses each velocity; same-cap Gram kernel is unchanged, cross-cap kernel changes sign",
        "scope": "exact octant orientation/sign certificate; not a full Kerr/Frolov-Zelnikov solution"
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(build_report(), indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload, end="")

if __name__ == "__main__":
    main()
