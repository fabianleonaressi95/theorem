#!/usr/bin/env python3
"""Exact cellular cochain audit for the Q6 subspace-sheaf A/B candidates.

The stalks are W_I = span(e0, v_k : k in I), for |I| <= 2.
In the canonical local bases [e0] (vertices), [e0,v_i] (edges),
and [e0,v_i,v_j] (squares), every restriction matrix is the standard
coordinate inclusion. Consequently the abstract sheaf cochain matrices
do not depend on the chosen six-vector configuration.
"""
from __future__ import annotations
import itertools
import json
from pathlib import Path
import sympy as sp

N = 6
VERTICES = list(itertools.product((0, 1), repeat=N))
VID = {u: i for i, u in enumerate(VERTICES)}
EDGES = []
for k in range(N):
    for u in VERTICES:
        if u[k] == 0:
            EDGES.append((u, k))
EID = {e: i for i, e in enumerate(EDGES)}
SQUARES = []
for i in range(N):
    for j in range(i + 1, N):
        for u in VERTICES:
            if u[i] == 0 and u[j] == 0:
                SQUARES.append((u, i, j))
SID = {s: i for i, s in enumerate(SQUARES)}

def build_d0():
    # C^0 has one coordinate per vertex; C^1 has two per edge.
    D = sp.MutableSparseMatrix(2 * len(EDGES), len(VERTICES), {})
    for q, (u, k) in enumerate(EDGES):
        up = list(u); up[k] = 1; up = tuple(up)
        # vertex -> edge is inclusion [1] -> [1,0]
        D[2*q, VID[u]] = -1
        D[2*q, VID[up]] = 1
    return D

def build_d1():
    # C^1 has basis [e0,v_i] on each edge.
    # C^2 has basis [e0,v_i,v_j] on each square (i<j).
    D = sp.MutableSparseMatrix(3 * len(SQUARES), 2 * len(EDGES), {})
    for q, (u, i, j) in enumerate(SQUARES):
        ui = list(u); ui[i] = 1; ui = tuple(ui)
        uj = list(u); uj[j] = 1; uj = tuple(uj)
        # Oriented square boundary: +e_i(u) + e_j(u+e_i)
        #                         -e_i(u+e_j) - e_j(u).
        terms = [((u, i), 1, i), ((ui, j), 1, j),
                 ((uj, i), -1, i), ((u, j), -1, j)]
        for edge, sign, direction in terms:
            e = EID[edge]
            D[3*q, 2*e] += sign  # common e0 coordinate
            if direction == i:
                D[3*q + 1, 2*e + 1] += sign
            else:
                D[3*q + 2, 2*e + 1] += sign
    return D

def main():
    d0, d1 = build_d0(), build_d1()
    assert d1 * d0 == sp.zeros(d1.rows, d0.cols)
    r0, r1 = d0.rank(), d1.rank()
    dims = (len(VERTICES), 2*len(EDGES), 3*len(SQUARES))
    betti = (dims[0]-r0, dims[1]-r0-r1, dims[2]-r1)
    result = {
        "status": "EXACT_CERTIFICATE",
        "carrier": "Q6 2-skeleton",
        "cells": {"vertices": len(VERTICES), "edges": len(EDGES), "squares": len(SQUARES)},
        "stalk_dimensions": {"vertex": 1, "edge": 2, "square": 3},
        "cochain_dimensions": list(dims),
        "coboundary_shapes": {"delta0": list(d0.shape), "delta1": list(d1.shape)},
        "delta1_delta0_zero_over_Z": True,
        "ranks_over_Q": {"delta0": r0, "delta1": r1},
        "sheaf_betti_numbers": list(betti),
        "abstract_A_B_sheaf_matrices_identical": True,
        "conclusion": "The ambient triple-rank distinction is forgotten by the abstract 2-skeleton cellular sheaf with these local stalk bases and inclusion maps."
    }
    assert dims == (64, 384, 720)
    assert (r0, r1, betti) == (63, 315, (1, 6, 405))
    out = Path("audits/Q6_SUBSPACE_SHEAF_AB_EXACT.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
