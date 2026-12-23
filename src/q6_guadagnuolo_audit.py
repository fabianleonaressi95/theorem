"""Audit of Q6 cellular sheaves against Guadagnuolo et al. (2026):
- arXiv:2610.28455 (Bochner-Weitzenboeck decomposition, Forman curvature, holonomy kernel)
- arXiv:2604.08386 (Discrete harmonic morphisms and network renormalization)

All claims are strictly scoped to Q6 and do not claim new theorems on general complexes.
"""
from __future__ import annotations

from typing import Sequence
import numpy as np

from src.q6_cubical_complex import hodge_laplacians
from src.q6_vector_sheaf import Q6VectorSheaf
from src.q6_weitzenbock import block_bochner_weitzenboeck


def bochner_forman_q6_audit(sheaf: Q6VectorSheaf, degree: int = 0) -> dict:
    """Apply block Bochner-Weitzenboeck split A = B + F to Q6VectorSheaf Laplacian."""
    laps = sheaf.assemble_laplacians()
    L = laps[degree]
    split = block_bochner_weitzenboeck(L, block_size=sheaf.rank)
    ev_L = np.linalg.eigvalsh(L)
    ev_B = np.linalg.eigvalsh(split.bochner)
    ev_F = np.linalg.eigvalsh(split.forman)
    return {
        "degree": degree,
        "rank": sheaf.rank,
        "dim": int(L.shape[0]),
        "kernel_dim": int(np.sum(ev_L <= 1e-9)),
        "laplacian_min_eig": float(ev_L.min()),
        "bochner_min_eig": float(ev_B.min()),
        "forman_min_eig": float(ev_F.min()),
        "forman_max_eig": float(ev_F.max()),
        "reconstruction_error_fro": split.reconstruction_error,
    }


def _qk_adjacency(k: int) -> np.ndarray:
    n = 1 << k
    A = np.zeros((n, n), dtype=int)
    for u in range(n):
        for b in range(k):
            A[u, u ^ (1 << b)] = 1
    return A


def harmonic_morphism_audit(
    kept_axes: Sequence[int] = (0, 1, 2),
) -> dict:
    """Check Urakawa / Guadagnuolo et al. (arXiv:2604.08386) horizontal conformality
    for the hypercube coordinate projection pi: Q6 -> Q_k.
    """
    axes = tuple(kept_axes)
    k = len(axes)
    if k < 1 or k >= 6 or len(set(axes)) != k:
        raise ValueError("kept_axes must be 1..5 distinct axes in 0..5")

    A6 = np.zeros((64, 64), dtype=int)
    for u in range(64):
        for b in range(6):
            A6[u, u ^ (1 << b)] = 1
    Ak = _qk_adjacency(k)

    def proj(v: int) -> int:
        out = 0
        for idx, ax in enumerate(axes):
            if (v >> ax) & 1:
                out |= 1 << idx
        return out

    phi = [proj(v) for v in range(64)]
    weak_hom = True
    multiplicities_match = True
    exit_counts = []

    for u in range(64):
        pu = phi[u]
        nbrs_u = np.nonzero(A6[u])[0]
        for v in nbrs_u:
            pv = phi[v]
            if pv != pu and Ak[pu, pv] != 1:
                weak_hom = False
        # Count neighbors of u in each adjacent macro-set phi^{-1}(y')
        adj_macro = np.nonzero(Ak[pu])[0]
        counts = [int(sum(1 for v in nbrs_u if phi[v] == yp)) for yp in adj_macro]
        exit_counts.extend(counts)
        if len(set(counts)) != 1 or counts[0] != 1:
            multiplicities_match = False

    # Verify exact random-walk Laplacian intertwining: Delta_6 (f o pi) = (k/6) (Delta_k f) o pi
    D6 = np.eye(64) - A6.astype(float) / 6.0
    Dk = np.eye(1 << k) - Ak.astype(float) / float(k)
    P_pullback = np.zeros((64, 1 << k), dtype=float)
    for u, pu in enumerate(phi):
        P_pullback[u, pu] = 1.0
    intertwine_err = float(np.linalg.norm(D6 @ P_pullback - (k / 6.0) * (P_pullback @ Dk), ord="fro"))

    return {
        "map": f"Q6 -> Q{k}",
        "kept_axes": list(axes),
        "weak_homomorphism": weak_hom,
        "horizontally_conformal": weak_hom and multiplicities_match,
        "constant_exit_multiplicity": 1 if multiplicities_match else None,
        "rw_laplacian_intertwining_fro": intertwine_err,
        "time_rescaling_factor": k / 6.0,
    }


def random_partition_conformality_audit(seed: int = 20261223, k: int = 3) -> dict:
    """Full negative control, retaining zero exit counts and non-neighbor images."""
    if not 1 <= k < 6:
        raise ValueError("k must be in 1..5")
    rng = np.random.default_rng(seed)
    A6 = np.zeros((64, 64), dtype=int)
    for u in range(64):
        for b in range(6):
            A6[u, u ^ (1 << b)] = 1
    Ak = _qk_adjacency(k)
    labels = np.repeat(np.arange(1 << k), 64 >> k)
    rng.shuffle(labels)
    variances, spreads = [], []
    nonconformal_vertices = 0
    nonadjacent_image_edges = 0
    for u in range(64):
        nbrs_u = np.nonzero(A6[u])[0]
        y = int(labels[u])
        target_neighbors = np.nonzero(Ak[y])[0]
        counts = [int(np.sum(labels[nbrs_u] == z)) for z in target_neighbors]
        variances.append(float(np.var(counts)))
        spreads.append(int(max(counts) - min(counts)))
        if len(set(counts)) > 1:
            nonconformal_vertices += 1
        nonadjacent_image_edges += sum(
            1 for v in nbrs_u
            if labels[v] != y and Ak[y, int(labels[v])] == 0
        )
    return {
        "seed": seed,
        "target_dimension": k,
        "balanced_fiber_size": 64 >> k,
        "mean_exit_count_variance_including_zeros": float(np.mean(variances)),
        "nonconformal_vertices": nonconformal_vertices,
        "nonadjacent_image_edges": int(nonadjacent_image_edges),
        "max_exit_count_spread": int(max(spreads)),
        "horizontally_conformal": nonconformal_vertices == 0 and nonadjacent_image_edges == 0,
    }


def random_partition_conformality_residual(seed: int = 20261223, k: int = 3) -> float:
    """Backward-compatible scalar: mean variance with zero counts retained."""
    return random_partition_conformality_audit(seed=seed, k=k)[
        "mean_exit_count_variance_including_zeros"
    ]
