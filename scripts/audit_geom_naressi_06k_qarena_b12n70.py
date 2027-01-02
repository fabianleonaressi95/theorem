#!/usr/bin/env python3
"""Regenerate QArena b12-n70 twists and audit them on the fixed Fano spread.

QArena defines H_y by 12 row masks in polynomial-basis bit order and
F_y={v : q_poly(H_y v)=1}, q_poly(x)=sum_{j=0}^5 x_j*x_{j+6} mod 2.
This auditor applies H_y directly in polynomial coordinates to each point
of each of the 585 fixed spread planes. It deliberately does NOT identify
the polynomial-basis quadratic form with the separate nested-coordinate
quadratic form used by GEOM-NARESSI-06J.

All arithmetic is exact over GF(2); standard library only.
"""
from __future__ import annotations
import argparse, json
from collections import Counter

MODULUS = 0x1053
ALPHA = 0x002
MASK = 0xFFF
N = 12
Q = 1 << N
POINTS = Q - 1
COEFFICIENTS = 70
SEED = (Q << 32) | COEFFICIENTS

def gf_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1: out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << N): a ^= MODULUS
    return out & MASK

def gf_pow(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1: out = gf_mul(out, a)
        a = gf_mul(a, a); n >>= 1
    return out

def apply(cols: list[int], x: int) -> int:
    y = 0; i = 0
    while x:
        if x & 1: y ^= cols[i]
        x >>= 1; i += 1
    return y

def row_masks_to_columns(rows: list[int]) -> list[int]:
    if len(rows) != N or any(type(x) is not int or not 0 <= x < Q for x in rows):
        raise ValueError("matrix must have 12 row masks in [0,4095]")
    return [sum(((rows[r] >> c) & 1) << r for r in range(N)) for c in range(N)]

def rank12(cols: list[int]) -> bool:
    rows = [sum(((cols[c] >> r) & 1) << c for c in range(N)) for r in range(N)]
    rank = 0
    for c in range(N):
        p = next((r for r in range(rank,N) if (rows[r] >> c) & 1), None)
        if p is None: continue
        rows[rank], rows[p] = rows[p], rows[rank]
        for r in range(N):
            if r != rank and ((rows[r] >> c) & 1): rows[r] ^= rows[rank]
        rank += 1
    return rank == N

class SplitMix64:
    def __init__(self, seed: int):
        self.state = seed & ((1 << 64) - 1)
    def word(self) -> int:
        mask64 = (1 << 64) - 1
        self.state = (self.state + 0x9E3779B97F4A7C15) & mask64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & mask64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & mask64
        return z ^ (z >> 31)
    def U(self, k: int) -> int:
        limit = (1 << 64) - ((1 << 64) % k)
        while True:
            x = self.word()
            if x < limit: return x % k

def draw_H_rows(rng: SplitMix64) -> list[int]:
    while True:
        rows = [rng.U(Q) for _ in range(N)]
        if rank12(row_masks_to_columns(rows)): return rows

GAMMA = gf_pow(ALPHA, 585)
GF8_STAR = tuple(gf_pow(GAMMA, j) for j in range(7))
SPREAD = tuple(tuple(gf_mul(gf_pow(ALPHA, r), h) for h in GF8_STAR) for r in range(585))
if len({x for plane in SPREAD for x in plane}) != POINTS:
    raise AssertionError("Fano spread does not partition GF(2^12)^*")

def q_poly(x: int) -> int:
    return (((x & 0x3F) & ((x >> 6) & 0x3F)).bit_count()) & 1

def audit_H_rows(rows: list[int]) -> dict:
    H_cols = row_masks_to_columns(rows)
    if not rank12(H_cols): raise ValueError("H_y is singular")
    counts = Counter()
    plane_counts = []
    for plane in SPREAD:
        hits = sum(q_poly(apply(H_cols, v)) for v in plane)
        if hits not in (0,2,4,6):
            raise AssertionError(f"unexpected odd intersection {hits}")
        counts[hits] += 1
        plane_counts.append(hits)
    total = sum(plane_counts)
    if total != 2016:
        raise AssertionError(f"target cardinality mismatch: {total}")
    return {
        "histogram": {str(k): counts.get(k, 0) for k in (0,2,4,6)},
        "target_points": total,
        "plane_counts": plane_counts,
    }

def audit_instance() -> dict:
    rng = SplitMix64(SEED)
    hist = Counter()
    target_total = 0
    all_plane_counts = [0] * 585
    for _ in range(POINTS):
        rows = draw_H_rows(rng)
        result = audit_H_rows(rows)
        for k, count in result["histogram"].items(): hist[int(k)] += count
        target_total += result["target_points"]
        for j, count in enumerate(result["plane_counts"]):
            all_plane_counts[j] += count
    return {
        "instance": "b12-n70",
        "seed": SEED,
        "field_modulus": hex(MODULUS),
        "points": POINTS,
        "matrices_regenerated": POINTS,
        "planes_per_twist": 585,
        "histogram_over_all_twist_plane_pairs": {str(k): hist.get(k,0) for k in (0,2,4,6)},
        "total_hits_over_all_twist_plane_pairs": target_total,
        "expected_target_points_per_twist": 2016,
        "aggregate_plane_counts_across_twists": all_plane_counts,
    }

def self_test() -> None:
    identity_rows = [1 << i for i in range(N)]
    result = audit_H_rows(identity_rows)
    assert sum(result["histogram"].values()) == 585, result
    assert result["target_points"] == 2016, result
    assert sum(result["plane_counts"]) == 2016, result
    print("SELF_TEST PASS: identity twist covers 585 planes and exactly 2016 target points")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--audit-instance", action="store_true")
    args = parser.parse_args()
    if args.self_test: self_test()
    if args.audit_instance:
        print(json.dumps(audit_instance(), indent=2))

if __name__ == "__main__":
    main()
