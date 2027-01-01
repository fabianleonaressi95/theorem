#!/usr/bin/env python3
"""Exact GF(2^12) test for preservation of the fixed GF(8)-Desarguesian spread.

Input JSON:
  {"matrices":[{"id":"constraint-0","columns":[c0,...,c11]}, ...]}
Columns are 12-bit integers in the polynomial basis for
GF(2)[z]/(z^12+z^6+z^4+z+1), with column i = A(e_i).

No third-party dependencies.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

MODULUS = 0x1053
ALPHA = 0x002
GAMMA = 0x000  # filled by field exponentiation below
N = 12
MASK = (1 << N) - 1


def gf_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << N):
            a ^= MODULUS
    return out & MASK


def gf_pow(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = gf_mul(out, a)
        a = gf_mul(a, a)
        n >>= 1
    return out


BETA = gf_pow(ALPHA, 65)
GAMMA = gf_pow(ALPHA, 585)  # primitive element of the GF(8) subfield
GF8_STAR = tuple(gf_pow(GAMMA, j) for j in range(7))


def apply_columns(columns: list[int], x: int) -> int:
    y = 0
    i = 0
    while x:
        if x & 1:
            y ^= columns[i]
        x >>= 1
        i += 1
    return y


def rank_columns(columns: list[int]) -> int:
    pivots: dict[int, int] = {}
    for value in columns:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def spread_labels() -> dict[int, int]:
    """Map each nonzero field element to its GF(8)^* coset index."""
    labels: dict[int, int] = {}
    for r in range(585):
        representative = gf_pow(ALPHA, r)
        members = [gf_mul(representative, h) for h in GF8_STAR]
        for x in members:
            if x in labels and labels[x] != r:
                raise AssertionError("GF(8)^* cosets overlap")
            labels[x] = r
    if len(labels) != 4095:
        raise AssertionError(f"spread covers {len(labels)} nonzero elements, expected 4095")
    return labels


LABEL = spread_labels()


def audit_matrix(columns: list[int]) -> dict:
    if len(columns) != 12 or any(type(x) is not int or not 0 <= x <= MASK for x in columns):
        raise ValueError("columns must contain exactly 12 integers in [0,4095]")
    rank = rank_columns(columns)
    if rank != 12:
        return {"invertible": False, "rank": rank, "preserves_fixed_spread": False,
                "image_planes": 0, "reason": "matrix is singular"}

    image_plane_ids = set()
    bad_planes = []
    for r in range(585):
        representative = gf_pow(ALPHA, r)
        image_labels = {
            LABEL[apply_columns(columns, gf_mul(representative, h))]
            for h in GF8_STAR
        }
        if len(image_labels) != 1:
            bad_planes.append(r)
        else:
            image_plane_ids.update(image_labels)

    preserves = not bad_planes and len(image_plane_ids) == 585
    return {
        "invertible": True,
        "rank": rank,
        "preserves_fixed_spread": preserves,
        "image_planes": len(image_plane_ids),
        "bad_source_planes": bad_planes[:32],
        "bad_source_plane_count": len(bad_planes),
    }


def self_test() -> None:
    # Multiplication by alpha and Frobenius x -> x^2 are in GammaL(4,8).
    mul_alpha = [gf_mul(ALPHA, 1 << i) for i in range(12)]
    frobenius = [gf_mul(1 << i, 1 << i) for i in range(12)]
    for name, cols in (("mul_alpha", mul_alpha), ("frobenius_square", frobenius)):
        result = audit_matrix(cols)
        assert result["invertible"] and result["preserves_fixed_spread"], (name, result)
    assert BETA != 0 and GAMMA != 0
    print("SELF_TEST PASS: multiplication-by-alpha and Frobenius preserve the spread")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", help="JSON file containing a matrices array")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.input:
        payload = json.loads(Path(args.input).read_text())
        matrices = payload.get("matrices")
        if not isinstance(matrices, list):
            raise ValueError("input JSON must contain a 'matrices' list")
        results = []
        for item in matrices:
            result = audit_matrix(item["columns"])
            result["id"] = item.get("id")
            results.append(result)
        print(json.dumps({
            "field_modulus": hex(MODULUS),
            "gf8_generator": hex(GAMMA),
            "spread_planes": 585,
            "matrix_count": len(results),
            "preserving_count": sum(r["preserves_fixed_spread"] for r in results),
            "results": results,
        }, indent=2))


if __name__ == "__main__":
    main()
