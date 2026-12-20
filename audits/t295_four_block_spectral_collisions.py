#!/usr/bin/env python3
"""Exact cross-block spectral collision audit for the T295 operator.

The characteristic factors are computed over Z[t, lambda].  Resultants in
lambda identify parameter values at which moving eigenvalues from two
symmetry blocks coincide.  Rational isolating intervals certify the real
roots of the resulting integer polynomials.
"""
from __future__ import annotations

import json
import sympy as sp

try:
    from audits.t295_four_block_charpoly import (
        STATES, INDEX, N, graph_laplacian, symmetry_basis, restricted_matrix,
    )
except ModuleNotFoundError:
    # Direct execution as python audits/<script>.py places audits/ first.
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
    for es, eg, name in BLOCKS:
        columns = symmetry_basis(es, eg)
        aq = restricted_matrix(lq, columns)
        af = restricted_matrix(lf, columns)
        cp = sp.Poly((aq + T * af).charpoly(LAM).as_expr(), LAM).as_expr()
        factors = sp.factor_list(cp)[1]
        degree_eight = [f for f, exponent in factors
                        if sp.degree(f, LAM) == 8 and exponent == 1]
        if len(degree_eight) != 1:
            raise AssertionError(f"expected one moving degree-8 factor in {name}")
        moving_factors[name] = degree_eight[0]
        dimensions[name] = len(columns)

    collisions = {}
    names = list(moving_factors)
    for i, left in enumerate(names):
        for right in names[i + 1:]:
            f_left, f_right = moving_factors[left], moving_factors[right]
            if sp.expand(f_left - f_right) == 0:
                collisions[f"{left}__{right}"] = {
                    "relation": "identical moving degree-8 factor",
                    "persistent_common_eigenvalue_factor": str(f_left),
                }
                continue
            resultant = remove_zero_parameter_factor(
                sp.resultant(f_left, f_right, LAM)
            )
            collisions[f"{left}__{right}"] = {
                "relation": "non-identical moving factors",
                "resultant_after_removing_t_zero": str(resultant),
                "real_collision_parameter_intervals": real_root_intervals(resultant),
            }

    # t=0 is a separate, highly degenerate uncoupled cube point.
    result = {
        "audit": "T295-FOUR-BLOCK-SPECTRAL-COLLISIONS",
        "operator": "H(t)=L_Q6+t*L_Fano; t=gamma0/theta",
        "block_dimensions": dimensions,
        "moving_degree_8_factors": {
            name: str(poly) for name, poly in moving_factors.items()
        },
        "cross_block_collisions": collisions,
        "interpretation": {
            "t_zero": "At t=0 the operator is the Q6 cube Laplacian; this baseline degeneracy is excluded from the nonzero resultants.",
            "identical_factor": "The S_minus_g_plus and S_minus_g_minus blocks share an identical moving degree-8 factor for every t.",
            "resultant_roots": "Every listed real root is an exact algebraic collision parameter, specified by its integer resultant polynomial and a rational isolating interval; interval endpoints are not floating-point estimates.",
            "scope": "A resultant zero certifies a shared eigenvalue between the selected moving factors. It does not by itself establish an eigenvalue crossing (as opposed to tangency) or its multiplicity in the full operator.",
        },
        "status": {
            "EXACT_CERTIFICATE": [
                "symbolic characteristic factors over Z[t,lambda]",
                "cross-block resultant polynomials",
                "rational isolating intervals for every real nonzero collision parameter",
                "persistent common degree-8 factor in the two S-negative blocks",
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
    assert dimensions == {
        "S_plus_g_plus": 24, "S_plus_g_minus": 12,
        "S_minus_g_plus": 12, "S_minus_g_minus": 16,
    }
    assert collisions["S_minus_g_plus__S_minus_g_minus"]["relation"] == "identical moving degree-8 factor"
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
