#!/usr/bin/env python3
"""Exact monomial basis certificate for the degree-one interior module R_Int^1.

The degree-one interior module is the vector space on the relative-interior
lattice points of Pi_6. This script enumerates those points in the affine
lattice sum(x_i)=15, emits their Laurent exponent coordinates relative to
(0,1,2,3,4,5), and checks the 560-element basis against the previously
certified universal-field dimension dim R_Int^1=560.

This is a degree-one basis certificate only. It does not construct bases in
degrees 2--5 or numerical residue-pairing matrices.
"""
from __future__ import annotations

from itertools import product
from pathlib import Path
import csv

BASE = (0, 1, 2, 3, 4, 5)
EXPECTED = 560


def interior_points():
    out = []
    for x in product(range(6), repeat=6):
        if sum(x) != 15:
            continue
        sx = sorted(x)
        if all(sum(sx[:k]) > k * (k - 1) // 2 for k in range(1, 6)):
            out.append(x)
    return sorted(out)


def rows():
    return [
        (i, *x, *(x[j] - BASE[j] for j in range(5)))
        for i, x in enumerate(interior_points())
    ]


def audit():
    points = interior_points()
    assert len(points) == EXPECTED
    assert len(set(points)) == EXPECTED
    assert all(sum(x) == 15 for x in points)
    assert all(0 <= v <= 5 for x in points for v in x)
    assert all(
        sum(sorted(x)[:k]) > k * (k - 1) // 2
        for x in points for k in range(1, 6)
    )
    exponent_vectors = [tuple(x[j] - BASE[j] for j in range(5)) for x in points]
    assert len(set(exponent_vectors)) == EXPECTED
    return points


def write_csv(path: Path):
    points = audit()
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("index", "x1", "x2", "x3", "x4", "x5", "x6",
                         "m1", "m2", "m3", "m4", "m5"))
        for i, x in enumerate(points):
            writer.writerow((i, *x, *(x[j] - BASE[j] for j in range(5))))


if __name__ == "__main__":
    points = audit()
    print("relative_interior_lattice_points=560")
    print("distinct_degree_one_monomials=560")
    print("degree_one_dimension_from_universal_field_certificate=560")
    print("basis_status=EXACT_CERTIFICATE")
    print("higher_degree_bases=OPEN")
