#!/usr/bin/env python3
"""Exact cubical-chain audit of the Q6 antipodal map; standard library only."""
from __future__ import annotations
from itertools import combinations
import json


def cells(k: int):
    """Canonical oriented k-cells: (free-coordinate tuple, fixed-bit integer)."""
    all_axes = tuple(range(6))
    for free in combinations(all_axes, k):
        free_set = set(free)
        fixed = tuple(i for i in all_axes if i not in free_set)
        for value in range(1 << (6-k)):
            fixed_bits = sum(((value >> (len(fixed)-1-j)) & 1) << (5-i)
                             for j, i in enumerate(fixed))
            yield (free, fixed_bits)


def cell_key(cell):
    return cell


def boundary(cell):
    free, fixed_bits = cell
    out = {}
    for j, axis in enumerate(free):
        bit = 1 << (5-axis)
        low = (free[:j] + free[j+1:], fixed_bits & ~bit)
        high = (free[:j] + free[j+1:], fixed_bits | bit)
        sign = -1 if j % 2 else 1
        out[low] = out.get(low, 0) - sign
        out[high] = out.get(high, 0) + sign
    return {c:s for c,s in out.items() if s}


def antipodal_cell(cell):
    free, fixed_bits = cell
    fixed_mask = sum(1 << (5-i) for i in range(6) if i not in free)
    return (free, fixed_mask ^ fixed_bits)


def audit():
    all_cells = {k: tuple(cells(k)) for k in range(7)}
    chain_residuals = {}
    counts = {str(k): len(all_cells[k]) for k in range(7)}
    for k in range(1,7):
        lower = set(all_cells[k-1])
        upper = set(all_cells[k])
        ok = True
        for c in upper:
            # J_k acts by (-1)^k times the complemented cell.
            jc = antipodal_cell(c)
            if jc not in upper:
                ok = False
                break
            lhs = {}
            for d, coeff in boundary(c).items():
                jd = antipodal_cell(d)
                lhs[jd] = lhs.get(jd, 0) + ((-1)**(k-1))*coeff
            rhs = {d: ((-1)**k)*coeff
                   for d, coeff in boundary(jc).items()}
            if lhs != rhs:
                ok = False
                break
        chain_residuals[str(k)] = ok
    return {
        "status": "PASS" if all(chain_residuals.values()) else "FAIL",
        "cell_counts_by_dimension": counts,
        "chain_map_commutation_J_boundary": chain_residuals,
        "convention": "canonical increasing-axis orientation; J_k=(-1)^k times complemented cell",
        "scope": "exact cubical chain complex of the full 6-cube; no physical interpretation",
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
