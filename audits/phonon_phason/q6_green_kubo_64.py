"""Exact 64-state Q6 product-Walsh and reversible-OU Green--Kubo audit.

This is a finite-dimensional mathematical benchmark. It does not identify
Q6 graph variables with calibrated material phonons or phasons.
"""
from __future__ import annotations

import numpy as np


def q6_laplacians() -> tuple[np.ndarray, np.ndarray]:
    """Return lower/upper 3-bit cube Laplacians in integer vertex order."""
    lower = np.zeros((64, 64), dtype=float)
    upper = np.zeros((64, 64), dtype=float)
    for h in range(64):
        for bit in range(6):
            other = h ^ (1 << bit)
            target = lower if bit < 3 else upper
            target[h, h] += 1.0
            target[h, other] -= 1.0
    return lower, upper


def product_walsh_basis() -> tuple[np.ndarray, list[tuple[int, int]]]:
    """Columns are normalized characters indexed by 3-bit masks (A, B)."""
    labels = [(a, b) for a in range(8) for b in range(8)]
    basis = np.empty((64, 64), dtype=float)
    for col, (a, b) in enumerate(labels):
        for h in range(64):
            lower = h & 0b111
            upper = (h >> 3) & 0b111
            parity = ((a & lower).bit_count() + (b & upper).bit_count()) & 1
            basis[h, col] = (-1.0 if parity else 1.0) / 8.0
    return basis, labels


def q6_stiffness(m: float = 1.0, kappa_lower: float = 0.2,
                 kappa_upper: float = 0.3) -> np.ndarray:
    """Positive graph-control stiffness m I + k_- L_- + k_+ L_+."""
    if m <= 0 or kappa_lower < 0 or kappa_upper < 0:
        raise ValueError("Require m>0 and nonnegative graph couplings")
    lower, upper = q6_laplacians()
    return m * np.eye(64) + kappa_lower * lower + kappa_upper * upper


def ou_green_kubo(K: np.ndarray, stress_matrices: list[np.ndarray],
                  temperature: float = 1.0, mobility: float = 1.0
                  ) -> tuple[np.ndarray, np.ndarray]:
    """Return exact integrated blocks and K eigenvalues for quadratic OU stress.

    H=Q.T K Q/2, dQ=-mobility*K*Q dt + sqrt(2 mobility kBT) dW,
    Pi_a=(Q.T S_a Q - tr(S_a Sigma))/2.
    """
    K = np.asarray(K, dtype=float)
    if K.shape != (64, 64) or not np.allclose(K, K.T, atol=1e-12):
        raise ValueError("K must be a symmetric 64x64 matrix")
    if temperature <= 0 or mobility <= 0:
        raise ValueError("temperature and mobility must be positive")
    eigenvalues, U = np.linalg.eigh(K)
    if np.min(eigenvalues) <= 0:
        raise ValueError("K must be positive definite")
    S = [np.asarray(s, dtype=float) for s in stress_matrices]
    if any(s.shape != (64, 64) or not np.allclose(s, s.T, atol=1e-12)
           for s in S):
        raise ValueError("Each stress matrix must be symmetric 64x64")
    rotated = [U.T @ s @ U for s in S]
    denom = eigenvalues[:, None] * eigenvalues[None, :] * (
        eigenvalues[:, None] + eigenvalues[None, :]
    )
    response = np.empty((len(S), len(S)), dtype=float)
    prefactor = temperature / (2.0 * mobility)
    for a, Sa in enumerate(rotated):
        for b, Sb in enumerate(rotated):
            response[a, b] = prefactor * np.sum(Sa * Sb.T / denom)
    return response, eigenvalues


def sector_projectors(basis: np.ndarray | None = None,
                      labels: list[tuple[int, int]] | None = None
                      ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Projectors onto constant, lower-only, upper-only and mixed Walsh modes."""
    if basis is None or labels is None:
        basis, labels = product_walsh_basis()
    groups = [[], [], [], []]
    for j, (a, b) in enumerate(labels):
        if a == 0 and b == 0:
            groups[0].append(j)
        elif a != 0 and b == 0:
            groups[1].append(j)
        elif a == 0 and b != 0:
            groups[2].append(j)
        else:
            groups[3].append(j)
    return tuple(basis[:, g] @ basis[:, g].T for g in groups)


def self_check() -> dict[str, float]:
    """Run deterministic algebraic checks and return residual diagnostics."""
    Lm, Lp = q6_laplacians()
    W, labels = product_walsh_basis()
    orth = np.linalg.norm(W.T @ W - np.eye(64))
    spec_lower = max(
        np.linalg.norm(Lm @ W[:, j] - 2 * a.bit_count() * W[:, j])
        for j, (a, _b) in enumerate(labels)
    )
    spec_upper = max(
        np.linalg.norm(Lp @ W[:, j] - 2 * b.bit_count() * W[:, j])
        for j, (_a, b) in enumerate(labels)
    )
    projectors = sector_projectors(W, labels)
    ranks = [int(round(np.trace(p))) for p in projectors]

    K0 = q6_stiffness()
    # A declared, synthetic symmetric cross-factor perturbation.
    lower_vec = W[:, labels.index((1, 0))]
    upper_vec = W[:, labels.index((0, 1))]
    coupling = 0.04 * (np.outer(lower_vec, upper_vec)
                       + np.outer(upper_vec, lower_vec))
    K = K0 + coupling
    # All stress channels are derivatives of this same K(epsilon):
    # K(epsilon)=K - sum_a epsilon_a S_a.
    S_ph = projectors[1]
    S_pha = projectors[2]
    S_int = coupling / 0.04
    response, eigenvalues = ou_green_kubo(K, [S_ph, S_pha, S_int])
    reciprocity = np.linalg.norm(response - response.T)
    return {
        "walsh_orthogonality_residual": float(orth),
        "lower_eigen_residual": float(spec_lower),
        "upper_eigen_residual": float(spec_upper),
        "projector_ranks_1_7_7_49": float(sum(ranks) == 64 and ranks == [1, 7, 7, 49]),
        "minimum_stiffness_eigenvalue": float(eigenvalues.min()),
        "green_kubo_reciprocity_residual": float(reciprocity),
        "response_min_eigenvalue": float(np.linalg.eigvalsh(response).min()),
    }


if __name__ == "__main__":
    for key, value in self_check().items():
        print(f"{key}: {value:.12g}")
