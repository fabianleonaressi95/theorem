"""QC-Chain Hodge module: the filled 2x2 square as a test cellular complex.

This module implements the chain complex, Hodge Laplacians, spectral
data, edge-flow energy, coherence and Hodge decomposition for the
simplest nontrivial 2-dimensional cell complex: a single square 2-cell
bounded by four edges and four vertices.

Conventions
-----------
Chains are column vectors.  The boundary operator d_k maps k-chains to
(k-1)-chains, so ``B_k`` has shape ``(n_{k-1}, n_k)`` and the chain
identity is ``B1 @ B2 = 0``.

For the square test case:

* vertices  v0=(0,0), v1=(1,0), v2=(1,1), v3=(0,1)
* edges     e0: v0->v1, e1: v1->v2, e2: v2->v3, e3: v3->v0  (counterclockwise)
* face      f bounded by e0+e1+e2+e3

The filled square is contractible, so the Betti numbers are
``(beta0, beta1, beta2) = (1, 0, 0)`` and the edge Hodge Laplacian
Delta1 = B1.T @ B1 + B2 @ B2.T is positive definite with spectrum
{2, 2, 4, 4} (eigenvalue 2 and eigenvalue 4 each have multiplicity two;
see ``spectral_analysis``).

This is a mathematical test-bed module.  It makes no claims about
blockchain or distributed-ledger security.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Sequence

import numpy as np


# ---------------------------------------------------------------------------
# Complex construction
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class CellComplex:
    """Boundary matrices and cell metadata for a finite cell complex."""

    B1: np.ndarray          # (n_vertices, n_edges)
    B2: np.ndarray          # (n_edges, n_faces)
    vertices: tuple
    edges: tuple            # ((tail, head), ...)
    faces: tuple            # tuple of edge-index tuples, oriented boundaries


def square_complex() -> CellComplex:
    """Return the filled unit square as a CellComplex.

    Vertex order v0..v3 counterclockwise; edges oriented counterclockwise;
    the single face has boundary coefficient +1 on every edge.
    """
    vertices = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    faces = ((0, 1, 2, 3),)

    B1 = np.zeros((len(vertices), len(edges)), dtype=float)
    for e, (tail, head) in enumerate(edges):
        B1[tail, e] = -1.0
        B1[head, e] = +1.0

    B2 = np.zeros((len(edges), len(faces)), dtype=float)
    for f, boundary in enumerate(faces):
        for e in boundary:
            B2[e, f] = 1.0

    return CellComplex(B1=B1, B2=B2, vertices=vertices,
                       edges=edges, faces=faces)


def unfilled_square_complex() -> CellComplex:
    """Return the perimeter 4-cycle without the square 2-cell.

    Same vertices and edges as ``square_complex`` but ``B2`` has zero
    columns, so the perimeter flow is harmonic: Betti numbers are
    ``(beta0, beta1, beta2) = (1, 1, 0)``.  Adding the 2-cell changes
    beta1 from 1 to 0.
    """
    base = square_complex()
    B2_empty = np.zeros((len(base.edges), 0), dtype=float)
    return CellComplex(B1=base.B1, B2=B2_empty,
                       vertices=base.vertices, edges=base.edges,
                       faces=())


def square_grid_complex(nx: int, ny: int) -> CellComplex:
    """Return an ``nx`` by ``ny`` grid of square cells (filled complex).

    Used as a benchmark interface for larger cellular complexes.  Vertex
    indexing is row-major ``v = y * (nx + 1) + x``.  All horizontal and
    vertical grid edges plus every elementary square face are included.
    """
    if nx < 1 or ny < 1:
        raise ValueError("grid dimensions must be positive")

    def vid(x, y):
        return y * (nx + 1) + x

    vertices = tuple((float(x), float(y))
                     for y in range(ny + 1) for x in range(nx + 1))

    edges = []
    edge_index = {}

    def add_edge(a, b):
        # Canonical orientation: increasing vertex index.
        key = (a, b) if a < b else (b, a)
        if key not in edge_index:
            edge_index[key] = len(edges)
            edges.append(key)

    for y in range(ny + 1):
        for x in range(nx):
            add_edge(vid(x, y), vid(x + 1, y))       # horizontal
    for y in range(ny):
        for x in range(nx + 1):
            add_edge(vid(x, y), vid(x, y + 1))       # vertical

    faces = []
    for y in range(ny):
        for x in range(nx):
            v_bl, v_br = vid(x, y), vid(x + 1, y)
            v_tr, v_tl = vid(x + 1, y + 1), vid(x, y + 1)
            # Counterclockwise boundary: bottom, right, top (right-to-left),
            # left (top-to-bottom).
            boundary = []
            for a, b in ((v_bl, v_br), (v_br, v_tr),
                         (v_tr, v_tl), (v_tl, v_bl)):
                key = (a, b) if a < b else (b, a)
                e = edge_index[key]
                # sign: +1 if the stored edge direction agrees with a->b
                sign = 1.0 if key == (a, b) else -1.0
                boundary.append((e, sign))
            faces.append(tuple(boundary))

    n_v, n_e, n_f = len(vertices), len(edges), len(faces)
    B1 = np.zeros((n_v, n_e), dtype=float)
    for e, (a, b) in enumerate(edges):
        B1[a, e] = -1.0
        B1[b, e] = +1.0
    B2 = np.zeros((n_e, n_f), dtype=float)
    for f, boundary in enumerate(faces):
        for e, sign in boundary:
            B2[e, f] = sign

    return CellComplex(B1=B1, B2=B2, vertices=vertices,
                       edges=edges, faces=faces)


# ---------------------------------------------------------------------------
# Chain-complex identity and Hodge Laplacians
# ---------------------------------------------------------------------------

def _validated_boundaries(B1: np.ndarray, B2: np.ndarray,
                         tol: float = 1e-10) -> tuple[np.ndarray, np.ndarray]:
    """Validate dimensions, finite entries and the chain identity B1 @ B2 = 0."""
    if not np.isfinite(tol) or tol <= 0:
        raise ValueError("tol must be finite and positive")
    B1 = np.asarray(B1, dtype=float)
    B2 = np.asarray(B2, dtype=float)
    if B1.ndim != 2 or B2.ndim != 2:
        raise ValueError("B1 and B2 must be two-dimensional matrices")
    if B1.shape[1] != B2.shape[0]:
        raise ValueError("B1 columns must equal B2 rows")
    if not np.all(np.isfinite(B1)) or not np.all(np.isfinite(B2)):
        raise ValueError("boundary matrices must contain only finite values")
    residual = float(np.max(np.abs(B1 @ B2))) if B1.shape[0] and B2.shape[1] else 0.0
    scale = max(1.0, float(np.linalg.norm(B1, ord=np.inf)) *
                float(np.linalg.norm(B2, ord=np.inf)))
    if residual > tol * scale:
        raise ValueError(f"chain identity B1 @ B2 = 0 violated (residual={residual:g})")
    return B1, B2


def check_chain_identity(B1: np.ndarray, B2: np.ndarray) -> float:
    """Return ||B1 @ B2||_max; zero iff the chain identity holds."""
    P = np.asarray(B1) @ np.asarray(B2)
    if P.size == 0:
        return 0.0
    return float(np.max(np.abs(P)))


def validate_boundary_matrices(B1: np.ndarray, B2: np.ndarray,
                               tol: float = 1e-9) -> None:
    """Raise ``ValueError`` unless ``B1``, ``B2`` are a valid chain pair.

    Checks that both are two-dimensional, that ``B1`` has one row per
    vertex and ``B2`` has one row per edge with matching edge count,
    and that the chain identity ``B1 @ B2 = 0`` holds within ``tol``.
    """
    B1 = np.asarray(B1)
    B2 = np.asarray(B2)
    if B1.ndim != 2 or B2.ndim != 2:
        raise ValueError("B1 and B2 must be 2-D matrices")
    if B1.shape[1] != B2.shape[0]:
        raise ValueError(
            f"edge count mismatch: B1 has {B1.shape[1]} columns but "
            f"B2 has {B2.shape[0]} rows")
    residual = check_chain_identity(B1, B2)
    if residual > tol:
        raise ValueError(
            f"chain identity violated: ||B1 @ B2||_max = {residual}")
    """Return ||B1 @ B2||_max; validates dimensions and finite entries."""
    B1 = np.asarray(B1, dtype=float)
    B2 = np.asarray(B2, dtype=float)
    if B1.ndim != 2 or B2.ndim != 2 or B1.shape[1] != B2.shape[0]:
        raise ValueError("incompatible boundary-matrix dimensions")
    if not np.all(np.isfinite(B1)) or not np.all(np.isfinite(B2)):
        raise ValueError("boundary matrices must contain only finite values")
    product = B1 @ B2
    return float(np.max(np.abs(product))) if product.size else 0.0


def hodge_laplacians(B1: np.ndarray, B2: np.ndarray):
    """Return (Delta0, Delta1, Delta2) after checking the chain-complex identity.

    Delta0 = B1 @ B1.T; Delta1 = B1.T @ B1 + B2 @ B2.T;
    Delta2 = B2.T @ B2. A failed B1 @ B2 = 0 identity is rejected.
    """
    B1, B2 = _validated_boundaries(B1, B2)
    return (B1 @ B1.T,
            B1.T @ B1 + B2 @ B2.T,
            B2.T @ B2)


# ---------------------------------------------------------------------------
# Spectral analysis and Betti numbers
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SpectralReport:
    """Eigen-data and homology invariants of a cell complex."""

    eigenvalues: dict          # "Delta0"/"Delta1"/"Delta2" -> sorted array
    eigenvectors: dict         # same keys -> column-stacked eigenvectors
    ranks: dict                # boundary ranks and Laplacian ranks
    nullities: dict            # Laplacian nullities (= Betti numbers)
    betti: tuple               # (beta0, beta1, beta2)


def _spectrum(D: np.ndarray):
    w, V = np.linalg.eigh(np.asarray(D, dtype=float))
    order = np.argsort(w)
    return w[order], V[:, order]


def spectral_analysis(B1: np.ndarray, B2: np.ndarray,
                      tol: float = 1e-10) -> SpectralReport:
    """Compute spectra, ranks, nullities and Betti numbers."""
    D0, D1, D2 = hodge_laplacians(B1, B2)
    spectra = {k: _spectrum(D) for k, D in
               (("Delta0", D0), ("Delta1", D1), ("Delta2", D2))}

    def nullity(D):
        return int(np.sum(_spectrum(D)[0] <= tol))

    betti = (nullity(D0), nullity(D1), nullity(D2))
    ranks = {
        "B1": int(np.linalg.matrix_rank(B1, tol=tol)),
        "B2": int(np.linalg.matrix_rank(B2, tol=tol)),
        "Delta0": int(np.linalg.matrix_rank(D0, tol=tol)),
        "Delta1": int(np.linalg.matrix_rank(D1, tol=tol)),
        "Delta2": int(np.linalg.matrix_rank(D2, tol=tol)),
    }
    nullities = {"Delta0": betti[0], "Delta1": betti[1], "Delta2": betti[2]}
    return SpectralReport(
        eigenvalues={k: v[0] for k, v in spectra.items()},
        eigenvectors={k: v[1] for k, v in spectra.items()},
        ranks=ranks, nullities=nullities, betti=betti)


# ---------------------------------------------------------------------------
# Edge-flow energy and coherence
# ---------------------------------------------------------------------------

def edge_energy(f: Sequence[float], Delta1: np.ndarray,
                lambda_geom: float = 0.0,
                R_curv: float = 0.0) -> float:
    """Edge-flow energy E(f) = 0.5 f^T Delta1 f + lambda_geom * R_curv.

    ``R_curv`` is a geometric curvature penalty supplied by the caller;
    it is zero for the flat square test complex.
    """
    f = np.asarray(f, dtype=float)
    if f.ndim != 1 or f.shape[0] != Delta1.shape[0]:
        raise ValueError(
            f"flow length {f.shape} incompatible with Delta1 "
            f"of shape {Delta1.shape}")
    return float(0.5 * f @ Delta1 @ f + lambda_geom * R_curv)


def coherence(f: Sequence[float], beta: float,
              Delta1: np.ndarray | None = None,
              B1: np.ndarray | None = None,
              B2: np.ndarray | None = None,
              lambda_geom: float = 0.0,
              R_curv: float = 0.0) -> float:
    """Coherence C = exp(-beta * E(f)).

    Pass either ``Delta1`` directly or the boundary matrices ``B1, B2``
    from which it is built.
    """
    if Delta1 is None:
        if B1 is None or B2 is None:
            raise ValueError("provide Delta1 or both B1 and B2")
        Delta1 = hodge_laplacians(B1, B2)[1]
    E = edge_energy(f, Delta1, lambda_geom=lambda_geom, R_curv=R_curv)
    return float(np.exp(-beta * E))


def coherence_threshold_energy(C_crit: float, beta: float) -> float:
    """Energy at which coherence equals ``C_crit``: E_c = -ln(C_crit)/beta.

    For 0 < C_crit < 1 and beta > 0 this is the exact inversion of
    C = exp(-beta E).
    """
    if not (0.0 < C_crit < 1.0):
        raise ValueError("C_crit must lie in (0, 1)")
    if beta <= 0:
        raise ValueError("beta must be positive")
    return float(-np.log(C_crit) / beta)


def uniform_flow_energy(Delta1: np.ndarray, amplitude: float = 1.0) -> float:
    """Analytic energy of a uniform edge flow f = amplitude * 1.

    For the square, B1 @ 1 = 0 (divergence-free) and B2.T @ 1 sums the
    face boundary to 4, so 1^T Delta1 1 = 16 and E = 8 * amplitude^2.
    """
    f = np.full(Delta1.shape[0], amplitude, dtype=float)
    return edge_energy(f, Delta1)


# ---------------------------------------------------------------------------
# Hodge decomposition
# ---------------------------------------------------------------------------

def hodge_decomposition(f: Sequence[float], B1: np.ndarray,
                        B2: np.ndarray, tol: float = 1e-10) -> dict:
    """Orthogonally decompose f and independently project onto ker(Delta1).

    The harmonic component is computed from the numerical nullspace of Delta1;
    it is not defined as the reconstruction remainder. Invalid chain matrices,
    non-finite data and incompatible cochain dimensions raise ValueError.
    """
    B1 = np.asarray(B1, dtype=float)
    B2 = np.asarray(B2, dtype=float)
    if B1.ndim != 2 or B2.ndim != 2:
        raise ValueError("B1 and B2 must be two-dimensional matrices")
    if B1.shape[1] != B2.shape[0]:
        raise ValueError("B1 and B2 have incompatible chain dimensions")
    f = np.asarray(f, dtype=float)
    if f.ndim != 1 or f.shape[0] != B1.shape[1]:
        raise ValueError(
            "f must be a one-dimensional edge cochain "
            "with one value per edge")
    if not np.all(np.isfinite(f)) or not np.all(np.isfinite(B1)) \
            or not np.all(np.isfinite(B2)):
        raise ValueError("f, B1 and B2 must contain only finite values")
    chain_defect = float(np.linalg.norm(B1 @ B2, ord=np.inf)) \
        if B2.shape[1] else 0.0
    if chain_defect > 1e-12:
        raise ValueError(
            "invalid chain complex: chain identity "
            f"B1 @ B2 = 0 violated, ||B1 @ B2||_inf={chain_defect:.3e}")

    D0 = B1 @ B1.T
    D1 = B1.T @ B1 + B2 @ B2.T

    # Orthogonal projections onto im(B1.T) and im(B2).
    G = B1.T @ np.linalg.pinv(D0) @ B1 @ f if D0.size else np.zeros_like(f)
    face_gram = B2.T @ B2
    C = B2 @ np.linalg.pinv(face_gram) @ B2.T @ f \
        if face_gram.size else np.zeros_like(f)

    # Independent harmonic projection: eigenvectors spanning ker(Delta1).
    eigenvalues, eigenvectors = np.linalg.eigh(D1)
    spectral_scale = max(1.0, float(np.max(np.abs(eigenvalues)))
                         if eigenvalues.size else 1.0)
    if eigenvalues.size and float(np.min(eigenvalues)) \
            < -tol * spectral_scale:
        raise ValueError("Delta1 is not positive semidefinite")
    kernel = eigenvectors[:, eigenvalues <= tol * spectral_scale]
    H = kernel @ (kernel.T @ f) if kernel.shape[1] else np.zeros_like(f)

    residual = float(np.linalg.norm(f - G - C - H))
    orthogonality = {
        "gradient_co_gradient": float(abs(G @ C)),
        "gradient_harmonic": float(abs(G @ H)),
        "co_gradient_harmonic": float(abs(C @ H)),
    }
    harmonic_residual = float(np.linalg.norm(D1 @ H))
    harmonic_boundary_norm = float(np.linalg.norm(B1 @ H))
    harmonic_coboundary_norm = float(np.linalg.norm(B2.T @ H))
    flow_scale = max(1.0, float(np.linalg.norm(f)))
    harmonic_tolerance = 1e-9 * flow_scale
    orthogonality_tolerance = 1e-9 * flow_scale ** 2
    harmonic_valid = (
        harmonic_boundary_norm <= harmonic_tolerance
        and harmonic_coboundary_norm <= harmonic_tolerance
        and max(orthogonality.values(), default=0.0)
        <= orthogonality_tolerance
    )
    return {
        "gradient": G,
        "co_gradient": C,
        "harmonic": H,
        "reconstruction_residual": residual,
        "harmonic_norm": float(np.linalg.norm(H)),
        "harmonic_laplacian_residual": harmonic_residual,
        "orthogonality_residuals": orthogonality,
        "chain_defect_inf": chain_defect,
        "harmonic_boundary_norm": harmonic_boundary_norm,
        "harmonic_coboundary_norm": harmonic_coboundary_norm,
        "harmonic_validated": bool(harmonic_valid),
    }


def hodge_energy_components(f: Sequence[float], B1: np.ndarray,
                            B2: np.ndarray) -> dict:
    """Return exact/coexact/harmonic contributions to the Hodge energy.

    The convention is E_H = 1/2 f.T Delta1 f.  The harmonic component
    has zero Hodge energy by construction; this is a documented blind
    spot, not a claim that harmonic circulation is physically harmless.
    """
    dec = hodge_decomposition(f, B1, B2)
    g, c, h = dec["gradient"], dec["co_gradient"], dec["harmonic"]
    e_gradient = 0.5 * float(np.linalg.norm(B1 @ g) ** 2)
    e_curl = 0.5 * float(np.linalg.norm(B2.T @ c) ** 2)
    e_harmonic = 0.0
    direct = 0.5 * float(np.asarray(f, dtype=float) @
                         hodge_laplacians(B1, B2)[1] @
                         np.asarray(f, dtype=float))
    return {
        "gradient_energy": e_gradient,
        "coexact_energy": e_curl,
        "harmonic_energy": e_harmonic,
        "total_energy": e_gradient + e_curl + e_harmonic,
        "direct_energy": direct,
        "energy_identity_residual": abs(direct - (e_gradient + e_curl)),
        "harmonic_norm": dec["harmonic_norm"],
        "harmonic_validated": dec["harmonic_validated"],
    }


# ---------------------------------------------------------------------------
# Orientation handling
# ---------------------------------------------------------------------------

def flip_edge_orientation(B1: np.ndarray, B2: np.ndarray,
                          edge: int) -> tuple[np.ndarray, np.ndarray]:
    """Return new boundary matrices with edge ``edge`` reversed.

    Reversing an edge negates its column in B1 and its row in B2.  An
    edge cochain component transforms with the same sign flip, so all
    physical energies are invariant.
    """
    B1n = B1.copy()
    B2n = B2.copy()
    B1n[:, edge] *= -1.0
    B2n[edge, :] *= -1.0
    return B1n, B2n


def transform_cochain_under_flip(f: Sequence[float], edge: int) -> np.ndarray:
    """Transform an edge cochain consistently with an orientation flip."""
    fn = np.asarray(f, dtype=float).copy()
    fn[edge] *= -1.0
    return fn


# ---------------------------------------------------------------------------
# Benchmark interface
# ---------------------------------------------------------------------------

def benchmark_complex(nx: int, ny: int):
    """Build a grid complex and return sizes plus Laplacian timing data."""
    c = square_grid_complex(nx, ny)
    t0 = time.perf_counter()
    D0, D1, D2 = hodge_laplacians(c.B1, c.B2)
    t_lap = time.perf_counter() - t0
    t0 = time.perf_counter()
    rep = spectral_analysis(c.B1, c.B2)
    t_spec = time.perf_counter() - t0
    return {
        "complex": c,
        "counts": {"vertices": c.B1.shape[0],
                   "edges": c.B1.shape[1],
                   "faces": c.B2.shape[1]},
        "chain_identity_residual": check_chain_identity(c.B1, c.B2),
        "laplacian_time_s": t_lap,
        "spectral_time_s": t_spec,
        "betti": rep.betti,
        "edge_spectrum": rep.eigenvalues["Delta1"],
    }


# ---------------------------------------------------------------------------
# Sparse operators and iterative spectral path
# ---------------------------------------------------------------------------

def hodge_laplacians_sparse(B1, B2):
    """Return (Delta0, Delta1, Delta2) as ``scipy.sparse.csr_matrix``.

    Same formulas as ``hodge_laplacians`` but avoids densifying the
    boundary matrices.  Accepts dense or sparse inputs.
    """
    from scipy import sparse

    B1s = sparse.csr_matrix(B1, dtype=float)
    B2s = sparse.csr_matrix(B2, dtype=float)
    return (B1s @ B1s.T,
            B1s.T @ B1s + B2s @ B2s.T,
            B2s.T @ B2s)


def _smallest_eigenvalues(D, k: int, tol: float = 1e-10):
    """Smallest ``k`` eigenvalues of a sparse PSD matrix.

    Falls back to dense ``eigh`` when the matrix is too small for
    ``eigsh`` (which requires k < N - 1).
    """
    from scipy import sparse
    from scipy.sparse import linalg as sla

    n = D.shape[0]
    if n == 0:
        return np.zeros(0)
    k = min(k, n - 1) if n > 2 else n
    if k < 1:
        k = 1
    if n <= k + 2:
        # Too small for eigsh: return the full dense spectrum.
        return np.sort(np.linalg.eigvalsh(D.toarray() if sparse.issparse(D)
                                        else np.asarray(D)))
    try:
        w = sla.eigsh(D, k=k, which="SA", return_eigenvectors=False,
                      tol=tol, maxiter=10000)
        return np.sort(np.real(w))
    except Exception:
        # Iterative solver failed to converge: report honestly via dense
        # path only for small matrices, otherwise re-raise.
        if n <= 512:
            return np.sort(np.linalg.eigvalsh(D.toarray()))
        raise


def betti_sparse(B1, B2, k_extra: int = 8,
                 tol: float = 1e-8) -> dict:
    """Betti numbers via sparse operators, without dense eigendecomposition.

    * beta0: connected components of the 1-skeleton graph (exact).
    * beta1: nullity of Delta1 estimated from its ``k_extra + margin``
      smallest eigenvalues computed by ``eigsh``.
    * beta2: same for Delta2 (zero when there are no 2-cells).

    If the requested window is too small to contain the whole harmonic
    space, the corresponding entry is flagged ``truncated`` — it is a
    lower bound on the Betti number, not an exact value.
    """
    import scipy.sparse as sp
    import scipy.sparse.csgraph as csgraph

    B1s = sp.csr_matrix(B1, dtype=float)
    B2s = sp.csr_matrix(B2, dtype=float)
    n_v, n_e = B1s.shape
    n_f = B2s.shape[1]

    G = B1s.copy()
    G.data[:] = 1.0
    G.sum_duplicates()
    adj = (G @ G.T).tocsr()          # vertex-vertex adjacency (n_v x n_v)
    adj.setdiag(0)
    adj.eliminate_zeros()
    n_comp = int(csgraph.connected_components(adj, directed=False)[0])
    beta0 = n_comp

    D1 = B1s.T @ B1s + B2s @ B2s.T
    D2 = B2s.T @ B2s

    def nullity(D, dim):
        if dim == 0:
            return 0, np.zeros(0), False
        k = min(dim, max(4, k_extra + 4))
        w = _smallest_eigenvalues(D, k=k, tol=tol)
        scale = max(1.0, float(w[-1]) if w.size else 1.0)
        count = int(np.sum(w <= tol * scale))
        truncated = count >= len(w) and len(w) < dim
        return count, w, truncated

    b1, w1, t1 = nullity(D1, n_e)
    b2, w2, t2 = nullity(D2, n_f)
    return {
        "betti": (beta0, b1, b2),
        "truncated": {"Delta1": t1, "Delta2": t2},
        "smallest_eigenvalues": {"Delta1": w1, "Delta2": w2},
    }


def edge_energy_sparse(f, Delta1) -> float:
    """E(f) = 0.5 f^T Delta1 f for a sparse ``Delta1`` (csr_matrix)."""
    f = np.asarray(f, dtype=float)
    if f.ndim != 1 or f.shape[0] != Delta1.shape[0]:
        raise ValueError(
            f"flow length {f.shape} incompatible with Delta1 "
            f"of shape {Delta1.shape}")
    return float(0.5 * float(f @ (Delta1 @ f)))
