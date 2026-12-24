"""Block Bochner--Weitzenboeck decomposition for Q6 binocular sheaf Laplacians.

Implements the degree-zero block decomposition of Guadagnuolo et al.:
A = B + F, where B keeps off-diagonal blocks and has diagonal blocks
sum_j sqrt(A_ij A_ij^T), while F is block diagonal.  This is an
operator decomposition, not a physiological or optical curvature model.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class BlockBochnerDecomposition:
    operator: np.ndarray
    bochner: np.ndarray
    forman: np.ndarray
    block_size: int

    @property
    def reconstruction_error(self) -> float:
        return float(np.linalg.norm(self.operator - self.bochner - self.forman, ord="fro"))

    @property
    def bochner_min_eigenvalue(self) -> float:
        return float(np.linalg.eigvalsh(self.bochner).min())

    @property
    def forman_blocks(self) -> tuple[np.ndarray, ...]:
        n = self.operator.shape[0] // self.block_size
        d = self.block_size
        return tuple(self.forman[i*d:(i+1)*d, i*d:(i+1)*d].copy()
                     for i in range(n))


def _matrix_absolute(block: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Positive-semidefinite matrix absolute |M| = sqrt(M M^T)."""
    gram = block @ block.T
    gram = 0.5 * (gram + gram.T)
    values, vectors = np.linalg.eigh(gram)
    if values.min(initial=0.0) < -tol:
        raise ValueError("matrix absolute encountered a non-PSD Gram matrix")
    return (vectors * np.sqrt(np.clip(values, 0.0, None))) @ vectors.T


def block_bochner_weitzenboeck(
    operator: np.ndarray, block_size: int = 2, symmetry_tol: float = 1e-10
) -> BlockBochnerDecomposition:
    """Split a real symmetric block operator A into PSD B and block-diagonal F.

    For i != j, B_ij=A_ij.  For each i,
        B_ii = sum_{j != i} sqrt(A_ij A_ij^T),
    and F=A-B.  The construction follows Definition 3.1 of
    arXiv:2610.28455 (block-valued extension).
    """
    a = np.asarray(operator, dtype=float)
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("operator must be a square matrix")
    if block_size < 1 or a.shape[0] == 0 or a.shape[0] % block_size:
        raise ValueError("operator dimension must be a positive multiple of block_size")
    if not np.all(np.isfinite(a)):
        raise ValueError("operator must contain only finite entries")
    if not np.allclose(a, a.T, atol=symmetry_tol, rtol=0.0):
        raise ValueError("operator must be symmetric")
    a = 0.5 * (a + a.T)
    n, d = a.shape[0] // block_size, block_size
    b = a.copy()
    for i in range(n):
        diagonal = np.zeros((d, d), dtype=float)
        for j in range(n):
            if i == j:
                continue
            block = a[i*d:(i+1)*d, j*d:(j+1)*d]
            diagonal += _matrix_absolute(block)
        b[i*d:(i+1)*d, i*d:(i+1)*d] = diagonal
    f = a - b
    # F must be block diagonal by construction.
    for i in range(n):
        for j in range(n):
            if i != j:
                f[i*d:(i+1)*d, j*d:(j+1)*d] = 0.0
    return BlockBochnerDecomposition(a.copy(), b, f, d)


def dense_sheaf_laplacian(sheaf, block_size: int = 2) -> np.ndarray:
    """Materialize the vertex sheaf Laplacian from its action on basis cochains."""
    if block_size != 2:
        raise ValueError("the current Q6 binocular sheaf has rank-two stalks")
    n_vertices = 64
    size = n_vertices * block_size
    matrix = np.zeros((size, size), dtype=float)
    for col in range(size):
        cochain = [[0.0, 0.0] for _ in range(n_vertices)]
        cochain[col // block_size][col % block_size] = 1.0
        image = sheaf.laplacian(cochain)
        for vertex, value in enumerate(image):
            matrix[block_size*vertex:block_size*(vertex+1), col] = value
    return matrix
