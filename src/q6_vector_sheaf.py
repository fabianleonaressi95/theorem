"""General vector-valued cellular sheaf on the Q6 cubical complex.

Supports:
- Arbitrary stalk dimension r >= 1 on vertices (64), edges (192), squares (240),
  and cubes (160).
- Explicit restriction maps F_{v<=e}, F_{e<=f}, F_{f<=c} with canonical
  cubical incidence signs from ``src.q6_cubical_complex``.
- Local (matrix-free) vs global (sparse/dense) operator consistency for
  degrees 0, 1, 2.
- Gauge transformations in O(r) and GL(r) (with transported stalk metrics).
- Flat sheaves (delta_{k+1} delta_k = 0) and curved connection sheaves
  (D1 D0 != 0 = square-holonomy defect).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping
import numpy as np

from src.q6_cubical_complex import cubical_coboundaries_exact
from src.q6_sheaf_vision import q6_edges, q6_squares
from src.q6_cubical_bianchi import q6_cubes


@dataclass(frozen=True)
class Q6VectorSheaf:
    """Vector-valued cellular sheaf on Q6^(3) with uniform stalk dimension r."""

    rank: int
    # F_{v <= e}: key (v, ei) -> (r, r) matrix
    edge_restrictions: Mapping[tuple[int, int], np.ndarray]
    # F_{e <= f}: key (ei, fi) -> (r, r) matrix
    face_restrictions: Mapping[tuple[int, int], np.ndarray]
    # F_{f <= c}: key (fi, ci) -> (r, r) matrix (optional for 2-skeleton)
    cube_restrictions: Mapping[tuple[int, int], np.ndarray] | None = None

    @classmethod
    def constant(cls, rank: int) -> "Q6VectorSheaf":
        """Constant sheaf R^r on Q6^(3) (all restriction maps = I_r)."""
        d0, d1, d2 = cubical_coboundaries_exact()
        eye = np.eye(rank, dtype=float)
        edge_r = {}
        for ei in range(d0.shape[0]):
            for v in np.nonzero(d0[ei])[0]:
                edge_r[(int(v), ei)] = eye.copy()
        face_r = {}
        for fi in range(d1.shape[0]):
            for ei in np.nonzero(d1[fi])[0]:
                face_r[(int(ei), fi)] = eye.copy()
        cube_r = {}
        for ci in range(d2.shape[0]):
            for fi in np.nonzero(d2[ci])[0]:
                cube_r[(int(fi), ci)] = eye.copy()
        return cls(rank=rank, edge_restrictions=edge_r,
                   face_restrictions=face_r, cube_restrictions=cube_r)

    @classmethod
    def from_edge_transports(
        cls,
        transports: Mapping[tuple[int, int], np.ndarray],
        rank: int,
    ) -> "Q6VectorSheaf":
        """Build a Q6 2-skeleton connection sheaf from canonical (u<v) edge transports.

        Matches the exact convention of ``q6_degree_one_cubical_weitzenboeck``:
        - On edge e=(u,v), u<v: F_{u<=e} = T_{u->v}, F_{v<=e} = I_r.
        - On square f=(v0,v1,v2,v3): F_{e<=f} parallel-transports each edge's
          target stalk back to v0 along the boundary path, with orientation
          transported for backward edges.
        Note: for curved transports, delta_1 delta_0 != 0 (holonomy defect).
        """
        edges = q6_edges()
        edge_idx = {(u, v): i for i, (u, v, _) in enumerate(edges)}
        squares = q6_squares()
        eye = np.eye(rank, dtype=float)

        def T(a: int, b: int) -> np.ndarray:
            lo, hi = (a, b) if a < b else (b, a)
            mat = np.asarray(transports[(lo, hi)], dtype=float)
            return mat if a < b else np.linalg.inv(mat)

        edge_r: dict[tuple[int, int], np.ndarray] = {}
        for ei, (u, v, _) in enumerate(edges):
            edge_r[(u, ei)] = np.asarray(transports[(u, v)], dtype=float)
            edge_r[(v, ei)] = eye.copy()

        face_r: dict[tuple[int, int], np.ndarray] = {}
        for fi, face in enumerate(squares):
            path = tuple(face)
            prefix_to_base = eye.copy()
            for s in range(3):
                a, b = path[s], path[s + 1]
                lo, hi = (a, b) if a < b else (b, a)
                ei = edge_idx[(lo, hi)]
                oriented = eye if a < b else T(a, b)
                edge_to_base = prefix_to_base @ T(b, a)
                face_r[(ei, fi)] = edge_to_base @ oriented
                prefix_to_base = edge_to_base
            a, b = path[3], path[0]
            lo, hi = (a, b) if a < b else (b, a)
            ei = edge_idx[(lo, hi)]
            face_r[(ei, fi)] = eye.copy() if a < b else T(a, b)

        return cls(rank=rank, edge_restrictions=edge_r,
                   face_restrictions=face_r, cube_restrictions=None)

    @classmethod
    def flat_gauge_sheaf(
        cls,
        vertex_frames: Sequence[np.ndarray] | np.ndarray,
        edge_frames: Sequence[np.ndarray] | np.ndarray | None = None,
        face_frames: Sequence[np.ndarray] | np.ndarray | None = None,
        cube_frames: Sequence[np.ndarray] | np.ndarray | None = None,
    ) -> "Q6VectorSheaf":
        """Construct a guaranteed flat (cochain-complex) sheaf by gauging the constant sheaf."""
        gv = [np.asarray(g, dtype=float) for g in vertex_frames]
        rank = gv[0].shape[0]
        base = cls.constant(rank)
        return base.apply_gauge(gv, edge_frames, face_frames, cube_frames)

    def apply_gauge(
        self,
        vertex_frames: Sequence[np.ndarray] | np.ndarray,
        edge_frames: Sequence[np.ndarray] | np.ndarray | None = None,
        face_frames: Sequence[np.ndarray] | np.ndarray | None = None,
        cube_frames: Sequence[np.ndarray] | np.ndarray | None = None,
    ) -> "Q6VectorSheaf":
        """Apply GL(r) gauge transformation g_k on k-cells: F'_{a<=b} = g_b F_{a<=b} g_a^{-1}."""
        r = self.rank
        gv = [np.asarray(g, dtype=float) for g in vertex_frames]
        gv_inv = [np.linalg.inv(g) for g in gv]

        if edge_frames is None:
            ge = [np.eye(r) for _ in range(192)]
        else:
            ge = [np.asarray(g, dtype=float) for g in edge_frames]
        ge_inv = [np.linalg.inv(g) for g in ge]

        if face_frames is None:
            gf = [np.eye(r) for _ in range(240)]
        else:
            gf = [np.asarray(g, dtype=float) for g in face_frames]
        gf_inv = [np.linalg.inv(g) for g in gf]

        new_edge_r = {
            (v, ei): ge[ei] @ mat @ gv_inv[v]
            for (v, ei), mat in self.edge_restrictions.items()
        }
        new_face_r = {
            (ei, fi): gf[fi] @ mat @ ge_inv[ei]
            for (ei, fi), mat in self.face_restrictions.items()
        }
        new_cube_r = None
        if self.cube_restrictions is not None:
            if cube_frames is None:
                gc = [np.eye(r) for _ in range(160)]
            else:
                gc = [np.asarray(g, dtype=float) for g in cube_frames]
            new_cube_r = {
                (fi, ci): gc[ci] @ mat @ gf_inv[fi]
                for (fi, ci), mat in self.cube_restrictions.items()
            }
        return Q6VectorSheaf(
            rank=r,
            edge_restrictions=new_edge_r,
            face_restrictions=new_face_r,
            cube_restrictions=new_cube_r,
        )

    def assemble_coboundaries(self) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
        """Assemble global coboundary matrices D0, D1 (and D2 if cube_restrictions present)."""
        r = self.rank
        d0_int, d1_int, d2_int = cubical_coboundaries_exact()

        D0 = np.zeros((192 * r, 64 * r), dtype=float)
        for (v, ei), mat in self.edge_restrictions.items():
            sign = float(d0_int[ei, v])
            D0[ei * r:(ei + 1) * r, v * r:(v + 1) * r] = sign * mat

        D1 = np.zeros((240 * r, 192 * r), dtype=float)
        for (ei, fi), mat in self.face_restrictions.items():
            sign = float(d1_int[fi, ei])
            D1[fi * r:(fi + 1) * r, ei * r:(ei + 1) * r] = sign * mat

        D2 = None
        if self.cube_restrictions is not None:
            D2 = np.zeros((160 * r, 240 * r), dtype=float)
            for (fi, ci), mat in self.cube_restrictions.items():
                sign = float(d2_int[ci, fi])
                D2[ci * r:(ci + 1) * r, fi * r:(fi + 1) * r] = sign * mat

        return D0, D1, D2

    def assemble_laplacians(self) -> dict[int, np.ndarray]:
        """Assemble global sheaf Laplacians Delta_0, Delta_1, Delta_2."""
        D0, D1, D2 = self.assemble_coboundaries()
        laps = {
            0: D0.T @ D0,
            1: D0 @ D0.T + D1.T @ D1,
        }
        if D2 is not None:
            laps[2] = D1 @ D1.T + D2.T @ D2
            laps[3] = D2 @ D2.T
        else:
            laps[2] = D1 @ D1.T
        return laps

    def apply_laplacian_local(self, degree: int, x: np.ndarray) -> np.ndarray:
        """Matrix-free local incidence-wise sheaf Laplacian for degree 0, 1, or 2."""
        r = self.rank
        d0_int, d1_int, d2_int = cubical_coboundaries_exact()
        arr = np.asarray(x, dtype=float)
        was_flat = arr.ndim == 1

        if degree == 0:
            vals = arr.reshape(64, r) if was_flat else arr
            edge_res = np.zeros((192, r), dtype=float)
            for (v, ei), mat in self.edge_restrictions.items():
                edge_res[ei] += float(d0_int[ei, v]) * (mat @ vals[v])
            out = np.zeros((64, r), dtype=float)
            for (v, ei), mat in self.edge_restrictions.items():
                out[v] += float(d0_int[ei, v]) * (mat.T @ edge_res[ei])
            return out.reshape(-1) if was_flat else out

        if degree == 1:
            vals = arr.reshape(192, r) if was_flat else arr
            # D0 D0^T
            v_acc = np.zeros((64, r), dtype=float)
            for (v, ei), mat in self.edge_restrictions.items():
                v_acc[v] += float(d0_int[ei, v]) * (mat.T @ vals[ei])
            out = np.zeros((192, r), dtype=float)
            for (v, ei), mat in self.edge_restrictions.items():
                out[ei] += float(d0_int[ei, v]) * (mat @ v_acc[v])
            # D1^T D1
            f_acc = np.zeros((240, r), dtype=float)
            for (ei, fi), mat in self.face_restrictions.items():
                f_acc[fi] += float(d1_int[fi, ei]) * (mat @ vals[ei])
            for (ei, fi), mat in self.face_restrictions.items():
                out[ei] += float(d1_int[fi, ei]) * (mat.T @ f_acc[fi])
            return out.reshape(-1) if was_flat else out

        if degree == 2:
            vals = arr.reshape(240, r) if was_flat else arr
            # D1 D1^T
            e_acc = np.zeros((192, r), dtype=float)
            for (ei, fi), mat in self.face_restrictions.items():
                e_acc[ei] += float(d1_int[fi, ei]) * (mat.T @ vals[fi])
            out = np.zeros((240, r), dtype=float)
            for (ei, fi), mat in self.face_restrictions.items():
                out[fi] += float(d1_int[fi, ei]) * (mat @ e_acc[ei])
            # D2^T D2 if 3-cells present
            if self.cube_restrictions is not None:
                c_acc = np.zeros((160, r), dtype=float)
                for (fi, ci), mat in self.cube_restrictions.items():
                    c_acc[ci] += float(d2_int[ci, fi]) * (mat @ vals[fi])
                for (fi, ci), mat in self.cube_restrictions.items():
                    out[fi] += float(d2_int[ci, fi]) * (mat.T @ c_acc[ci])
            return out.reshape(-1) if was_flat else out

        raise ValueError("degree must be 0, 1, or 2")
