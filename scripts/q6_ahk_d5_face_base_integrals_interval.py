#!/usr/bin/env python3
"""Validated range enclosures for the three symmetry-distinct 4D face bases.

The Plackett identity is integrated by interval range sums: each subinterval
contributes its width times an interval enclosure of the integrand over that
whole subinterval. Matrix data are formed from exact Fraction arithmetic;
mpmath.iv supplies outward-rounded interval operations. These are enclosures,
not quadrature error estimates.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

import mpmath as mp


def inverse_fraction(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    """Gauss-Jordan inverse over Q."""
    n = len(matrix)
    a = [row[:] + [Fraction(int(i == j)) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j] != 0)
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [x / scale for x in a[j]]
        for i in range(n):
            if i == j:
                continue
            scale = a[i][j]
            a[i] = [x - scale * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def determinant_fraction(matrix: list[list[Fraction]]) -> Fraction:
    """Determinant over Q by elimination."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    determinant = Fraction(1)
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j] != 0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            determinant = -determinant
        value = a[j][j]
        determinant *= value
        for i in range(j + 1, n):
            factor = a[i][j] / value
            for k in range(j + 1, n):
                a[i][k] -= factor * a[j][k]
    return determinant


def interval_fraction(value: Fraction):
    return mp.iv.mpf(value.numerator) / value.denominator


def face_correlation(subset: tuple[int, ...]):
    """Return exact det(C_J) and interval enclosure of corr(C_J^{-1})."""
    c = [[Fraction(min(i + 1, j + 1))
          - Fraction((i + 1) * (j + 1), 6)
          for j in subset] for i in subset]
    covariance = inverse_fraction(c)
    determinant = determinant_fraction(c)
    sd = [mp.iv.sqrt(interval_fraction(covariance[i][i]))
          for i in range(4)]
    correlation = [
        [interval_fraction(covariance[i][j]) / (sd[i] * sd[j])
         for j in range(4)]
        for i in range(4)
    ]
    return determinant, correlation


def plackett_integrand_interval(t, correlation):
    """Interval enclosure of d/dt P_{R(t)}(X>0), R(t)=I+t(R-I)."""
    iv = mp.iv
    rt = [
        [(iv.mpf(1) if i == j else iv.mpf(0))
         + t * (correlation[i][j] - (iv.mpf(1) if i == j else iv.mpf(0)))
         for j in range(4)]
        for i in range(4)
    ]
    total = iv.mpf(0)
    for i, j in itertools.combinations(range(4), 2):
        delta = correlation[i][j]
        r = rt[i][j]
        denominator = 1 - r * r
        rest = [k for k in range(4) if k not in (i, j)]
        k, ell = rest
        a, b = rt[k][i], rt[k][j]
        c, d = rt[ell][i], rt[ell][j]
        cond_off = rt[k][ell] - (
            a*c + b*d - r*(a*d + b*c)
        ) / denominator
        cond_kk = rt[k][k] - (a*a + b*b - 2*r*a*b) / denominator
        cond_ll = rt[ell][ell] - (c*c + d*d - 2*r*c*d) / denominator
        rho = cond_off / iv.sqrt(cond_kk * cond_ll)
        # atan2(rho,sqrt(1-rho^2)) is asin(rho), with interval support.
        asin_rho = iv.atan2(rho, iv.sqrt(1 - rho*rho))
        pair_density = 1 / (2 * iv.pi * iv.sqrt(denominator))
        conditional_orthant = iv.mpf(1)/4 + asin_rho/(2*iv.pi)
        total += delta * pair_density * conditional_orthant
    return total


def interval_string(value) -> tuple[str, str]:
    # Expand before decimal serialization so nearest-decimal formatting cannot
    # move a displayed endpoint inward relative to the binary interval bound.
    guard = mp.mpf(10) ** (-(mp.iv.dps - 4))
    lower = mp.mpf(value.a) - guard
    upper = mp.mpf(value.b) + guard
    return mp.nstr(lower, mp.iv.dps - 5), mp.nstr(upper, mp.iv.dps - 5)


def enclose_face(subset: tuple[int, ...], subdivisions: int):
    determinant, correlation = face_correlation(subset)
    integral = mp.iv.mpf(0)
    for k in range(subdivisions):
        left = mp.iv.mpf(k) / subdivisions
        right = mp.iv.mpf(k + 1) / subdivisions
        t_interval = mp.iv.mpf([mp.mpf(k) / subdivisions, mp.mpf(k + 1) / subdivisions])
        integral += plackett_integrand_interval(t_interval, correlation) / subdivisions
    probability = mp.iv.mpf(1)/16 + integral
    prefactor = (2 * mp.iv.pi)**2 / mp.iv.sqrt(interval_fraction(determinant))
    base_integral = prefactor * probability
    return probability, base_integral


def compute(subdivisions: int = 4096, dps: int = 35):
    mp.iv.dps = dps
    mp.mp.dps = dps + 12
    representatives = [
        (0, 1, 2, 3),  # 1234
        (0, 1, 2, 4),  # 1235
        (0, 1, 3, 4),  # 1245
    ]
    values: dict[tuple[int, ...], tuple[Any, Any]] = {}
    for subset in representatives:
        values[subset] = enclose_face(subset, subdivisions)

    # Reflection i -> 6-i maps the two remaining faces to 1235 and 1234.
    reflected = {
        (0, 2, 3, 4): (0, 1, 2, 4),  # 1345 -> 1235
        (1, 2, 3, 4): (0, 1, 2, 3),  # 2345 -> 1234
    }
    all_subsets = list(itertools.combinations(range(5), 4))
    rows = []
    for subset in all_subsets:
        representative = reflected.get(subset, subset)
        probability, base = values[representative]
        p_lo, p_hi = interval_string(probability)
        m_lo, m_hi = interval_string(base)
        rows.append({
            "subset_1_based": ",".join(str(i + 1) for i in subset),
            "representative_1_based": ",".join(str(i + 1) for i in representative),
            "orthant_probability_lower": p_lo,
            "orthant_probability_upper": p_hi,
            "base_integral_lower": m_lo,
            "base_integral_upper": m_hi,
            "status": "INTERVAL_RANGE_ENCLOSURE",
        })
    summary = {
        "method": "Plackett identity with interval range sums over equal t-subintervals",
        "interval_library": "mpmath.iv",
        "interval_precision_decimal_digits": dps,
        "subdivisions": subdivisions,
        "face_count": 5,
        "symmetry_representative_count": 3,
        "matrix_input": "exact rational C_J and exact rational inverse before interval conversion",
        "integration_rule": "sum_k width(I_k) * f(I_k), where f(I_k) encloses the full integrand range",
        "interval_certified": True,
        "status": "INTERVAL_RANGE_ENCLOSURE_NOT_RIESZ_CERTIFICATE",
        "moment_recurrence_propagated": False,
        "riesz_vector_certified": False,
    }
    return rows, summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--subdivisions", type=int, default=4096)
    parser.add_argument("--dps", type=int, default=35)
    parser.add_argument("--json", type=Path,
                        default=Path("data/q6_ahk_d5_face_base_integrals_interval.json"))
    parser.add_argument("--csv", type=Path,
                        default=Path("data/q6_ahk_d5_face_base_integrals_interval.csv"))
    args = parser.parse_args()
    rows, summary = compute(args.subdivisions, args.dps)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps({"summary": summary, "faces": rows},
                                    indent=2, sort_keys=True) + "\n")
    with args.csv.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
