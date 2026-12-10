#!/usr/bin/env python3
"""Attempt a validated interval solve of G c = t by a contraction bound.

Input is the outward-decimal interval Gram matrix emitted by
q6_ahk_degree5_moments_interval.py. A decimal midpoint inverse is used only as
a fixed preconditioner; the proof test uses interval bounds for I-BG and the
preconditioned residual. If the contraction factor is not < 1, the script
reports OPEN and emits no coefficient enclosure.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import mpmath as mp
try:
    from .q6_ahk_degree5_riesz_numeric import gap_basis
    from .q6_ahk_degree5_chow_vector import orbit_records
except ImportError:
    from q6_ahk_degree5_riesz_numeric import gap_basis
    from q6_ahk_degree5_chow_vector import orbit_records


def read_gram(path):
    n = 126
    lower = [[None]*n for _ in range(n)]
    upper = [[None]*n for _ in range(n)]
    with Path(path).open(newline="") as handle:
        for row in csv.DictReader(handle):
            i, j = int(row["row"])-1, int(row["column"])-1
            lower[i][j] = row["lower"]
            upper[i][j] = row["upper"]
    if any(lower[i][j] is None for i in range(n) for j in range(n)):
        raise ValueError("interval Gram CSV is incomplete")
    return lower, upper


def solve(input_csv, output_json, dps=70):
    mp.mp.dps = dps
    mp.iv.dps = dps
    lo, hi = read_gram(input_csv)
    n = 126
    Aiv = [[mp.iv.mpf([lo[i][j], hi[i][j]]) for j in range(n)]
           for i in range(n)]
    Amid = mp.matrix(n)
    for i in range(n):
        for j in range(n):
            Amid[i,j] = (mp.mpf(lo[i][j]) + mp.mpf(hi[i][j]))/2

    # Fixed decimal preconditioner B. Its invertibility is not assumed:
    # q<1 below implies B*G is invertible, hence B and G are invertible.
    Bmid = Amid**-1
    Bdec = [[mp.nstr(Bmid[i,j], dps-8) for j in range(n)]
            for i in range(n)]
    Biv = [[mp.iv.mpf(Bdec[i][j]) for j in range(n)] for i in range(n)]

    target = [mp.mpf(row["degree_coordinate"]) for row in orbit_records()]
    if len(target) != n:
        raise AssertionError("target Chow vector has wrong dimension")
    xmid = Bmid * mp.matrix(target)
    xdec = [mp.nstr(xmid[i], dps-8) for i in range(n)]
    xiv = [mp.iv.mpf(value) for value in xdec]

    # E = I - B G, evaluated with outward interval operations.
    q = mp.mpf(0)
    for i in range(n):
        row_sum = mp.mpf(0)
        for j in range(n):
            product = sum(Biv[i][k] * Aiv[k][j] for k in range(n))
            eij = (mp.iv.mpf(1) if i == j else mp.iv.mpf(0)) - product
            magnitude = max(abs(mp.mpf(eij.a)), abs(mp.mpf(eij.b)))
            row_sum += magnitude
        q = max(q, row_sum)

    # r = B (t - G x0), also enclosed with interval arithmetic.
    rmax = mp.mpf(0)
    for i in range(n):
        residual = mp.iv.mpf(0)
        for j in range(n):
            gx = sum(Aiv[j][k] * xiv[k] for k in range(n))
            residual += Biv[i][j] * (mp.iv.mpf(target[j]) - gx)
        rmax = max(rmax, abs(mp.mpf(residual.a)), abs(mp.mpf(residual.b)))

    status = "OPEN_CONTRACTION_NOT_ESTABLISHED"
    radius = None
    coefficients = None
    if q < 1:
        radius = rmax/(1-q)
        coefficients = [
            {
                "index": i+1,
                "lower": mp.nstr(mp.mpf(xdec[i])-radius, dps-8),
                "upper": mp.nstr(mp.mpf(xdec[i])+radius, dps-8),
            }
            for i in range(n)
        ]
        status = "VALIDATED_UNIFORM_CONTRACTION_ENCLOSURE"

    payload = {
        "status": status,
        "matrix_dimension": n,
        "preconditioner": "decimal midpoint inverse; validated only through interval I-BG",
        "contraction_factor_upper_bound": mp.nstr(q, 16),
        "preconditioned_residual_infinity_upper_bound": mp.nstr(rmax, 16),
        "coefficient_box_radius_infinity": None if radius is None else mp.nstr(radius, 16),
        "coefficient_enclosures": coefficients,
        "proof_condition": "q=||I-BG||_infinity<1; then x -> x+B(t-Gx) is a contraction on the stated box",
        "coefficient_certificate": coefficients is not None,
        "warning": (
            "If q>=1, no validated coefficient enclosure is produced. "
            "The numeric Riesz vector remains NUMERIC_UNCERTIFIED."
        ),
    }
    Path(output_json).write_text(json.dumps(payload, indent=2)+"\n")
    return payload


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path,
                        default=Path("data/q6_ahk_degree5_gram_interval.csv"))
    parser.add_argument("--output", type=Path,
                        default=Path("data/q6_ahk_degree5_riesz_interval_attempt.json"))
    parser.add_argument("--dps", type=int, default=70)
    args = parser.parse_args()
    print(json.dumps(solve(args.input, args.output, args.dps), indent=2))


if __name__ == "__main__":
    main()
