#!/usr/bin/env python3
"""Exact rational l.s.o.p. witness for the ambient Q6 simplicial 6-sphere.

The 7 x 538 coefficient matrix is stored in
data/q6_s6_lsop_vandermonde_7x538.csv.  Its v-th column is
(1,t_v,...,t_v^6)^T with t_v=v+1.  Every facet has seven distinct
vertices, so every facet restriction is a nonsingular Vandermonde matrix.
For a pure 6-complex this is the exact facet criterion for an l.s.o.p.
"""
from collections import Counter
from csv import reader
from itertools import combinations
from math import prod
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.q6_ambient_s6_f_vector import ambient_s6_facets
MATRIX_PATH = ROOT / "data" / "q6_s6_lsop_vandermonde_7x538.csv"


def read_matrix():
    with MATRIX_PATH.open(newline="") as stream:
        rows = list(reader(stream))
    assert len(rows) == 8
    assert len(rows[0]) == 539
    assert rows[0][0] == "power"
    matrix = []
    for power, row in enumerate(rows[1:]):
        assert int(row[0]) == power
        values = tuple(map(int, row[1:]))
        assert len(values) == 538
        assert values == tuple((v + 1) ** power for v in range(538))
        matrix.append(values)
    return tuple(matrix)


def vandermonde_determinant(vertices):
    parameters = [v + 1 for v in vertices]
    return prod(b - a for a, b in combinations(parameters, 2))


def audit():
    matrix = read_matrix()
    facets = ambient_s6_facets()
    determinants = [
        vandermonde_determinant(facet)
        for facet in facets
    ]
    assert len(facets) == 46080
    assert all(det > 0 for det in determinants)
    assert len(set(determinants)) > 1
    return {
        "status": "EXACT_CERTIFICATE",
        "matrix_shape": [7, 538],
        "coefficient_field": "Q",
        "column_rule": "column(v) = (1,(v+1),...,(v+1)^6)^T",
        "matrix_file": "data/q6_s6_lsop_vandermonde_7x538.csv",
        "facets_checked": len(facets),
        "facet_restriction_determinant": "product_{a<b}(t_b-t_a), t_v=v+1",
        "minimum_absolute_facet_determinant": str(min(determinants)),
        "maximum_absolute_facet_determinant": str(max(determinants)),
        "all_facet_restrictions_nonsingular": True,
        "conclusion": (
            "The seven displayed rational linear forms constitute an l.s.o.p. "
            "for the pure 6-dimensional Stanley-Reisner ring."
        ),
        "scope": (
            "This certifies the l.s.o.p. parameter matrix. It does not compute "
            "the Artinian quotient bases, socle, multiplication matrices, or "
            "any Lefschetz map."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("Q6 AMBIENT S6 EXACT L.S.O.P. AUDIT: PASS")
