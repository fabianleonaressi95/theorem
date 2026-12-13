"""RGS fourth-moment / Q6 nonlocal-filter compatibility audit.

The 64 seed sites are ordered as (orbit representative index, sign index),
with both indices in lexicographic 3-bit order. This is an explicit product
labelling convention, not a proved canonical geometric identification.

The audit samples Sym_0(3) quadratic harmonics q_Q(x)=x^T Q x on the 64
sites, compares their 5-dimensional evaluation space with the Q6 graph
filter, and computes the induced Galerkin compression. It distinguishes
invariance of the full 5-space from commutation of the compressed operator.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

from src.rgs_seed_64_reconstruction import load_rgs_seed_data
from src.rgs_fourth_moment_bridge import (
    symmetric_traceless_basis, fourth_moment_decomposition,
)


def q6_product_laplacian() -> np.ndarray:
    """Q3 square Q3 Laplacian in (orbit-index, sign-index) order."""
    adjacency = np.zeros((64, 64), dtype=float)
    for i in range(8):
        for j in range(8):
            u = 8 * i + j
            for bit in range(3):
                adjacency[u, 8 * (i ^ (1 << bit)) + j] = 1.0
                adjacency[u, 8 * i + (j ^ (1 << bit))] = 1.0
    return 6.0 * np.eye(64) - adjacency


def q6_filter(laplacian: np.ndarray, mu: float = 1.0) -> np.ndarray:
    """H_mu=exp(-L/mu²)*(I+L/(60mu²)+L²/(120mu⁴))."""
    if mu <= 0:
        raise ValueError("mu must be positive")
    eigenvalues, vectors = np.linalg.eigh(0.5 * (laplacian + laplacian.T))
    x = eigenvalues / (mu * mu)
    h = np.exp(-x) * (1.0 + x / 60.0 + x * x / 120.0)
    return (vectors * h[None, :]) @ vectors.T


def product_sector_projectors() -> tuple[np.ndarray, ...]:
    j8 = np.ones((8, 8), dtype=float) / 8.0
    c8 = np.eye(8) - j8
    return (
        np.kron(j8, j8),
        np.kron(c8, j8),
        np.kron(j8, c8),
        np.kron(c8, c8),
    )


def audit(mu: float = 1.0) -> dict:
    x = load_rgs_seed_data().coordinates
    parts = fourth_moment_decomposition(x)
    residual = parts["M4_anisotropic"]
    basis = symmetric_traceless_basis()  # Eg(2) + T2g(3)

    # B[n,a] = x_n^T Q_a x_n: evaluation of five STF quadratic harmonics.
    B = np.asarray([[point @ q @ point for q in basis] for point in x])
    L = q6_product_laplacian()
    H = q6_filter(L, mu)

    gram = B.T @ B
    stiffness = B.T @ H @ B
    compressed = np.linalg.solve(gram, stiffness)

    # The seed fourth-moment anisotropy operator A: Sym_0 -> Sym_0.
    A4 = np.asarray([
        [np.einsum("ij,ijkl,kl", basis[a], residual, basis[b])
         for b in range(5)]
        for a in range(5)
    ])

    # Leakage tests whether H maps the sampled STF-harmonic subspace to itself.
    q_basis, _ = np.linalg.qr(B)
    projector = q_basis @ q_basis.T
    leakage = np.linalg.norm((np.eye(64) - projector) @ H @ q_basis, "fro")
    leakage_relative = leakage / max(np.linalg.norm(H @ q_basis, "fro"), 1e-30)

    projectors = product_sector_projectors()
    sector_weights = [
        float(np.linalg.norm(p @ B, "fro") ** 2 / np.linalg.norm(B, "fro") ** 2)
        for p in projectors
    ]
    sector_commutators = [
        float(np.linalg.norm(p @ H - H @ p, "fro")) for p in projectors
    ]

    commutator = float(np.linalg.norm(compressed @ A4 - A4 @ compressed, "fro"))
    scale = max(np.linalg.norm(compressed, "fro") * np.linalg.norm(A4, "fro"), 1e-30)

    report = {
        "audit": "RGS_Q6_FOURTH_MOMENT_NONLOCAL_FILTER_COMPATIBILITY",
        "status": "CONDITIONAL_FINITE_SEED_NUMERICAL_AUDIT",
        "ordering": {
            "site_index": "8*orbit_representative_index + sign_index",
            "orbit_representatives": "loader order, assigned lexicographic 3-bit labels",
            "signs": "itertools.product((-1,+1), repeat=3) lexicographic order",
            "qualification": "This product labelling is explicit but not proved to be the canonical physical Q6 adjacency of the seed."
        },
        "mu": float(mu),
        "seed": {
            "M2": parts["M2"].tolist(),
            "M2_isotropy_residual": float(np.linalg.norm(parts["M2"] - 80*np.eye(3))),
            "M4_xxxx": float(parts["M4"][0,0,0,0]),
            "M4_xxyy": float(parts["M4"][0,0,1,1]),
            "isotropic_coefficient": float(parts["isotropic_coefficient"]),
            "R_xxxx": float(residual[0,0,0,0]),
            "R_xxyy": float(residual[0,0,1,1]),
        },
        "Q6_filter": {
            "row_sum_residual": float(np.linalg.norm(H @ np.ones(64) - np.ones(64))),
            "symmetric_residual": float(np.linalg.norm(H-H.T)),
            "product_sector_dimensions": [1,7,7,49],
            "projector_commutator_frobenius": sector_commutators,
            "STF_evaluation_sector_weights_1_7_7_49": sector_weights,
        },
        "STF_quadratic_evaluation": {
            "shape": list(B.shape),
            "rank": int(np.linalg.matrix_rank(B)),
            "relative_filter_leakage": float(leakage_relative),
            "compressed_operator": compressed.tolist(),
            "compressed_eigenvalues": np.linalg.eigvalsh(compressed).tolist(),
        },
        "fourth_moment_operator": {
            "basis": ["Eg_1", "Eg_2", "T2g_xy", "T2g_xz", "T2g_yz"],
            "matrix": A4.tolist(),
            "eigenvalues": np.linalg.eigvalsh(A4).tolist(),
            "compressed_filter_commutator_frobenius": commutator,
            "relative_commutator": float(commutator / scale),
            "compressed_Eg_eigenvalues": np.linalg.eigvalsh(compressed[:2,:2]).tolist(),
            "compressed_T2g_eigenvalues": np.linalg.eigvalsh(compressed[2:,2:]).tolist(),
            "Eg_T2g_mixing_norm": float(np.linalg.norm(compressed[:2,2:])),
        },
        "interpretation": {
            "full_STF_evaluation_space_invariant": bool(leakage_relative < 1e-10),
            "compressed_filter_commutes_with_seed_A4": bool(commutator/scale < 1e-10),
            "49_sector_preserved_by_filter": bool(max(sector_commutators) < 1e-10),
            "physical_Q6_seed_identification": "OPEN",
        },
    }
    return report


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--mu", type=float, default=1.0)
    parser.add_argument("--output", type=Path,
                        default=Path("results/json/rgs_q6_fourth_moment_filter.json"))
    args = parser.parse_args()
    result = audit(args.mu)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["interpretation"]["compressed_filter_commutes_with_seed_A4"]:
        raise SystemExit("compressed filter / fourth-moment commutator failed")


if __name__ == "__main__":
    main()
