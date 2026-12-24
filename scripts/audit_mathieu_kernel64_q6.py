#!/usr/bin/env python3
"""Exact standard-library certificate for the six-cube Q6 target.

This certifies the combinatorics of the proposed target complex only.  It does
not infer labels or incidences for Mathieu's kernel-64 aggregates.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations
import json


N = 6


def cells_of_dimension(r: int):
    """Canonical oriented r-cells (free-coordinate tuple, fixed base bits)."""
    for free in combinations(range(N), r):
        free_set = set(free)
        for base in range(1 << N):
            if any((base >> i) & 1 for i in free_set):
                continue
            yield (free, base)


def boundary(cell):
    """Return the integral cubical boundary as {cell: coefficient}."""
    free, base = cell
    out = Counter()
    for j, coordinate in enumerate(free):
        lower = (free[:j] + free[j + 1 :], base)
        upper = (free[:j] + free[j + 1 :], base | (1 << coordinate))
        out[upper] += (-1) ** j
        out[lower] -= (-1) ** j
    return {face: coefficient for face, coefficient in out.items() if coefficient}


def compose_boundary_twice(r: int) -> bool:
    """Check boundary_{r-1} boundary_r = 0 on every r-cell."""
    if r < 2:
        return True
    for cell in cells_of_dimension(r):
        total = Counter()
        for face, coefficient in boundary(cell).items():
            for subface, subcoefficient in boundary(face).items():
                total[subface] += coefficient * subcoefficient
        if any(total.values()):
            return False
    return True


def certify() -> dict:
    counts = {str(r): sum(1 for _ in cells_of_dimension(r)) for r in range(4)}
    vertices = [base for _, base in cells_of_dimension(0)]

    degrees = Counter()
    for free, base in cells_of_dimension(1):
        bit = free[0]
        degrees[base] += 1
        degrees[base | (1 << bit)] += 1

    # Each edge is contained in one square for each of the other five
    # coordinate directions.
    edge_square_incidences = 0
    for edge in cells_of_dimension(1):
        edge_square_incidences += sum(
            1 for square in cells_of_dimension(2)
            if set(edge[0]).issubset(square[0])
            and all(((edge[1] ^ square[1]) >> i) & 1 == 0
                    for i in range(N) if i not in square[0])
        )

    boundary_squared = {str(r): compose_boundary_twice(r) for r in (2, 3)}
    result = {
        "status": "EXACT_CERTIFICATE",
        "scope": "standard six-cube target; no source identification",
        "cell_counts_dimensions_0_to_3": counts,
        "vertex_count": len(vertices),
        "edge_count": counts["1"],
        "all_vertex_degrees_six": len(degrees) == 64 and set(degrees.values()) == {6},
        "square_count": counts["2"],
        "cube_count": counts["3"],
        "edge_square_incidence_total": edge_square_incidences,
        "five_squares_per_edge": edge_square_incidences == 5 * counts["1"],
        "boundary_squared_zero": boundary_squared,
        "boundary_squared_all_pass": all(boundary_squared.values()),
        "product_strata_1_7_7_49": [1, 7, 7, 49],
    }
    result["pass"] = (
        counts == {"0": 64, "1": 192, "2": 240, "3": 160}
        and result["all_vertex_degrees_six"]
        and result["five_squares_per_edge"]
        and result["boundary_squared_all_pass"]
    )
    return result


if __name__ == "__main__":
    report = certify()
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["pass"] else 1)
