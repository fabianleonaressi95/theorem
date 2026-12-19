#!/usr/bin/env python3
"""Propagate interval face bases through the Gaussian IBP recurrence.

This produces enclosures for all 1,001 distinct degree-ten moments and the
126x126 Gram matrix. It deliberately does not claim a validated linear solve:
the Gram interval matrix is emitted for a subsequent conditioning/Krawczyk
audit. All principal matrices and inverses originate in exact Q arithmetic.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

import mpmath as mp

try:
    from .q6_ahk_d5_face_base_integrals_interval import (
        determinant_fraction, enclose_face, interval_fraction, inverse_fraction,
    )
    from .q6_ahk_degree5_riesz_numeric import gap_basis
except ImportError:
    from q6_ahk_d5_face_base_integrals_interval import (
        determinant_fraction, enclose_face, interval_fraction, inverse_fraction,
    )
    from q6_ahk_degree5_riesz_numeric import gap_basis


def exact_c_matrix(face):
    return [[Fraction(min(i + 1, j + 1)) -
             Fraction((i + 1) * (j + 1), 6)
             for j in face] for i in face]


def interval_matrix_inverse(face):
    return [[interval_fraction(x) for x in row]
            for row in inverse_fraction(exact_c_matrix(face))]


def interval_det(face):
    return interval_fraction(determinant_fraction(exact_c_matrix(face)))


def interval_asin(x):
    return mp.iv.atan2(x, mp.iv.sqrt(1 - x*x))


def closed_base(face):
    """Exact-formula interval evaluation for dimensions 1, 2, 3 and 5."""
    k = len(face)
    if k == 0:
        return mp.iv.mpf(1)
    c = exact_c_matrix(face)
    det = interval_det(face)
    if k == 5:
        return mp.iv.pi ** (mp.iv.mpf(5)/2) / (30 * mp.iv.sqrt(3))
    inv = inverse_fraction(c)
    cov = [[interval_fraction(inv[i][j]) for j in range(k)]
           for i in range(k)]
    sd = [mp.iv.sqrt(cov[i][i]) for i in range(k)]
    corr = [[cov[i][j]/(sd[i]*sd[j]) for j in range(k)]
            for i in range(k)]
    if k == 1:
        probability = mp.iv.mpf(1)/2
    elif k == 2:
        probability = mp.iv.mpf(1)/4 + interval_asin(corr[0][1])/(2*mp.iv.pi)
    elif k == 3:
        probability = mp.iv.mpf(1)/8 + sum(
            interval_asin(corr[i][j])
            for i, j in itertools.combinations(range(3), 2)
        )/(4*mp.iv.pi)
    else:
        raise ValueError("4D base supplied by interval Plackett evaluator")
    return (2*mp.iv.pi)**(mp.iv.mpf(k)/2) / mp.iv.sqrt(det) * probability


def make_engine(subdivisions, dps):
    mp.iv.dps = dps
    mp.mp.dps = dps + 12
    four_faces = {}
    for face in itertools.combinations(range(5), 4):
        # Reflection i -> 6-i identifies two pairs; evaluate only three reps.
        representative = {
            (0, 2, 3, 4): (0, 1, 2, 4),
            (1, 2, 3, 4): (0, 1, 2, 3),
        }.get(face, face)
        if representative not in four_faces:
            _, value = enclose_face(representative, subdivisions)
            four_faces[representative] = value

    @lru_cache(None)
    def inverse(face):
        return interval_matrix_inverse(face)

    @lru_cache(None)
    def base(face):
        if len(face) == 4:
            representative = {
                (0, 2, 3, 4): (0, 1, 2, 4),
                (1, 2, 3, 4): (0, 1, 2, 3),
            }.get(face, face)
            return four_faces[representative]
        return closed_base(face)

    @lru_cache(None)
    def moment(face, alpha):
        if not face:
            return mp.iv.mpf(1)
        if len(face) != len(alpha):
            raise AssertionError("face/exponent dimension mismatch")
        if not any(alpha):
            return base(face)
        j = next(i for i, value in enumerate(alpha) if value > 0)
        beta = list(alpha)
        beta[j] -= 1
        inverse_matrix = inverse(face)
        rhs = []
        for i in range(len(face)):
            if beta[i] > 0:
                gamma = beta.copy()
                gamma[i] -= 1
                value = beta[i] * moment(face, tuple(gamma))
            else:
                smaller_face = face[:i] + face[i+1:]
                smaller_alpha = tuple(beta[:i] + beta[i+1:])
                value = moment(smaller_face, smaller_alpha)
            rhs.append(value)
        return sum(inverse_matrix[j][i] * rhs[i] for i in range(len(face)))

    return moment, base


def bounds(x, digits):
    # Explicit outward decimal guard for serialized endpoints.
    guard = mp.mpf(10) ** (-(digits - 5))
    return (mp.nstr(mp.mpf(x.a)-guard, digits-6),
            mp.nstr(mp.mpf(x.b)+guard, digits-6))


def compute(subdivisions=4096, dps=35, output_dir=Path("data")):
    mp.mp.dps = dps + 12
    moment, base = make_engine(subdivisions, dps)
    faces = tuple(range(5))
    basis = gap_basis()
    moment_vectors = sorted({
        tuple(a[i] + b[i] for i in range(5))
        for a in basis for b in basis
    })
    if len(moment_vectors) != 1001:
        raise AssertionError(f"expected 1001 moments, got {len(moment_vectors)}")

    moment_rows = []
    values = {}
    for alpha in moment_vectors:
        value = moment(faces, alpha)
        values[alpha] = value
        lo, hi = bounds(value, dps)
        moment_rows.append({
            "alpha": ",".join(map(str, alpha)),
            "total_degree": sum(alpha),
            "lower": lo,
            "upper": hi,
        })

    # The exact prefactor from the signed-current normalization.
    prefactor = (2*mp.iv.sqrt(3)) / (
        3003 * mp.iv.mpf(10)**5 * mp.iv.pi**(mp.iv.mpf(5)/2)
    )
    gram = []
    gram_rows = []
    for i, alpha in enumerate(basis):
        row = []
        for j, beta in enumerate(basis):
            gamma = tuple(x+y for x, y in zip(alpha, beta))
            value = prefactor * values[gamma]
            row.append(value)
            lo, hi = bounds(value, dps)
            gram_rows.append({
                "row": i+1, "column": j+1,
                "moment": ",".join(map(str, gamma)),
                "lower": lo, "upper": hi,
            })
        gram.append(row)

    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir/"q6_ahk_degree5_moments_interval.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(moment_rows[0]))
        writer.writeheader()
        writer.writerows(moment_rows)
    with (output_dir/"q6_ahk_degree5_gram_interval.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(gram_rows[0]))
        writer.writeheader()
        writer.writerows(gram_rows)

    widths = [mp.mpf(r["upper"]) - mp.mpf(r["lower"]) for r in moment_rows]
    gram_widths = [mp.mpf(r["upper"]) - mp.mpf(r["lower"]) for r in gram_rows]
    summary = {
        "status": "INTERVAL_MOMENTS_AND_GRAM_ASSEMBLED",
        "interval_library": "mpmath.iv",
        "interval_precision_decimal_digits": dps,
        "plackett_subdivisions": subdivisions,
        "distinct_degree_ten_moments": len(moment_rows),
        "gram_shape": [126, 126],
        "gram_entries": len(gram_rows),
        "max_absolute_moment_interval_width": mp.nstr(max(widths), 12),
        "max_absolute_gram_entry_interval_width": mp.nstr(max(gram_widths), 12),
        "moment_recurrence": "exact Gaussian integration-by-parts identity evaluated with interval arithmetic",
        "interval_gram_symmetric_by_construction": True,
        "validated_linear_solve": False,
        "riesz_coefficients_certified": False,
        "open_obligation": "validated interval nonsingularity and solve Gc=t",
    }
    (output_dir/"q6_ahk_degree5_moments_interval.json").write_text(
        json.dumps({"summary": summary, "moments": moment_rows}, indent=2)+"\n"
    )
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--subdivisions", type=int, default=4096)
    parser.add_argument("--dps", type=int, default=35)
    parser.add_argument("--output-dir", type=Path, default=Path("data"))
    args = parser.parse_args()
    print(json.dumps(compute(args.subdivisions, args.dps, args.output_dir),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
