"""Train-only learned non-orthogonal restrictions for the Q6 binocular sheaf.

Each oriented Q6 edge (u,v) carries diagonal maps A_e and B_e:
delta_e x = A_e x_u - B_e x_v. Positive diagonal gains are calibrated
from training cochains only, with a symmetric gauge A=I+diag(t), B=I-diag(t).
The resulting Laplacian is delta.T @ delta and is PSD by construction.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from src.q6_sheaf_vision import q6_edges


@dataclass(frozen=True)
class LearnedEdgeRestrictions:
    left_scales: np.ndarray
    right_scales: np.ndarray
    max_deviation: float
    regularization: float

    @property
    def edge_count(self) -> int:
        return int(self.left_scales.shape[0])


def fit_edge_restrictions(
    features: np.ndarray,
    train_indices: np.ndarray,
    regularization: float = 0.05,
    max_deviation: float = 0.45,
) -> LearnedEdgeRestrictions:
    """Fit positive diagonal edge restrictions using training rows only.

    For each edge and stalk coordinate, solve the one-parameter ridge problem
    min_t sum_n ((1+t)x_u - (1-t)x_v)^2 + 2 lambda_e t^2.
    lambda_e is regularization times sum_n (x_u+x_v)^2, making the fit
    invariant to a common rescaling of the training features.
    """
    x = np.asarray(features, dtype=float)
    ids = np.asarray(train_indices, dtype=int)
    if x.ndim != 2 or x.shape[1] != 128:
        raise ValueError("features must have shape (n_samples, 128)")
    if ids.ndim != 1 or ids.size == 0 or np.any(ids < 0) or np.any(ids >= len(x)):
        raise ValueError("train_indices must select at least one valid row")
    if len(np.unique(ids)) != len(ids):
        raise ValueError("train_indices must be unique")
    if not np.all(np.isfinite(x[ids])):
        raise ValueError("training features must be finite")
    if not (0.0 <= regularization):
        raise ValueError("regularization must be nonnegative")
    if not (0.0 < max_deviation < 1.0):
        raise ValueError("max_deviation must lie strictly between zero and one")

    train = x[ids].reshape(len(ids), 64, 2)
    edges = q6_edges()
    left = np.ones((len(edges), 2), dtype=float)
    right = np.ones((len(edges), 2), dtype=float)
    for e, (u, v, _direction) in enumerate(edges):
        xu, xv = train[:, u, :], train[:, v, :]
        summed = xu + xv
        difference = xu - xv
        denom0 = np.sum(summed * summed, axis=0)
        numerator = np.sum(difference * summed, axis=0)
        denom = denom0 * (1.0 + 2.0 * regularization)
        t = np.divide(-numerator, denom, out=np.zeros(2), where=denom > 1e-18)
        t = np.clip(t, -max_deviation, max_deviation)
        left[e] = 1.0 + t
        right[e] = 1.0 - t
    return LearnedEdgeRestrictions(left, right, max_deviation, regularization)


def learned_sheaf_laplacian(params: LearnedEdgeRestrictions) -> np.ndarray:
    """Build the 128x128 vertex Laplacian delta.T @ delta."""
    edges = q6_edges()
    if params.left_scales.shape != (len(edges), 2) or params.right_scales.shape != (len(edges), 2):
        raise ValueError("restriction arrays must have shape (192, 2)")
    if np.any(params.left_scales <= 0.0) or np.any(params.right_scales <= 0.0):
        raise ValueError("all learned restriction gains must be positive")
    lap = np.zeros((128, 128), dtype=float)
    for e, (u, v, _direction) in enumerate(edges):
        a, b = params.left_scales[e], params.right_scales[e]
        su = slice(2*u, 2*u+2)
        sv = slice(2*v, 2*v+2)
        lap[su, su] += np.diag(a*a)
        lap[sv, sv] += np.diag(b*b)
        cross = np.diag(-a*b)
        lap[su, sv] += cross
        lap[sv, su] += cross
    return lap


def forman_block_norms(laplacian: np.ndarray, block_size: int = 2) -> np.ndarray:
    """Return Frobenius norms of diagonal Forman blocks in the B+F split."""
    from src.q6_weitzenbock import block_bochner_weitzenboeck
    split = block_bochner_weitzenboeck(laplacian, block_size=block_size)
    return np.asarray([np.linalg.norm(block, ord="fro") for block in split.forman_blocks])


def heldout_node_residual_profile(
    features: np.ndarray, params: LearnedEdgeRestrictions
) -> np.ndarray:
    """Mean held-out edge inconsistency attributed equally to its endpoints."""
    x = np.asarray(features, dtype=float)
    if x.ndim != 2 or x.shape[1] != 128:
        raise ValueError("features must have shape (n_samples, 128)")
    states = x.reshape(len(x), 64, 2)
    node_energy = np.zeros(64, dtype=float)
    edges = q6_edges()
    for e, (u, v, _direction) in enumerate(edges):
        residual = (params.left_scales[e] * states[:, u, :]
                    - params.right_scales[e] * states[:, v, :])
        energy = np.mean(np.sum(residual * residual, axis=1))
        node_energy[u] += 0.5 * energy
        node_energy[v] += 0.5 * energy
    return node_energy / max(1, len(edges))


def fit_direction_shared_restrictions(
    features: np.ndarray,
    train_indices: np.ndarray,
    regularization: float = 0.2,
    max_deviation: float = 0.20,
) -> LearnedEdgeRestrictions:
    """Fit only 12 parameters: one two-coordinate gain pair per Q6 direction.

    All 32 edges parallel to a given coordinate direction share the same
    symmetric-gauge restrictions. This is a lower-capacity alternative to
    independently fitting 384 edge-coordinate gains.
    """
    x = np.asarray(features, dtype=float)
    ids = np.asarray(train_indices, dtype=int)
    if x.ndim != 2 or x.shape[1] != 128:
        raise ValueError("features must have shape (n_samples, 128)")
    if ids.ndim != 1 or ids.size == 0 or np.any(ids < 0) or np.any(ids >= len(x)):
        raise ValueError("train_indices must select at least one valid row")
    if len(np.unique(ids)) != len(ids):
        raise ValueError("train_indices must be unique")
    if not np.all(np.isfinite(x[ids])):
        raise ValueError("training features must be finite")
    if regularization < 0.0:
        raise ValueError("regularization must be nonnegative")
    if not (0.0 < max_deviation < 1.0):
        raise ValueError("max_deviation must lie strictly between zero and one")

    train = x[ids].reshape(len(ids), 64, 2)
    edges = q6_edges()
    # Six direction-level parameter pairs, shared by all parallel edges.
    t_by_direction = np.zeros((6, 2), dtype=float)
    for direction in range(6):
        numerator = np.zeros(2, dtype=float)
        denominator0 = np.zeros(2, dtype=float)
        for u, v, k in edges:
            if k != direction:
                continue
            summed = train[:, u, :] + train[:, v, :]
            difference = train[:, u, :] - train[:, v, :]
            numerator += np.sum(difference * summed, axis=0)
            denominator0 += np.sum(summed * summed, axis=0)
        denominator = denominator0 * (1.0 + 2.0 * regularization)
        t_by_direction[direction] = np.divide(
            -numerator, denominator, out=np.zeros(2), where=denominator > 1e-18
        )
    t_by_direction = np.clip(t_by_direction, -max_deviation, max_deviation)

    left = np.ones((len(edges), 2), dtype=float)
    right = np.ones((len(edges), 2), dtype=float)
    for e, (_u, _v, direction) in enumerate(edges):
        left[e] = 1.0 + t_by_direction[direction]
        right[e] = 1.0 - t_by_direction[direction]
    return LearnedEdgeRestrictions(left, right, max_deviation, regularization)
