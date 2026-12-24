"""Discrete rank-k sheaf connection on the native C60 graph.

Separates the vertex-to-edge coboundary and its Hodge 0-Laplacian from face
holonomy, which detects curvature of a generally non-flat transport. For a
non-flat connection no false cellular identity d1*d0 == 0 is asserted.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple
import numpy as np
from src.c60_cell_complex import C60Complex


@dataclass(frozen=True)
class SheafDiagnostics:
    coboundary_shape: Tuple[int, int]
    laplacian_shape: Tuple[int, int]
    laplacian_symmetry_residual: float
    laplacian_min_eigenvalue: float
    holonomy_max_identity_residual: float
    holonomy_mean_identity_residual: float


class C60SheafConnection:
    """Rank-k orthogonal edge transport over the C60 1-skeleton.

    Each stored edge (u,v) is canonically oriented by vertex index u < v.
    edge_transports[e] maps a vector at u to the corresponding vector at v.
    Reverse transport is its transpose, hence its exact inverse.
    """

    def __init__(self, complex_: C60Complex, edge_transports: np.ndarray):
        self.complex = complex_
        transports = np.asarray(edge_transports, dtype=float)
        if transports.ndim != 3 or transports.shape[0] != len(complex_.edges):
            raise ValueError("edge_transports must have shape (90, k, k)")
        if transports.shape[1] < 1:
            raise ValueError("stalk rank must be positive")
        if transports.shape[1] != transports.shape[2]:
            raise ValueError("each edge transport must be square")
        if not np.all(np.isfinite(transports)):
            raise ValueError("edge transports must be finite")
        self.rank = transports.shape[1]
        for i, matrix in enumerate(transports):
            if not np.allclose(matrix.T @ matrix, np.eye(self.rank), atol=1e-10):
                raise ValueError(f"transport {i} is not orthogonal")
            if np.linalg.det(matrix) < 0:
                raise ValueError(f"transport {i} must preserve orientation (SO(k))")
        self.edge_transports = transports.copy()
        self._edge_index = {edge: i for i, edge in enumerate(complex_.edges)}

    @classmethod
    def identity(cls, complex_: C60Complex, rank: int = 2):
        if rank < 1:
            raise ValueError("rank must be positive")
        transports = np.repeat(np.eye(rank)[None, :, :], len(complex_.edges), axis=0)
        return cls(complex_, transports)

    @classmethod
    def from_so2_angles(cls, complex_: C60Complex, angles: np.ndarray):
        """Build rank-2 SO(2) transports from one angle per canonical edge."""
        angles = np.asarray(angles, dtype=float)
        if angles.shape != (len(complex_.edges),):
            raise ValueError("angles must have shape (90,)")
        c, s = np.cos(angles), np.sin(angles)
        matrices = np.zeros((len(angles), 2, 2), dtype=float)
        matrices[:, 0, 0] = c
        matrices[:, 0, 1] = -s
        matrices[:, 1, 0] = s
        matrices[:, 1, 1] = c
        return cls(complex_, matrices)

    def transport(self, source: int, target: int) -> np.ndarray:
        """Return the map from the source stalk to the target stalk."""
        if source == target:
            return np.eye(self.rank)
        key = (min(source, target), max(source, target))
        try:
            index = self._edge_index[key]
        except KeyError as exc:
            raise ValueError(f"{source} and {target} are not adjacent") from exc
        matrix = self.edge_transports[index]
        return matrix if source < target else matrix.T

    def coboundary(self) -> np.ndarray:
        """Return D0 with shape (90*k, 60*k), in edge-major block order."""
        nv, ne, k = len(self.complex.vertices), len(self.complex.edges), self.rank
        d0 = np.zeros((ne * k, nv * k), dtype=float)
        for e, (u, v) in enumerate(self.complex.edges):
            rows = slice(e * k, (e + 1) * k)
            cols_u, cols_v = slice(u * k, (u + 1) * k), slice(v * k, (v + 1) * k)
            d0[rows, cols_u] = -self.edge_transports[e]
            d0[rows, cols_v] = np.eye(k)
        return d0

    def hodge_0_laplacian(self) -> np.ndarray:
        """Positive-semidefinite sheaf Hodge Laplacian D0^T D0."""
        d0 = self.coboundary()
        return d0.T @ d0

    def face_holonomies(self) -> np.ndarray:
        """Ordered transport products around each oriented polygon boundary."""
        holonomies = []
        for face in self.complex.faces:
            product = np.eye(self.rank)
            for i, source in enumerate(face):
                target = face[(i + 1) % len(face)]
                product = self.transport(source, target) @ product
            holonomies.append(product)
        return np.stack(holonomies, axis=0)

    def curvature_residuals(self) -> np.ndarray:
        """Frobenius norms ||H_f-I||, one nonnegative value per face."""
        identity = np.eye(self.rank)
        return np.linalg.norm(self.face_holonomies() - identity[None, :, :], axis=(1, 2))

    def diagnostics(self) -> SheafDiagnostics:
        d0 = self.coboundary()
        laplacian = d0.T @ d0
        eigenvalues = np.linalg.eigvalsh(laplacian)
        curvature = self.curvature_residuals()
        return SheafDiagnostics(
            coboundary_shape=d0.shape,
            laplacian_shape=laplacian.shape,
            laplacian_symmetry_residual=float(np.linalg.norm(laplacian - laplacian.T)),
            laplacian_min_eigenvalue=float(eigenvalues.min()),
            holonomy_max_identity_residual=float(curvature.max()),
            holonomy_mean_identity_residual=float(curvature.mean()),
        )
