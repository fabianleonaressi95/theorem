#!/usr/bin/env python3
"""Finite rank-two SU(2)-link audit for the Q6 two-sheet intertwiner.

The link matrices are exact SU(2) elements with rational real/imaginary
coefficients (represented numerically for the matrix residual audit).
"""
from __future__ import annotations
import json
import numpy as np

N = 64
DIM = 2
SIGMA_X = np.array([[0, 1], [1, 0]], dtype=complex)
SIGMA_Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
SIGMA_Z = np.array([[1, 0], [0, -1]], dtype=complex)
IDENTITY = np.eye(2, dtype=complex)
AXES = [SIGMA_Z if i % 2 == 0 else SIGMA_Y for i in range(6)]
LINK_GENERATORS = [(3 / 5) * IDENTITY + (4j / 5) * axis for axis in AXES]


def base_index(v: int, a: int) -> int:
    return 2 * v + a


def link(i: int, v: int) -> np.ndarray:
    """Transport from v+e_i to v; reverse orientation is its adjoint."""
    q = LINK_GENERATORS[i]
    return q if ((v >> i) & 1) == 0 else q.conj().T


def covariant_laplacian() -> np.ndarray:
    """Positive degree-minus-transport Laplacian on Q6 with rank-two fibre."""
    out = np.zeros((128, 128), dtype=complex)
    for v in range(N):
        out[2*v:2*v+2, 2*v:2*v+2] += 6 * IDENTITY
        for i in range(6):
            w = v ^ (1 << i)
            out[2*v:2*v+2, 2*w:2*w+2] -= link(i, v)
    return out


def deck_on_base_fibre() -> np.ndarray:
    out = np.zeros((128, 128), dtype=complex)
    for v in range(N):
        for a in range(2):
            for b in range(2):
                out[base_index(v ^ 63, b), base_index(v, a)] = SIGMA_X[b, a]
    return out


def two_sheet_operator(base: np.ndarray) -> np.ndarray:
    out = np.zeros((256, 256), dtype=complex)
    out[:128, :128] = base
    out[128:, 128:] = base
    return out


def deck_on_two_sheets() -> np.ndarray:
    out = np.zeros((256, 256), dtype=complex)
    for sheet in range(2):
        for v in range(N):
            for a in range(2):
                for b in range(2):
                    row = (1-sheet)*128 + base_index(v ^ 63, b)
                    col = sheet*128 + base_index(v, a)
                    out[row, col] = SIGMA_X[b, a]
    return out


def rank_two_embedding() -> np.ndarray:
    """Isometry from Q6 rank-two sections to the +1 deck sector."""
    out = np.zeros((256, 128), dtype=complex)
    scale = 1 / np.sqrt(2)
    for v in range(N):
        for a in range(2):
            col = base_index(v, a)
            out[base_index(v, a), col] = scale
            for b in range(2):
                out[128 + base_index(v ^ 63, b), col] = scale * SIGMA_X[b, a]
    return out


def audit() -> dict:
    L = covariant_laplacian()
    J = deck_on_base_fibre()
    L2 = two_sheet_operator(L)
    S = deck_on_two_sheets()
    U = rank_two_embedding()
    # A deliberately broken edge tests that covariance is a real condition.
    L_broken = L.copy()
    delta = 0.125 * IDENTITY
    L_broken[0:2, 2:4] -= delta
    L_broken[2:4, 0:2] -= delta.conj().T

    unitary_errors = [
        float(np.max(np.abs(q.conj().T @ q - IDENTITY)))
        for q in LINK_GENERATORS
    ]
    determinant_errors = [float(abs(np.linalg.det(q) - 1)) for q in LINK_GENERATORS]
    residuals = {
        "laplacian_hermiticity": float(np.max(np.abs(L - L.conj().T))),
        "deck_covariance": float(np.max(np.abs(L @ J - J @ L))),
        "embedding_isometry": float(np.max(np.abs(U.conj().T @ U - np.eye(128)))),
        "deck_invariance": float(np.max(np.abs(S @ U - U))),
        "operator_intertwining": float(np.max(np.abs(L2 @ U - U @ L))),
        "broken_edge_covariance": float(np.max(np.abs(L_broken @ J - J @ L_broken))),
    }
    checks = {
        "all_links_unitary": max(unitary_errors) < 1e-12,
        "all_links_det_one": max(determinant_errors) < 1e-12,
        "link_generators_noncommute": float(np.max(np.abs(
            LINK_GENERATORS[0] @ LINK_GENERATORS[1] -
            LINK_GENERATORS[1] @ LINK_GENERATORS[0]))) > 1e-6,
        "covariant_laplacian_hermitian": residuals["laplacian_hermiticity"] < 1e-12,
        "deck_covariance_holds": residuals["deck_covariance"] < 1e-12,
        "rank_two_embedding_isometric": residuals["embedding_isometry"] < 1e-12,
        "image_is_deck_invariant": residuals["deck_invariance"] < 1e-12,
        "rank_two_operator_intertwining": residuals["operator_intertwining"] < 1e-12,
        "broken_edge_detects_obstruction": residuals["broken_edge_covariance"] > 1e-6,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "dimensions": {"Q6_rank2": 128, "two_sheet_rank2": 256, "selected_sector": 128},
        "max_link_unitarity_residual": max(unitary_errors),
        "max_link_determinant_residual": max(determinant_errors),
        "residuals": residuals,
        "checks": checks,
        "scope": "finite-dimensional rank-two SU(2)-link covariance audit; not a continuum or physical PSU theorem",
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
