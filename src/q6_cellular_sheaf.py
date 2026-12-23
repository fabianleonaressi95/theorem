"""Explicit rank-r cellular local systems on the 2-skeleton of the 6-cube.

C^0 -> C^1 -> C^2 uses 64 vertices, 192 oriented edges and 240
oriented square faces. Constant coordinate transports T_i define a flat
cubical local system when they commute pairwise. The square coboundary is
written in a common top-corner frame, so d1 @ d0 = 0 is an exact algebraic
identity (up to floating-point assembly in this NumPy/SciPy implementation).

This is a finite-dimensional model, not a claim about a continuum connection.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Sequence

import numpy as np
from scipy.sparse import lil_matrix, csr_matrix


def vertices() -> tuple[int, ...]:
    return tuple(range(64))


def edges() -> tuple[tuple[int, int], ...]:
    return tuple((v, i) for v in range(64) for i in range(6) if not (v >> i) & 1)


def squares() -> tuple[tuple[int, int, int], ...]:
    return tuple((v, i, j) for i, j in combinations(range(6), 2)
                 for v in range(64) if not ((v >> i) & 1) and not ((v >> j) & 1))


def _put_block(matrix, row: int, col: int, block: np.ndarray, r: int) -> None:
    matrix[row*r:(row+1)*r, col*r:(col+1)*r] = block


@dataclass(frozen=True)
class Q6CellularLocalSystem:
    """Rank-r local system with six commuting, invertible coordinate transports."""
    transports: tuple[np.ndarray, ...]

    def __post_init__(self) -> None:
        if len(self.transports) != 6:
            raise ValueError("exactly six coordinate transports are required")
        r = np.asarray(self.transports[0]).shape[0]
        if r < 1:
            raise ValueError("stalk rank must be positive")
        for t in self.transports:
            a = np.asarray(t, dtype=float)
            if a.shape != (r, r) or not np.all(np.isfinite(a)):
                raise ValueError("all transports must be finite square matrices of one rank")
            if abs(np.linalg.det(a)) < 1e-12:
                raise ValueError("all transports must be invertible")
        for i, j in combinations(range(6), 2):
            if not np.allclose(self.transports[i] @ self.transports[j],
                               self.transports[j] @ self.transports[i],
                               atol=1e-12, rtol=0.0):
                raise ValueError("flat cubical local system requires commuting transports")

    @property
    def rank(self) -> int:
        return int(self.transports[0].shape[0])

    @classmethod
    def trivial(cls, rank: int = 2) -> "Q6CellularLocalSystem":
        ident = np.eye(rank)
        return cls(tuple(ident.copy() for _ in range(6)))

    @classmethod
    def anisotropic_diagonal(cls, scales: Sequence[float]) -> "Q6CellularLocalSystem":
        """Six diagonal GL(2) transports; unequal entries give directional anisotropy."""
        if len(scales) != 6:
            raise ValueError("six positive scales are required")
        ts = tuple(np.diag([float(s), 1.0 / float(s)]) for s in scales)
        return cls(ts)

    def coboundaries(self) -> tuple[csr_matrix, csr_matrix]:
        """Return sparse d0:(128 x 2r? actually 192r x 64r), d1:(240r x 192r)."""
        r = self.rank
        es, fs = edges(), squares()
        edge_index = {cell: k for k, cell in enumerate(es)}
        d0 = lil_matrix((len(es)*r, 64*r), dtype=float)
        ident = np.eye(r)
        for k, (v, i) in enumerate(es):
            head = v | (1 << i)
            _put_block(d0, k, v, self.transports[i], r)
            _put_block(d0, k, head, -ident, r)

        d1 = lil_matrix((len(fs)*r, len(es)*r), dtype=float)
        for k, (v, i, j) in enumerate(fs):
            vi, vj = v | (1 << i), v | (1 << j)
            # d1 y = T_i y_j(v) - y_j(v+i) - T_j y_i(v) + y_i(v+j)
            _put_block(d1, k, edge_index[(v, j)], self.transports[i], r)
            _put_block(d1, k, edge_index[(vi, j)], -ident, r)
            _put_block(d1, k, edge_index[(v, i)], -self.transports[j], r)
            _put_block(d1, k, edge_index[(vj, i)], ident, r)
        return d0.tocsr(), d1.tocsr()

    def laplacians(self) -> tuple[csr_matrix, csr_matrix, csr_matrix]:
        d0, d1 = self.coboundaries()
        l0 = d0.T @ d0
        l1 = d0 @ d0.T + d1.T @ d1
        l2 = d1 @ d1.T
        return l0.tocsr(), l1.tocsr(), l2.tocsr()

    def vertex_gauges_to_trivial(self) -> tuple[np.ndarray, ...]:
        """Return G_v with G_(v+e_i) T_i G_v^{-1} = I on every edge."""
        r = self.rank
        gauges = []
        for v in range(64):
            g = np.eye(r)
            for i in range(6):
                if (v >> i) & 1:
                    g = np.linalg.inv(self.transports[i]) @ g
            gauges.append(g)
        return tuple(gauges)

    def square_holonomies(self) -> tuple[np.ndarray, ...]:
        # Constant coordinate transports: H_ij = T_i T_j T_i^{-1} T_j^{-1}.
        return tuple(self.transports[i] @ self.transports[j]
                     @ np.linalg.inv(self.transports[i])
                     @ np.linalg.inv(self.transports[j])
                     for i, j in combinations(range(6), 2)
                     for _v in range(16))

    def equivariance_residual(self, coordinate_permutation: Sequence[int]) -> float:
        """Check d0,d1 intertwine the induced coordinate-permutation action."""
        p = tuple(int(x) for x in coordinate_permutation)
        if sorted(p) != list(range(6)):
            raise ValueError("coordinate_permutation must permute range(6)")
        if any(not np.allclose(self.transports[i], self.transports[j], atol=1e-12)
               for i, j in combinations(range(6), 2)):
            raise ValueError("full S6 coordinate equivariance requires equal transports")
        r = self.rank
        es, fs = edges(), squares()
        eidx, fidx = {c:k for k,c in enumerate(es)}, {c:k for k,c in enumerate(fs)}
        def pv(v: int) -> int:
            return sum(((v >> i) & 1) << p[i] for i in range(6))
        p0 = lil_matrix((64*r, 64*r))
        p1 = lil_matrix((len(es)*r, len(es)*r))
        p2 = lil_matrix((len(fs)*r, len(fs)*r))
        eye = np.eye(r)
        for v in range(64):
            _put_block(p0, pv(v), v, eye, r)
        for k, (v, i) in enumerate(es):
            _put_block(p1, eidx[(pv(v), p[i])], k, eye, r)
        for k, (v, i, j) in enumerate(fs):
            a, b = sorted((p[i], p[j]))
            sign = 1.0 if p[i] < p[j] else -1.0
            _put_block(p2, fidx[(pv(v), a, b)], k, sign * eye, r)
        d0, d1 = self.coboundaries()
        return max(float(np.max(np.abs((d0 @ p0 - p1 @ d0).toarray()))),
                   float(np.max(np.abs((d1 @ p1 - p2 @ d1).toarray()))))

    def summary(self) -> dict:
        d0, d1 = self.coboundaries()
        l0, l1, l2 = self.laplacians()
        return {
            "n_vertices": 64, "n_edges": 192, "n_squares": 240,
            "rank": self.rank, "dim_C0": 64*self.rank,
            "dim_C1": 192*self.rank, "dim_C2": 240*self.rank,
            "d1d0_max_abs": float(np.max(np.abs((d1 @ d0).toarray()))),
            "rank_d0": int(np.linalg.matrix_rank(d0.toarray())),
            "rank_d1": int(np.linalg.matrix_rank(d1.toarray())),
            "harmonic_dimensions": [
                64*self.rank-int(np.linalg.matrix_rank(d0.toarray())),
                192*self.rank-int(np.linalg.matrix_rank(d0.toarray()))-int(np.linalg.matrix_rank(d1.toarray())),
                240*self.rank-int(np.linalg.matrix_rank(d1.toarray())),
            ],
            "laplacian_min_eigenvalues": [
                float(np.linalg.eigvalsh(l.toarray())[0]) for l in (l0, l1, l2)
            ],
            "gauge_trivialization_max_edge_residual": max(
                float(np.linalg.norm(
                    self.vertex_gauges_to_trivial()[v | (1 << i)]
                    @ self.transports[i]
                    @ np.linalg.inv(self.vertex_gauges_to_trivial()[v])
                    - np.eye(self.rank), ord="fro"))
                for v, i in edges()
            ),
            "square_holonomy_max_fro_deviation": max(
                float(np.linalg.norm(h-np.eye(self.rank), ord="fro"))
                for h in self.square_holonomies()
            ),
        }
