"""S6-equivariant rank-five coefficient complex on the Q6 cubical 2-skeleton.

The coefficient fiber is the standard (sum-zero) representation of S6.
The cubical coboundaries are the ordinary flat cellular coboundaries,
tensored with that fiber. This is a flat equivariant coefficient system;
it is not a classification of curved gauge connections.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np
from scipy import sparse

N = 6
FIBER_DIM = 5


def vertices():
    return tuple(range(1 << N))


def edges():
    return tuple((v, i) for v in vertices() for i in range(N)
                 if not (v >> i) & 1)


def squares():
    return tuple((v, i, j) for i, j in combinations(range(N), 2)
                 for v in vertices() if not ((v >> i) & 1 or (v >> j) & 1))


def permute_vertex(v: int, permutation: tuple[int, ...]) -> int:
    out = 0
    for old_axis, new_axis in enumerate(permutation):
        if (v >> old_axis) & 1:
            out |= 1 << new_axis
    return out


def _permutation_matrix(permutation: tuple[int, ...]) -> np.ndarray:
    p = np.zeros((N, N), dtype=float)
    for old, new in enumerate(permutation):
        p[new, old] = 1.0
    return p


def standard_fiber_representation(permutation: tuple[int, ...]) -> np.ndarray:
    """Orthogonal 5x5 representation on {x in R^6 : sum(x)=0}."""
    if sorted(permutation) != list(range(N)):
        raise ValueError("permutation must be an element of S6")
    basis = np.eye(N)[:, :FIBER_DIM] - np.eye(N)[:, [N - 1]]
    q, _ = np.linalg.qr(basis)
    return q.T @ _permutation_matrix(permutation) @ q


def cellular_coboundaries():
    """Return integer sparse matrices D0:C0->C1 and D1:C1->C2."""
    vs, es, fs = vertices(), edges(), squares()
    vi = {v: k for k, v in enumerate(vs)}
    ei = {e: k for k, e in enumerate(es)}
    d0r, d0c, d0x = [], [], []
    for r, (v, axis) in enumerate(es):
        d0r.extend((r, r))
        d0c.extend((vi[v], vi[v | (1 << axis)]))
        d0x.extend((-1, 1))
    d0 = sparse.coo_matrix((d0x, (d0r, d0c)),
                           shape=(len(es), len(vs)), dtype=float).tocsr()

    d1r, d1c, d1x = [], [], []
    for r, (v, i, j) in enumerate(fs):
        boundary = (
            ((v, i), 1),
            ((v | (1 << i), j), 1),
            ((v | (1 << j), i), -1),
            ((v, j), -1),
        )
        for edge, sign in boundary:
            d1r.append(r)
            d1c.append(ei[edge])
            d1x.append(sign)
    d1 = sparse.coo_matrix((d1x, (d1r, d1c)),
                           shape=(len(fs), len(es)), dtype=float).tocsr()
    return d0, d1


def cell_permutation_matrices(permutation: tuple[int, ...]):
    """Cochain actions on vertices, positively oriented edges, and squares."""
    if sorted(permutation) != list(range(N)):
        raise ValueError("permutation must be an element of S6")
    vs, es, fs = vertices(), edges(), squares()
    vi = {v: k for k, v in enumerate(vs)}
    ei = {e: k for k, e in enumerate(es)}
    fi = {f: k for k, f in enumerate(fs)}

    p0r, p0c = [], []
    for c, v in enumerate(vs):
        p0r.append(vi[permute_vertex(v, permutation)])
        p0c.append(c)
    p0 = sparse.coo_matrix((np.ones(len(p0r)), (p0r, p0c)),
                           shape=(64, 64)).tocsr()

    p1r, p1c = [], []
    for c, (v, axis) in enumerate(es):
        target = (permute_vertex(v, permutation), permutation[axis])
        p1r.append(ei[target])
        p1c.append(c)
    p1 = sparse.coo_matrix((np.ones(len(p1r)), (p1r, p1c)),
                           shape=(192, 192)).tocsr()

    p2r, p2c, p2x = [], [], []
    for c, (v, i, j) in enumerate(fs):
        gi, gj = permutation[i], permutation[j]
        target = (permute_vertex(v, permutation), min(gi, gj), max(gi, gj))
        p2r.append(fi[target])
        p2c.append(c)
        p2x.append(1.0 if gi < gj else -1.0)
    p2 = sparse.coo_matrix((p2x, (p2r, p2c)),
                           shape=(240, 240)).tocsr()
    return p0, p1, p2


def _max_abs(matrix) -> float:
    matrix = matrix.tocsr()
    return float(np.max(np.abs(matrix.data))) if matrix.nnz else 0.0


def equivariance_residuals(permutation: tuple[int, ...]) -> dict[str, float]:
    """Check D_k rho_k(g) = rho_{k+1}(g) D_k for k=0,1."""
    d0, d1 = cellular_coboundaries()
    p0, p1, p2 = cell_permutation_matrices(permutation)
    rho = sparse.csr_matrix(standard_fiber_representation(permutation))
    r0, r1, r2 = (sparse.kron(p, rho, format="csr") for p in (p0, p1, p2))
    d0f = sparse.kron(d0, sparse.eye(FIBER_DIM), format="csr")
    d1f = sparse.kron(d1, sparse.eye(FIBER_DIM), format="csr")
    return {
        "d0_intertwining": _max_abs(d0f @ r0 - r1 @ d0f),
        "d1_intertwining": _max_abs(d1f @ r1 - r2 @ d1f),
        "d1d0": _max_abs(d1f @ d0f),
        "fiber_orthogonality": float(np.max(np.abs(
            rho.T @ rho - sparse.eye(FIBER_DIM)))),
    }


def audit_s6_generators(tolerance: float = 1e-12) -> dict:
    """Audit the five adjacent transpositions, which generate S6."""
    cases = {}
    for k in range(N - 1):
        p = list(range(N))
        p[k], p[k + 1] = p[k + 1], p[k]
        name = f"s{k + 1}"
        residuals = equivariance_residuals(tuple(p))
        cases[name] = residuals
        if max(residuals.values()) > tolerance:
            raise AssertionError(f"{name}: equivariance residuals {residuals}")
    return {
        "status": "NUMERIC_EQUIVARIANCE_AUDIT",
        "group": "S6",
        "generators_checked": 5,
        "cell_counts": {"vertices": 64, "edges": 192, "squares": 240},
        "fiber_dimension": FIBER_DIM,
        "fiber": "standard irreducible representation {x in R^6 : sum(x_i)=0}",
        "tolerance": tolerance,
        "cases": cases,
        "interpretation": (
            "The exact cubical boundary formulas are S6-equivariant; "
            "floating-point checks certify the chosen orthonormal fiber basis. "
            "This is a flat coefficient system, not a curved-connection result."
        ),
    }
