#!/usr/bin/env python3
"""Exact combinatorial audit for the 8 x 8 equal-area Q6 celestial grid.

The sphere is parameterized by longitude phi and z = sin(latitude).
Eight longitude sectors and eight equal z-intervals give 64 equal-area
cells. This is a coordinate construction, not a canonical Q6 tessellation.
"""
from __future__ import annotations

import math

N = 8
TOL = 1e-12


def bits3(value: int) -> str:
    return format(value, "03b")


def cell_id(longitude_sector: int, latitude_band: int) -> int:
    return N * longitude_sector + latitude_band


def audit() -> dict[str, object]:
    phi_edges = [2.0 * math.pi * k / N for k in range(N + 1)]
    z_edges = [-1.0 + 2.0 * j / N for j in range(N + 1)]
    lat_edges = [math.asin(z) for z in z_edges]

    delta_phi = 2.0 * math.pi / N
    delta_z = 2.0 / N
    cell_area = delta_phi * delta_z
    expected_area = math.pi / 16.0

    cells = []
    for a in range(N):
        for b in range(N):
            cells.append({
                "id": cell_id(a, b),
                "longitude_index": a,
                "latitude_index_south_to_north": b,
                "longitude_trigram_bits": bits3(a),
                "latitude_trigram_bits": bits3(b),
                "phi_interval_rad": [phi_edges[a], phi_edges[a + 1]],
                "z_interval": [z_edges[b], z_edges[b + 1]],
                "latitude_interval_rad": [lat_edges[b], lat_edges[b + 1]],
                "area_sr": cell_area,
            })

    # The dual adjacency graph: cyclic neighbors in longitude, plus
    # north/south neighbors between consecutive latitude bands.
    edges: set[tuple[int, int]] = set()
    for a in range(N):
        for b in range(N):
            u = cell_id(a, b)
            v = cell_id((a + 1) % N, b)
            edges.add(tuple(sorted((u, v))))
            if b + 1 < N:
                w = cell_id(a, b + 1)
                edges.add(tuple(sorted((u, w))))

    degrees = [0] * (N * N)
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1

    assert len(cells) == 64
    assert len({c["id"] for c in cells}) == 64
    assert all(c["longitude_trigram_bits"] == bits3(c["longitude_index"]) for c in cells)
    assert all(c["latitude_trigram_bits"] == bits3(c["latitude_index_south_to_north"]) for c in cells)
    assert all(abs(c["area_sr"] - expected_area) < TOL for c in cells)
    assert abs(sum(c["area_sr"] for c in cells) - 4.0 * math.pi) < TOL
    assert len(edges) == 120
    assert degrees.count(3) == 16
    assert degrees.count(4) == 48
    assert sum(degrees) == 240
    assert min(degrees) == 3 and max(degrees) == 4

    # A spherical cellulation has Euler characteristic 2. The dual graph
    # alone is not the full primal cell complex; do not infer its face count
    # from this edge list.
    characteristic_linear_scale_deg = math.degrees(math.sqrt(expected_area))

    return {
        "status": "PASS",
        "cells": len(cells),
        "area_per_cell_sr": cell_area,
        "area_total_sr": sum(c["area_sr"] for c in cells),
        "longitude_width_deg": 360.0 / N,
        "z_edges": z_edges,
        "latitude_edges_deg": [math.degrees(x) for x in lat_edges],
        "latitude_centers_z": [-1.0 + (b + 0.5) * delta_z for b in range(N)],
        "dual_adjacency_edges": len(edges),
        "degree_3_cells": degrees.count(3),
        "degree_4_cells": degrees.count(4),
        "dual_degree_sum": sum(degrees),
        "sqrt_area_scale_deg_not_max_diameter": characteristic_linear_scale_deg,
        "cell_encoding": "id=8*a+b; a=longitude trigram (000..111), b=latitude trigram (000..111), binary MSB-first",
        "cells": cells,
        "dual_edges": [list(edge) for edge in sorted(edges)],
    }


if __name__ == "__main__":
    result = audit()
    print("Q6 celestial equal-area grid:", result["status"])
    for key in (
        "cells", "area_per_cell_sr", "area_total_sr", "longitude_width_deg",
        "latitude_edges_deg", "dual_adjacency_edges", "degree_3_cells",
        "degree_4_cells", "sqrt_area_scale_deg_not_max_diameter",
    ):
        print(f"{key}: {result[key]}")
