#!/usr/bin/env python3
"""Exact cross-block spectral collision audit for the T295 operator.

Each symmetry block may contain more than one moving degree-eight factor.
The audit therefore compares every degree-eight factor across distinct
blocks, rather than assuming one such factor per block.
"""
from __future__ import annotations

import json
import sympy as sp

try:
    from audits.t295_four_block_charpoly import (
        STATES, INDEX, N, graph_laplacian, symmetry_basis, restricted_matrix,
    )
except ModuleNotFoundError:
    from t295_four_block_charpoly import (
        STATES, INDEX, N, graph_laplacian, symmetry_basis, restricted_matrix,
    )

T, LAM = sp.symbols("t lambda")
BLOCKS = [
    (1, 1, "S_plus_g_plus"),
    (1, -1, "S_plus_g_minus"),
    (-1, 1, "S_minus_g_plus"),
    (-1, -1, "S_minus_g_minus"),
]


def build_laplacians():
    q_edges = set()
    for i, (a, b) in enumerate(STATES):
        for bit in range(3):
            for state in ((a ^ (1 << bit), b), (a, b ^ (1 << bit))):
                j = INDEX[state]
                if i < j:
                    q_edges.add((i, j))
    f_edges = {
        tuple(sorted((INDEX[(a, 0)], INDEX[(0, b)])))
        for a in range(1, 8) for b in range(1, 8)
        if (a & b).bit_count() % 2 == 0
    }
    return graph_laplacian(q_edges), graph_laplacian(f_edges)


def remove_zero_parameter_factor(poly: sp.Expr) -> sp.Expr:
    """Remove the complete t-adic factor, including repeated t=0 roots."""
    p = sp.Poly(poly, T)
    while p.degree() > 0 and p.eval(0) == 0:
        p = sp.div(p, sp.Poly(T, T))[0]
    return sp.factor(p.as_expr())


def real_root_intervals(poly: sp.Expr) -> list[dict]:
    intervals = sp.polys.polytools.intervals(
        sp.Poly(poly, T), eps=sp.Rational(1, 10**8)
    )
    return [
        {"lower": str(interval[0]), "upper": str(interval[1]), "multiplicity": mult}
        for interval, mult in intervals
    ]


def audit() -> dict:
    lq, lf = build_laplacians()
    moving_factors = {}
    dimensions = {}
    factor_counts = {}

    for es, eg, name in BLOCKS:
        columns = symmetry_basis(es, eg)
        aq = restricted_matrix(lq, columns)
        af = restricted_matrix(lf, columns)
        cp = (aq + T * af).charpoly(LAM).as_expr()
        factors = [
            factor
            for factor, exponent in sp.factor_list(cp)[1]
            if sp.degree(factor, LAM) == 8 and exponent == 1
        ]
        if not factors:
            raise AssertionError(f"expected at least one moving degree-8 factor in {name}")
        dimensions[name] = len(columns)
        factor_counts[name] = len(factors)
        for index, factor in enumerate(factors, start=1):
            moving_factors[f"{name}#{index}"] = factor

    collisions = {}
    names = list(moving_factors)
    for i, left in enumerate(names):
        left_block = left.rsplit("#", 1)[0]
        for right in names[i + 1:]:
            right_block = right.rsplit("#", 1)[0]
            if left_block == right_block:
                continue
            f_left, f_right = moving_factors[left], moving_factors[right]
            key = f"{left}__{right}"
            if sp.expand(f_left - f_right) == 0:
                collisions[key] = {
                    "relation": "identical moving degree-8 factor",
                    "persistent_common_eigenvalue_factor": str(f_left),
                }
                continue
            resultant = remove_zero_parameter_factor(
                sp.resultant(f_left, f_right, LAM)
            )
            collisions[key] = {
                "relation": "non-identical moving factors",
                "resultant_after_removing_t_zero": str(resultant),
                "real_collision_parameter_intervals": real_root_intervals(resultant),
            }

    persistent = [
        key for key, value in collisions.items()
        if value["relation"] == "identical moving degree-8 factor"
    ]
    expected_persistent = {
        "S_plus_g_plus#2__S_plus_g_minus#1",
        "S_minus_g_plus#1__S_minus_g_minus#1",
    }
    assert set(persistent) == expected_persistent
    assert dimensions == {
        "S_plus_g_plus": 24, "S_plus_g_minus": 12,
        "S_minus_g_plus": 12, "S_minus_g_minus": 16,
    }
    assert factor_counts == {
        "S_plus_g_plus": 2, "S_plus_g_minus": 1,
        "S_minus_g_plus": 1, "S_minus_g_minus": 1,
    }

    return {
        "audit": "T295-FOUR-BLOCK-SPECTRAL-COLLISIONS",
        "operator": "H(t)=L_Q6+t*L_Fano; t=gamma0/theta",
        "block_dimensions": dimensions,
        "degree_eight_factor_counts": factor_counts,
        "moving_degree_8_factors": {
            name: str(poly) for name, poly in moving_factors.items()
        },
        "cross_block_collisions": collisions,
        "persistent_common_factor_pairs": persistent,
        "interpretation": {
            "t_zero": "At t=0 the operator is the Q6 cube Laplacian; all powers of t are removed from nonzero resultants.",
            "identical_factors": (
                "Two persistent common components occur: S_plus_g_plus#2 with "
                "S_plus_g_minus#1, and S_minus_g_plus#1 with S_minus_g_minus#1."
            ),
            "resultant_roots": "Each listed real root is specified by its exact integer resultant polynomial and a rational isolating interval.",
            "scope": "A resultant zero certifies a shared eigenvalue between the selected factors. It does not by itself establish crossing versus tangency or full eigenspace multiplicity.",
        },
        "status": {
            "EXACT_CERTIFICATE": [
                "all degree-eight moving factors in each of the four symmetry blocks",
                "cross-block resultant polynomials for every non-identical factor pair",
                "rational isolating intervals for every real nonzero collision parameter",
                "both persistent common degree-eight factors",
            ],
            "OPEN": [
                "classifying crossing versus tangency at each algebraic parameter",
                "multiplicity and eigenvector analysis at each collision",
            ],
            "NUMERIC": [
                "no floating-point root approximation is used in the certificates",
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
