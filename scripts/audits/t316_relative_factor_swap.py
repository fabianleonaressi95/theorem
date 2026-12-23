#!/usr/bin/env python3
"""Exact L<->R factor-exchange chain map on the T316 relative complex."""
from itertools import product
import json

try:
    # Direct execution: scripts/audits is placed on sys.path.
    from t316_relative_class_representatives import (
        cells, boundary, relative_boundary, chain_record,
    )
except ModuleNotFoundError:
    # unittest imports this file as scripts.audits.t316_relative_factor_swap.
    from scripts.audits.t316_relative_class_representatives import (
        cells, boundary, relative_boundary, chain_record,
    )

def swap_cell(c):
    return tuple(c[3:]) + tuple(c[:3])

def cell_bidegree(c):
    return c[:3].count(0), c[3:].count(0)

def swap_sign(c):
    p, q = cell_bidegree(c)
    return -1 if (p*q) % 2 else 1

def apply_swap(chain):
    out = {}
    for c, coeff in chain.items():
        d = swap_cell(c)
        out[d] = out.get(d, 0) + coeff * swap_sign(c)
    return {c: v for c, v in out.items() if v}

def add_chains(a, b, scale=1):
    out = dict(a)
    for c, v in b.items():
        out[c] = out.get(c, 0) + scale*v
    return {c:v for c,v in out.items() if v}

def chain_equal(a, b):
    return {c:v for c,v in a.items() if v} == {c:v for c,v in b.items() if v}

def side_generators():
    z3a = {(-1,-1,-1,0,0,0): 1}
    z3b = {(0,0,0,-1,-1,-1): 1}
    z5a, z5b = {}, {}
    for i in range(3):
        for endpoint, eps in ((1,1),(-1,-1)):
            a = [0]*6
            a[i] = endpoint
            z5a[tuple(a)] = ((-1)**i)*eps
            b = [0]*6
            b[i+3] = endpoint
            z5b[tuple(b)] = ((-1)**i)*eps
    return (z3a, z3b), (z5a, z5b)

def run_audit():
    ambient, K, rel, left, right = cells()
    # The block exchange preserves both the ambient boundary and K.
    assert {swap_cell(c) for c in K} == K
    for k in range(6):
        assert {swap_cell(c) for c in rel[k]} == set(rel[k])
        assert len(rel[k]) == len(set(rel[k]))

    # Exact chain-map identity on every relative cell in every degree.
    chain_map_checks = []
    for k in range(1, 6):
        for c in rel[k]:
            lhs = apply_swap(boundary(c))
            rhs = boundary(swap_cell(c))
            rhs = {f: v*swap_sign(c) for f, v in rhs.items()
                   if f in rel[k-1] and v*swap_sign(c)}
            lhs = {f:v for f,v in lhs.items() if f in rel[k-1] and v}
            assert chain_equal(lhs, rhs), (k, c, lhs, rhs)
        chain_map_checks.append({"degree": k, "cells_checked": len(rel[k]), "commutes_with_boundary": True})

    # The map is an involution, including the orientation signs.
    for k in range(6):
        for c in rel[k]:
            assert apply_swap(apply_swap({c:1})) == {c:1}

    (z3a, z3b), (z5a, z5b) = side_generators()
    assert chain_equal(apply_swap(z3a), z3b)
    assert chain_equal(apply_swap(z3b), z3a)
    assert chain_equal(apply_swap(z5a), z5b)
    assert chain_equal(apply_swap(z5b), z5a)
    for z in (z3a,z3b):
        assert relative_boundary(z, rel[2]) == {}
    for z in (z5a,z5b):
        assert relative_boundary(z, rel[4]) == {}

    return {
        "status": "EXACT_COMBINATORIAL",
        "map": "coordinate block exchange (x_L,x_R) -> (x_R,x_L)",
        "orientation_rule": "(-1)^(p*q), where p and q are the numbers of free coordinates in L and R",
        "preserves_K": True,
        "preserves_relative_cells": True,
        "chain_map_checks": chain_map_checks,
        "involution_on_all_relative_cells": True,
        "H3_basis_action": [[0,1],[1,0]],
        "H5_basis_action": [[0,1],[1,0]],
        "generator_images": {
            "S(z3_A)": chain_record(z3b),
            "S(z3_B)": chain_record(z3a),
            "S(z5_A)": chain_record(z5b),
            "S(z5_B)": chain_record(z5a),
        },
        "all_four_generator_signs": "+1",
        "scope": "factor exchange on the specified relative cellular complex; not a global Q6 chain equivalence",
    }

if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
