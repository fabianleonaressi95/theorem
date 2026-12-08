"""Finite-dimensional diagnostics for a two-face PSU–Q6 state.

The code computes bipartite entanglement for a supplied state. It does not
derive a wormhole, a bulk geometry, or an ER=EPR correspondence.
"""
from __future__ import annotations

import numpy as np

SECTOR_SIZES = (1, 7, 7, 49)
SECTOR_NAMES = ("base", "upper_only", "lower_only", "mixed_49")
SECTOR_BOUNDS = tuple(np.cumsum((0,) + SECTOR_SIZES).tolist())


def _coefficient_matrix(state: np.ndarray) -> np.ndarray:
    matrix = np.asarray(state, dtype=np.complex128)
    if matrix.shape != (64, 64):
        raise ValueError("two-face Q6 coefficient matrix must have shape (64, 64)")
    if not np.all(np.isfinite(matrix)):
        raise ValueError("state coefficients must be finite")
    norm = float(np.linalg.norm(matrix))
    if norm <= 0.0:
        raise ValueError("state must be nonzero")
    return matrix / norm


def schmidt_probabilities(state: np.ndarray) -> np.ndarray:
    """Return normalized squared Schmidt coefficients, in descending order."""
    singular_values = np.linalg.svd(_coefficient_matrix(state), compute_uv=False)
    probabilities = singular_values**2
    probabilities /= probabilities.sum()
    return probabilities


def entanglement_entropy(state: np.ndarray, *, base: float = np.e) -> float:
    """Von Neumann entropy of either face for a pure two-face state."""
    if not np.isfinite(base) or base <= 0.0 or np.isclose(base, 1.0):
        raise ValueError("logarithm base must be positive and different from one")
    p = schmidt_probabilities(state)
    p = p[p > np.finfo(float).eps]
    return float(-np.sum(p * np.log(p)) / np.log(base))


def reduced_density_matrix_plus(state: np.ndarray) -> np.ndarray:
    """Trace out the minus face; result has trace one."""
    coefficients = _coefficient_matrix(state)
    rho = coefficients @ coefficients.conj().T
    return rho / np.trace(rho)


def q6_sector_probability_matrix(state: np.ndarray) -> np.ndarray:
    """Normalized probability in each (plus-sector, minus-sector) block.

    The 4x4 matrix is a coarse-grained block norm, not an entanglement
    decomposition: coherent phases and cross-block interference remain in
    the full state and in its reduced density matrix.
    """
    coefficients = _coefficient_matrix(state)
    bounds = (0, 1, 8, 15, 64)
    result = np.zeros((4, 4), dtype=float)
    for i in range(4):
        for j in range(4):
            block = coefficients[bounds[i]:bounds[i + 1],
                                  bounds[j]:bounds[j + 1]]
            result[i, j] = float(np.sum(np.abs(block) ** 2))
    result /= result.sum()
    return result


def q6_sector_labels() -> tuple[str, ...]:
    """Canonical ordering: (0,0), (a,0), (0,b), (a,b), a,b=1,...,7."""
    return ("(0,0)",) + tuple(f"({a},0)" for a in range(1, 8)) + tuple(
        f"(0,{b})" for b in range(1, 8)
    ) + tuple(f"({a},{b})" for a in range(1, 8) for b in range(1, 8))
