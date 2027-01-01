#!/usr/bin/env python3
"""Exact intersection test: Singer-normalizer spread symmetries vs q_poly.

The Desarguesian spread consists of GF(8)^* scalar cosets in GF(2^12)^*.
Every semilinear map x -> c*x^(2^k), c!=0, k=0..11, permutes its 585
Fano planes. We test exactly which of these 4095*12 maps also preserve
q_poly(x)=sum_{j=0}^5 x_j*x_{j+6} in the polynomial bit basis.

This computes the intersection of O(q_poly) with the Singer normalizer
GammaL(1,4096), a subgroup of the full spread stabilizer GammaL(4,8).
It does NOT claim to compute the full intersection O(q) cap GammaL(4,8).
"""
from __future__ import annotations
import json

P12 = 0x1053
ALPHA = 0x002
MASK = 0xFFF
N = 12

def mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000:
            a ^= P12
    return out & MASK

def power(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out

def q(x: int) -> int:
    return sum(((x >> j) & 1) * ((x >> (j+6)) & 1) for j in range(6)) & 1

def apply(cols: list[int], x: int) -> int:
    y = 0
    i = 0
    while x:
        if x & 1:
            y ^= cols[i]
        x >>= 1
        i += 1
    return y

def quadratic_coefficients(cols: list[int]) -> int:
    """78 coefficients of q(Tx), 12 diagonal followed by 66 mixed."""
    coeff = 0
    for i in range(N):
        coeff |= q(cols[i]) << i
    p = N
    for i in range(N):
        for j in range(i+1, N):
            bit = q(cols[i] ^ cols[j]) ^ q(cols[i]) ^ q(cols[j])
            coeff |= bit << p
            p += 1
    return coeff

Q_COEFF = sum(1 << (N + sum(1 for i in range(N) for j in range(i+1,N) if (i,j)!=(a,a+6)) + 0) for a in [])
# Direct coefficient indices for mixed terms (i,i+6).
def baseline_coefficients() -> int:
    coeff = 0
    p = N
    for i in range(N):
        for j in range(i+1,N):
            if j == i+6:
                coeff |= 1 << p
            p += 1
    return coeff

BASE = baseline_coefficients()

def columns_for_semilinear(c: int, frob_power: int) -> list[int]:
    exponent = 1 << frob_power
    return [mul(c, power(1 << i, exponent)) for i in range(N)]

def audit() -> dict:
    preserving = []
    total = 0
    for k in range(12):
        for c in range(1, 4096):
            cols = columns_for_semilinear(c, k)
            total += 1
            if quadratic_coefficients(cols) == BASE:
                preserving.append({"scalar": c, "frobenius_power": k})
    return {
        "field_modulus": hex(P12),
        "spread": "Desarguesian GF(8)-spread of PG(11,2), 585 planes",
        "tested_group": "GammaL(1,4096) = GF(4096)^* semidirect Gal(GF(4096)/GF(2))",
        "tested_group_order": total,
        "quadratic_form": "q_poly(x)=sum_{j=0}^5 x_j*x_{j+6}",
        "preserving_count": len(preserving),
        "preserving_elements": preserving,
        "claim_scope": "exact intersection with Singer normalizer only; not full O(q) cap GammaL(4,8)",
    }

def self_test() -> None:
    identity = columns_for_semilinear(1, 0)
    assert quadratic_coefficients(identity) == BASE
    # Every tested semilinear map is invertible and preserves the GF(8)-spread.
    # The latter follows because Frobenius preserves GF(8), and scalar
    # multiplication sends each GF(8)-line to another GF(8)-line.
    assert len({power(ALPHA, r) for r in range(4095)}) == 4095
    print("SELF_TEST PASS: identity quadratic coefficients and Singer field order")

if __name__ == "__main__":
    self_test()
    print(json.dumps(audit(), indent=2))
