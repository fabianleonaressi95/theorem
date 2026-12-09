#!/usr/bin/env python3
"""Exact incidence audit and unit-weight Hodge spectra for the cubical 6-cube.

Convention: D_k : C^k -> C^(k+1); rows are (k+1)-cells and columns k-cells.
"""
from __future__ import annotations
import argparse, json
from itertools import combinations, product
from math import comb
from pathlib import Path
import sympy as sp

def cells(n: int, k: int):
    out = []
    for free in combinations(range(n), k):
        free_set = set(free)
        fixed = [i for i in range(n) if i not in free_set]
        for bits in product((0, 1), repeat=len(fixed)):
            out.append((tuple(free), tuple(bits)))
    return out

def coboundary(n: int, k: int):
    source, target = cells(n, k), cells(n, k + 1)
    source_index = {cell: j for j, cell in enumerate(source)}
    D = sp.zeros(len(target), len(source))
    for row, (free, bits) in enumerate(target):
        fixed = [i for i in range(n) if i not in free]
        fixed_values = dict(zip(fixed, bits))
        for position, axis in enumerate(free):
            face_free = tuple(a for a in free if a != axis)
            for side, sign in ((0, -1), (1, 1)):
                face_values = dict(fixed_values)
                face_values[axis] = side
                face_bits = tuple(face_values[i] for i in range(n) if i not in face_free)
                D[row, source_index[(face_free, face_bits)]] = sign * ((-1) ** position)
    return D

def hodge_spectrum(n: int, k: int):
    return {str(2 * (k + j)): comb(n, k) * comb(n - k, j) for j in range(n-k+1)}

def audit(n: int = 6):
    dimensions = [len(cells(n, k)) for k in range(n + 1)]
    D = [None] + [coboundary(n, k) for k in range(n)]
    ranks = [None] + [int(D[k].rank()) for k in range(1, n + 1)]
    compositions = {"D%dD%d" % (k+1, k): bool((D[k+1] * D[k]).is_zero_matrix) for k in range(1, n)}
    betti = []
    for k in range(n + 1):
        incoming = ranks[k] if k >= 1 else 0
        outgoing = ranks[k+1] if k < n else 0
        betti.append(dimensions[k] - incoming - outgoing)
    hodge = {}
    for k in range(1, n):
        hodge[str(k)] = {"spectrum": hodge_spectrum(n, k), "exact_dimension": ranks[k],
                         "coexact_dimension": ranks[k+1], "harmonic_dimension": betti[k]}
    return {"model": "standard cubical %d-cube" % n,
            "convention": "D_k: C^k -> C^(k+1); rows=(k+1)-cells, columns=k-cells",
            "cell_dimensions": dimensions,
            "coboundary_shapes": {str(k): [dimensions[k+1], dimensions[k]] for k in range(n)},
            "coboundary_ranks": {str(k): ranks[k] for k in range(1, n+1)},
            "D_squared_zero": compositions, "betti_numbers": betti,
            "hodge_decomposition": hodge,
            "metric": "unit weights; cubical cells orthonormal",
            "status": {"incidence_and_ranks": "EXACT",
                       "unit_weight_hodge_spectra": "EXACT (product formula)",
                       "PSU_geometric_identification": "OPEN",
                       "Lorentzian_or_physical_Hodge_star": "OPEN",
                       "gauge_covariant_C2_C3_extension": "OPEN",
                       "PSU_AntiTwin_throat_matching": "OPEN"}}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dimension", type=int, default=6)
    parser.add_argument("--output", default="audits/Q6_FULL_CUBICAL_HODGE_AUDIT.json")
    args = parser.parse_args()
    result = audit(args.dimension)
    if not all(result["D_squared_zero"].values()):
        raise SystemExit("FAIL: coboundary composition is nonzero")
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()