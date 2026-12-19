#!/usr/bin/env python3
"""Finite audit of the 600-cell vertex graph and its candidate Frolov scaling.

This is a graph-spectral audit, not a discretization theorem for a wormhole.
Coordinates are generated numerically from the standard exact algebraic
description of the 120 unit quaternions; adjacency uses the nearest-neighbour
inner product cos(pi/5)=phi/2.
"""
from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


def even_permutation(p: tuple[int, ...]) -> bool:
    return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0


def vertices() -> np.ndarray:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    out: list[list[float]] = []
    for i in range(4):
        for sign in (-1.0, 1.0):
            v = [0.0] * 4
            v[i] = sign
            out.append(v)
    out.extend([[s / 2.0 for s in signs]
                for signs in itertools.product((-1.0, 1.0), repeat=4)])
    base = (0.0, 0.5, phi / 2.0, 1.0 / (2.0 * phi))
    for p in itertools.permutations(range(4)):
        if not even_permutation(p):
            continue
        w = [base[i] for i in p]
        nz = [i for i, x in enumerate(w) if abs(x) > 1e-14]
        for signs in itertools.product((-1.0, 1.0), repeat=3):
            q = w.copy()
            for i, sign in zip(nz, signs):
                q[i] *= sign
            out.append(q)
    arr = np.asarray(out, dtype=float)
    # Stable deterministic ordering for reproducible outputs.
    arr = arr[np.lexsort(tuple(arr[:, i] for i in reversed(range(4))))]
    return arr


def audit() -> dict:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    v = vertices()
    if v.shape != (120, 4):
        raise AssertionError(f"expected 120x4 coordinates, got {v.shape}")
    norm_error = float(np.max(np.abs(np.sum(v * v, axis=1) - 1.0)))
    gram = v @ v.T
    adjacency = np.isclose(gram, phi / 2.0, atol=2e-12, rtol=0.0)
    np.fill_diagonal(adjacency, False)
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("adjacency is not symmetric")
    degrees = adjacency.sum(axis=1)
    if not np.all(degrees == 12):
        raise AssertionError("600-cell vertex graph is not 12-regular")
    lap = 12.0 * np.eye(120) - adjacency.astype(float)
    spectrum = np.linalg.eigvalsh(lap)
    rounded = np.round(spectrum, 8)
    multiplicities = Counter(float(x) for x in rounded)
    expected = {
        0.0: 1,
        round(9.0 - 3.0 * math.sqrt(5.0), 8): 4,
        round(10.0 - 2.0 * math.sqrt(5.0), 8): 9,
        9.0: 16,
        12.0: 25,
        14.0: 36,
        round(10.0 + 2.0 * math.sqrt(5.0), 8): 9,
        15.0: 16,
        round(9.0 + 3.0 * math.sqrt(5.0), 8): 4,
    }
    observed = {k: multiplicities.get(k, 0) for k in expected}
    if observed != expected or sum(observed.values()) != 120:
        raise AssertionError(f"unexpected Laplacian spectrum: {observed}")
    gap = 9.0 - 3.0 * math.sqrt(5.0)
    # Edge chord length for a regular 600-cell inscribed in S^3_R:
    # a = 2 R sin(pi/10) = R/phi. This only gives a dimensionful
    # weighted-graph scale; it is not the continuum S^3 or throat spectrum.
    weighted_gap_times_R2 = gap * phi * phi
    return {
        "status": "NUMERICALLY_REPRODUCED_FINITE_GRAPH",
        "vertices": int(v.shape[0]),
        "dimension_of_embedding": 4,
        "max_unit_norm_residual": norm_error,
        "degree_min": int(degrees.min()),
        "degree_max": int(degrees.max()),
        "undirected_edges": int(adjacency.sum() // 2),
        "laplacian_eigenvalue_multiplicities_rounded_1e-8": [
            {"eigenvalue": k, "multiplicity": observed[k]} for k in expected
        ],
        "exact_gap_expression": "9 - 3*sqrt(5)",
        "gap_numeric": gap,
        "edge_chord_on_radius_R": "R/phi",
        "weighted_graph_gap_times_R_squared": weighted_gap_times_R2,
        "warning": (
            "The 600-cell graph gap is not the scalar Laplace gap of S^3/2I, "
            "not a throat S^2 eigenvalue, and not a Frolov wormhole mode. "
            "A metric-consistent discretization and convergence argument are open."
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
