#!/usr/bin/env python3
"""Exact Z2-sector audit for the antipodal action on cubical Q6 cochains.

Standard library only. The signed action is induced by the antipodal
coordinate map on canonically oriented cubical cells.
"""
from __future__ import annotations
from itertools import combinations
import json


def build_cells():
    cells = {}
    for k in range(7):
        level = []
        for axes in combinations(range(6), k):
            mask = sum(1 << a for a in axes)
            for base in range(64):
                if base & mask == 0:
                    level.append((mask, base))
        cells[k] = level
    return cells


def build_boundary(cells, indices):
    """Sparse columns of boundary: C_k -> C_(k-1)."""
    boundary = {}
    for k in range(1, 7):
        columns = []
        for mask, base in cells[k]:
            col = {}
            axes = [a for a in range(6) if (mask >> a) & 1]
            for j, axis in enumerate(axes):
                bit = 1 << axis
                low = (mask ^ bit, base)
                high = (mask ^ bit, base | bit)
                sign = -1 if j % 2 else 1
                ilow = indices[k-1][low]
                ihigh = indices[k-1][high]
                col[ilow] = col.get(ilow, 0) - sign
                col[ihigh] = col.get(ihigh, 0) + sign
            columns.append({i: x for i, x in col.items() if x})
        boundary[k] = columns
    return boundary


def build_involution(cells, indices):
    """Columns of J_k: e_c -> (-1)^k e_(antipodal(c))."""
    actions = {}
    for k in range(7):
        columns = []
        sign = -1 if k % 2 else 1
        for mask, base in cells[k]:
            fixed_mask = 63 ^ mask
            target = (mask, fixed_mask ^ base)
            columns.append((indices[k][target], sign))
        actions[k] = columns
    return actions


def check_chain_map(k, boundary, actions):
    # ∂ J_k = J_(k-1) ∂, checked column by column.
    for col, bcol in enumerate(boundary[k]):
        target, sign = actions[k][col]
        lhs = {r: sign * value for r, value in boundary[k][target].items()}
        rhs = {}
        for row, value in bcol.items():
            target_row, target_sign = actions[k-1][row]
            rhs[target_row] = rhs.get(target_row, 0) + target_sign * value
        if {r:v for r,v in lhs.items() if v} != {r:v for r,v in rhs.items() if v}:
            return False
    return True


def check_cochain_map(k, boundary, actions, n_lower):
    # d_k = ∂_(k+1)^T; J_(k+1) d_k = d_k J_k.
    d_columns = []
    for lower_col in range(n_lower):
        col = {}
        for upper_col, bcol in enumerate(boundary[k+1]):
            value = bcol.get(lower_col, 0)
            if value:
                col[upper_col] = value
        d_columns.append(col)
    for col, dcol in enumerate(d_columns):
        lhs = {}
        for row, value in dcol.items():
            target, sign = actions[k+1][row]
            lhs[target] = lhs.get(target, 0) + sign * value
        target_col, sign_col = actions[k][col]
        rhs = {row: sign_col * value
               for row, value in d_columns[target_col].items()}
        if {r:v for r,v in lhs.items() if v} != {r:v for r,v in rhs.items() if v}:
            return False
    return True


def audit():
    cells = build_cells()
    indices = {k: {cell:i for i,cell in enumerate(cells[k])} for k in range(7)}
    boundary = build_boundary(cells, indices)
    actions = build_involution(cells, indices)

    chain_checks = {str(k): check_chain_map(k, boundary, actions)
                    for k in range(1, 7)}
    cochain_checks = {str(k): check_cochain_map(
        k, boundary, actions, len(cells[k])) for k in range(6)}

    traces = {}
    sector_ranks = {}
    for k in range(7):
        trace = sum(sign for i, (target, sign) in enumerate(actions[k])
                    if target == i)
        n = len(cells[k])
        traces[str(k)] = trace
        sector_ranks[str(k)] = {
            "even": (n + trace) // 2,
            "odd": (n - trace) // 2,
        }

    even_euler = sum((1 if k % 2 == 0 else -1) *
                     sector_ranks[str(k)]["even"] for k in range(7))
    odd_euler = sum((1 if k % 2 == 0 else -1) *
                    sector_ranks[str(k)]["odd"] for k in range(7))

    checks = {
        "cell_counts": [len(cells[k]) for k in range(7)] ==
                       [64, 192, 240, 160, 60, 12, 1],
        "all_chain_maps": all(chain_checks.values()),
        "all_cochain_maps": all(cochain_checks.values()),
        "involution_squared_identity": all(
            actions[k][actions[k][i][0]][0] == i and
            actions[k][i][1] * actions[k][actions[k][i][0]][1] == 1
            for k in range(7) for i in range(len(cells[k]))),
        "even_euler_characteristic_one": even_euler == 1,
        "odd_euler_characteristic_zero": odd_euler == 0,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "cell_counts": [len(cells[k]) for k in range(7)],
        "chain_map_checks": chain_checks,
        "cochain_map_checks": cochain_checks,
        "trace_by_degree": traces,
        "sector_dimensions": sector_ranks,
        "sector_euler_characteristics": {"even": even_euler, "odd": odd_euler},
        "checks": checks,
        "deduction": (
            "The signed antipodal action is an orthogonal cochain involution "
            "commuting with d. Therefore it also commutes with the adjoint "
            "delta, every cellular Hodge Laplacian, and the total Hodge-Dirac "
            "operator. The odd subcomplex has zero Euler characteristic; "
            "this audit does not compute its cohomology groups."
        ),
        "scope": "exact finite cubical algebra; no physical PSU/Anti-Twin claim",
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
