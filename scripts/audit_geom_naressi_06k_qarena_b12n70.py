#!/usr/bin/env python3
"""Regenerate QArena b12-n70 OPI twists and audit them against the fixed Fano spread.

The QArena instance generator is specified publicly by SplitMix64 with seed
(q << 32) | n, q=4096, n=70. This script regenerates the 4095 row-mask
matrices H_y, converts each target q_poly(H_y v)=1 into the 06J convention
q(A_y^{-1} B^{-1}v)=1, and computes the exact 585-plane intersection
histogram. All arithmetic is over GF(2); no third-party dependencies.

The script is intentionally separate from 06J: 06J accepts explicit matrices;
06K regenerates the published deterministic QArena draw from its seed.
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
BASIS_COLUMNS = [
    0x001, 0x3A9, 0x4AE, 0x3EF, 0x46A, 0x609,
    0x290, 0x08E, 0x6DA, 0x9D0, 0x6D8, 0x54C,
]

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

def inverse_columns(cols: list[int]) -> list[int]:
    if len(cols) != N or any(type(x) is not int or not 0 <= x <= MASK for x in cols):
        raise ValueError("matrix must have 12 columns in [0,4095]")
    rows = []
    for r in range(N):
        left = sum(((cols[c] >> r) & 1) << c for c in range(N))
        rows.append(left | (1 << (N+r)))
    for c in range(N):
        pivot = next((r for r in range(c,N) if (rows[r] >> c) & 1), None)
        if pivot is None: raise ValueError("matrix is singular")
        rows[c], rows[pivot] = rows[pivot], rows[c]
        for r in range(N):
            if r != c and ((rows[r] >> c) & 1): rows[r] ^= rows[c]
    inv_rows = [row >> N for row in rows]
    return [sum(((inv_rows[r] >> c) & 1) << r for r in range(N)) for c in range(N)]

def compose(left: list[int], right: list[int]) -> list[int]:
    """Columns of left*right."""
    return [apply(left, col) for col in right]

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

def draw_H_columns(rng: SplitMix64) -> list[int]:
    while True:
        row_masks = [rng.U(Q) for _ in range(N)]
        cols = [sum(((row_masks[r] >> c) & 1) << r for r in range(N)) for c in range(N)]
        if rank12(cols): return cols

B = BASIS_COLUMNS
B_INV = inverse_columns(B)
GAMMA = gf_pow(ALPHA, 585)
GF8_STAR = tuple(gf_pow(GAMMA, j) for j in range(7))
SPREAD = tuple(tuple(gf_mul(gf_pow(ALPHA, r), h) for h in GF8_STAR) for r in range(585))
if len({x for plane in SPREAD for x in plane}) != POINTS:
    raise AssertionError("Fano spread does not partition GF(2^12)^*")

def q_poly(x: int) -> int:
    """QArena target quadratic form in polynomial-basis coordinates."""
    return ((x & 0x3F) & ((x >> 6) & 0x3F)).bit_count() & 1

def q_nested(x: int) -> int:
    a, b, c, d = x & 7, (x >> 3) & 7, (x >> 6) & 7, (x >> 9) & 7
    return ((a & c).bit_count() + (b & d).bit_count()) & 1

def audit_A(A_cols: list[int]) -> dict:
    inv_a = inverse_columns(A_cols)
    counts = Counter()
    plane_counts = []
    for plane in SPREAD:
        hits = 0
        for v in plane:
            nested = apply(B_INV, v)
            hits += q_nested(apply(inv_a, nested))
        counts[hits] += 1
        plane_counts.append(hits)
    return {
        "histogram": {str(k): counts.get(k, 0) for k in (0,2,4,6)},
        "target_points": sum(plane_counts),
        "plane_counts": plane_counts,
    }

def audit_instance() -> dict:
    rng = SplitMix64(SEED)
    hist = Counter()
    target_total = 0
    all_plane_counts = [0] * 585
    for idx in range(POINTS):
        # QArena publishes H_y row masks in polynomial-basis bit order.
        H_cols = draw_H_columns(rng)
        H_inv = inverse_columns(H_cols)
        # 06J uses q(A^-1 B^-1 v); choose A=B^-1 H^-1 B, hence
        # A^-1 B^-1 v = B^-1 H v and q_nested(...) = q_poly(H v).
        A_cols = compose(B_INV, compose(H_inv, B))
        result = audit_A(A_cols)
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
    identity = [1 << i for i in range(N)]
    # For H=I, A=B^-1 I B=I; this is the exact 06J regression.
    result = audit_A(identity)
    expected = {"0":45, "2":180, "4":252, "6":108}
    assert result["histogram"] == expected, result
    assert result["target_points"] == 2016, result
    # Matrix conversion identity: H=I must induce A=I.
    A = compose(B_INV, compose(identity, B))
    assert A == identity, A
    print("SELF_TEST PASS: QArena coordinate conversion and 06J identity regression")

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
