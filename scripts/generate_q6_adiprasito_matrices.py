#!/usr/bin/env python3
"""Generate and exactly audit the cubical Q6 and torus Lefschetz matrices.

Requires Python 3 and sympy. Run:
    python scripts/generate_q6_adiprasito_matrices.py
    python scripts/generate_q6_adiprasito_matrices.py --check
"""
from __future__ import annotations
import argparse
import csv
from itertools import combinations
from pathlib import Path
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "q6_adiprasito"


def write_csv(path: Path, matrix):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        csv.writer(f).writerows(matrix.tolist())


def read_csv(path: Path):
    with path.open(newline="") as f:
        return sp.Matrix([[int(x) for x in row] for row in csv.reader(f)])


def build_cubical():
    vertices = list(range(64))
    edges = [(v, i) for v in vertices for i in range(6) if not (v >> i) & 1]
    faces = [(v, i, j) for v in vertices for i, j in combinations(range(6), 2)
             if not ((v >> i) & 1) and not ((v >> j) & 1)]
    cubes = [(v, i, j, k) for v in vertices for i, j, k in combinations(range(6), 3)
             if not ((v >> i) & 1) and not ((v >> j) & 1) and not ((v >> k) & 1)]
    ei = {e: n for n, e in enumerate(edges)}
    fi = {f: n for n, f in enumerate(faces)}
    D0 = sp.zeros(len(edges), 64)
    for r, (v, i) in enumerate(edges):
        D0[r, v] = -1
        D0[r, v | (1 << i)] = 1
    D1 = sp.zeros(len(faces), len(edges))
    for r, (v, i, j) in enumerate(faces):
        D1[r, ei[(v | (1 << i), j)]] += 1
        D1[r, ei[(v, j)]] -= 1
        D1[r, ei[(v | (1 << j), i)]] -= 1
        D1[r, ei[(v, i)]] += 1
    D2 = sp.zeros(len(cubes), len(faces))
    for r, (v, i, j, k) in enumerate(cubes):
        dims = (i, j, k)
        for t, axis in enumerate(dims):
            rem = tuple(sorted(x for x in dims if x != axis))
            sign = 1 if t % 2 == 0 else -1
            D2[r, fi[(v | (1 << axis), *rem)]] += sign
            D2[r, fi[(v, *rem)]] -= sign
    return D0, D1, D2


def wedge(A, B):
    if set(A) & set(B):
        return (), 0
    inversions = sum(1 for x in A for y in B if x > y)
    return tuple(sorted(A + B)), (-1 if inversions % 2 else 1)


def lef_matrix(k):
    src = list(combinations(range(6), k))
    tgt = list(combinations(range(6), 6-k))
    target_index = {s: i for i, s in enumerate(tgt)}
    omega = ((0, 1), (2, 3), (4, 5))
    power = 3-k
    M = sp.zeros(len(tgt), len(src))
    for col, S in enumerate(src):
        state = {S: 1}
        for _ in range(power):
            nxt = {}
            for A, coeff in state.items():
                for B in omega:
                    U, sign = wedge(A, B)
                    if U:
                        nxt[U] = nxt.get(U, 0) + coeff * sign
            state = nxt
        for U, coeff in state.items():
            M[target_index[U], col] = coeff
    return M


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    D0, D1, D2 = build_cubical()
    matrices = {
        "D0_192x64.csv": D0,
        "D1_240x192.csv": D1,
        "D2_160x240.csv": D2,
    }
    for k in range(4):
        M = lef_matrix(k)
        matrices[f"torus_L{3-k}_H{k}_to_H{6-k}.csv"] = M
    if not args.check:
        for name, M in matrices.items():
            write_csv(OUT / name, M)
    else:
        for name, M in matrices.items():
            disk = read_csv(OUT / name)
            assert disk == M, f"CSV mismatch: {name}"
    assert D0.shape == (192, 64)
    assert D1.shape == (240, 192)
    assert D2.shape == (160, 240)
    assert D1 * D0 == sp.zeros(240, 64)
    assert D2 * D1 == sp.zeros(160, 192)
    assert D0.rank() == 63
    assert D1.rank() == 129
    assert D2.rank() == 111
    assert D1.rows - D1.rank() == 111
    expected = [(1, 1, 6), (6, 6, 64), (15, 15, -2), (20, 20, 1)]
    for k, (nrows, ncols, det) in enumerate(expected):
        M = lef_matrix(k)
        assert M.shape == (nrows, ncols)
        assert M.rank() == nrows == ncols
        assert M.det() == det, (k, M.det(), det)
    print("PASS: cubical dimensions, chain identities, exact ranks, and torus Lefschetz determinants")


if __name__ == "__main__":
    main()
