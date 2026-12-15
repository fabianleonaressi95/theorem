#!/usr/bin/env python3
"""Regression audit for the golden icosahedral 6D -> 3D+3D cut-and-project split."""
from __future__ import annotations
import itertools
import json
import math
import numpy as np

PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_CONJ = (1.0 - math.sqrt(5.0)) / 2.0

def A(alpha: float) -> np.ndarray:
    return np.array([
        [1.0, -1.0, 0.0, 0.0, alpha, alpha],
        [alpha, alpha, 1.0, -1.0, 0.0, 0.0],
        [0.0, 0.0, alpha, alpha, 1.0, -1.0],
    ], dtype=float)

def main() -> None:
    ppar = A(PHI) / math.sqrt(2.0 * (PHI + 2.0))
    pperp = A(PHI_CONJ) / math.sqrt(2.0 * (PHI_CONJ + 2.0))
    U = np.vstack((ppar, pperp))

    vertices = np.array(list(itertools.product((-1.0, 1.0), repeat=6)))
    edges = []
    for i, h in enumerate(vertices):
        for j in range(6):
            if h[j] < 0:
                k = h.copy()
                k[j] = 1.0
                edges.append((h, k, j))

    parallel_lengths = []
    internal_lengths = []
    for h, k, _ in edges:
        delta = k - h
        parallel_lengths.append(np.linalg.norm(ppar @ delta))
        internal_lengths.append(np.linalg.norm(pperp @ delta))

    checks = {
        "parallel_rows_orthonormal": np.linalg.norm(ppar @ ppar.T - np.eye(3)) < 2e-14,
        "internal_rows_orthonormal": np.linalg.norm(pperp @ pperp.T - np.eye(3)) < 2e-14,
        "parallel_internal_orthogonal": np.linalg.norm(ppar @ pperp.T) < 2e-14,
        "stacked_matrix_orthogonal": np.linalg.norm(U @ U.T - np.eye(6)) < 2e-14,
        "64_q6_vertices": len(vertices) == 64,
        "192_q6_edges": len(edges) == 192,
        "all_parallel_edges_sqrt2": np.max(np.abs(np.array(parallel_lengths)-math.sqrt(2.0))) < 2e-14,
        "all_internal_edges_sqrt2": np.max(np.abs(np.array(internal_lengths)-math.sqrt(2.0))) < 2e-14,
        "full_reconstruction": max(np.linalg.norm(h - U.T @ (U @ h)) for h in vertices) < 3e-14,
    }
    checks = {k: bool(v) for k, v in checks.items()}
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "constants": {"phi": PHI, "phi_conjugate": PHI_CONJ},
        "counts": {"vertices": int(len(vertices)), "unoriented_edges": int(len(edges))},
        "edge_lengths": {
            "parallel_min": float(min(parallel_lengths)),
            "parallel_max": float(max(parallel_lengths)),
            "internal_min": float(min(internal_lengths)),
            "internal_max": float(max(internal_lengths)),
        },
        "classification": "NUMERIC regression checks for exact identities stated in companion document",
    }
    print(json.dumps(result, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
