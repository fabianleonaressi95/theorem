#!/usr/bin/env python3
"""Exact Fano-spread intersection audit for transported DQI quadratic targets.

Input JSON:
  {"matrices":[{"id":"...", "columns":[12 integers]}]}

IMPORTANT: columns are the 12x12 binary matrix A in the nested DQI
phi-coordinate basis (a,b,c,d), three bits per GF(8) coordinate.
The ambient field vectors and the 585 spread planes use the polynomial
basis of GF(2)[z]/(z^12+z^6+z^4+z+1).

For each A this computes q_A(v)=q(A^{-1} B^{-1}v), where B maps nested
coordinates to polynomial coordinates and q(a,b,c,d)=a.c+b.d over F2.
It then counts q_A=1 points on each original Fano plane.
No third-party dependencies.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
from collections import Counter

MODULUS = 0x1053
ALPHA = 0x002
MASK = 0xFFF
N = 12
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

GAMMA = gf_pow(ALPHA, 585)
GF8_STAR = tuple(gf_pow(GAMMA, j) for j in range(7))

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

B_INV = inverse_columns(BASIS_COLUMNS)

def q_hyperbolic(u: int) -> int:
    a, b, c, d = u & 7, (u >> 3) & 7, (u >> 6) & 7, (u >> 9) & 7
    return ((a & c).bit_count() + (b & d).bit_count()) & 1

def spread_planes() -> list[tuple[int,...]]:
    planes = []
    for r in range(585):
        rep = gf_pow(ALPHA, r)
        planes.append(tuple(gf_mul(rep,h) for h in GF8_STAR))
    flat = {x for plane in planes for x in plane}
    if len(flat) != 4095: raise AssertionError("spread does not partition F*")
    return planes

SPREAD = spread_planes()

def audit(columns: list[int]) -> dict:
    inv_a = inverse_columns(columns)
    counts = Counter()
    plane_counts = []
    for r, plane in enumerate(SPREAD):
        n = 0
        for v in plane:
            nested = apply(B_INV, v)
            pulled_back = apply(inv_a, nested)
            n += q_hyperbolic(pulled_back)
        counts[n] += 1
        plane_counts.append(n)
    return {
        "invertible": True,
        "plane_intersection_histogram": {str(k): counts.get(k,0) for k in (0,2,4,6)},
        "total_target_points_on_spread": sum(plane_counts),
        "planes": len(plane_counts),
        "plane_counts": plane_counts,
    }

def self_test() -> None:
    identity = [1 << i for i in range(N)]
    result = audit(identity)
    expected = {"0":45, "2":180, "4":252, "6":108}
    assert result["plane_intersection_histogram"] == expected, result
    assert result["total_target_points_on_spread"] == 2016, result
    print("SELF_TEST PASS: identity reproduces 45/180/252/108 and total 2016")

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("input", nargs="?")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test: self_test()
    if args.input:
        payload = json.loads(Path(args.input).read_text())
        matrices = payload.get("matrices")
        if not isinstance(matrices,list): raise ValueError("input JSON needs matrices list")
        results = []
        for item in matrices:
            result = audit(item["columns"]); result["id"] = item.get("id")
            results.append(result)
        print(json.dumps({"basis":"nested (a,b,c,d), 3 bits each",
            "field_modulus":hex(MODULUS), "spread_planes":585,
            "matrix_count":len(results), "results":results}, indent=2))

if __name__ == "__main__":
    main()
