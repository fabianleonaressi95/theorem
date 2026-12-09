"""Spectral convergence probe: combinatorial Maxwell operator on refined cubes.

Q6 is the cubical complex of the 6-cube [0,1]^6 with n=1 segment per
axis (64 vertices, 192 edges, 240 square faces). Refinement level r
takes n = 2^r segments per axis, giving the product cubical complex
of the (n+1)^6 grid:

  vertices = (n+1)^6
  k-cells   = C(6,k) * n^k * (n+1)^(6-k)

Level 0 reproduces Q6 exactly (n=1). Level 1: 729 v, 2916 e, 4860 f.

We build signed incidence D0 (edges x vertices) and D1 (faces x edges)
with the canonical cubical orientation, form the combinatorial Maxwell
kernel K = D1^T D1, and compare extremal eigenvalues across levels.

Scaling note: unnormalized combinatorial Laplacian eigenvalues scale
like h^2 under refinement (h = 1/n); rescaling by 1/h^2 is required
before comparing to continuum values. A genuine FEEC statement
requires mass matrices
(projects/de_rham_benchmark/ddr/feec_mass.py) — this probe is a
first data point, NUMERICALLY_VERIFIED, not a convergence proof.
"""
from __future__ import annotations

import itertools
import numpy as np
import scipy.sparse as sp_sparse
import scipy.sparse.linalg as spla


def grid_complex(n):
    """Cubical complex of the (n+1)^6 grid: returns D0, D1 sparse.

    Vertex index: base-(n+1) encoding of 6 coordinates.
    Edge: pair of vertices differing by 1 in exactly one coordinate
    (segment index < n), oriented in +coordinate direction.
    Face: unit square in coordinates (i,j), oriented counterclockwise
    in the (i,j)-plane with i<j (lexicographic corner order).
    """
    N = n + 1
    # vertex index from coordinate tuple
    def vidx(coord):
        idx = 0
        for c in coord:
            idx = idx * N + c
        return idx

    coords = list(itertools.product(range(N), repeat=6))
    assert len(coords) == N ** 6
    vindex = {c: i for i, c in enumerate(coords)}

    # edges: for each vertex, for each axis, segment s in [0,n)
    edges = []          # (v_head_minus?, tail, head, axis)
    for c in coords:
        for ax in range(6):
            if c[ax] < n:
                c2 = list(c); c2[ax] += 1; c2 = tuple(c2)
                edges.append((vindex[c], vindex[c2], ax))
    E = len(edges)      # 6 * n * N^5

    # D0: E x V, D0[e, tail] = -1, D0[e, head] = +1
    rows = np.tile(np.arange(E), 2)
    cols = np.array([e[0] for e in edges] + [e[1] for e in edges])
    vals = np.array([-1] * E + [1] * E, dtype=np.int8)
    D0 = sp_sparse.csr_matrix((vals, (rows, cols)), shape=(E, len(coords)))

    # faces: for each pair of axes i<j, each "base corner" with
    # c[i] < n, c[j] < n; corners (c, c+ei, c+ei+ej, c+ej)
    edge_lookup = {}
    for ei, (a, b, ax) in enumerate(edges):
        edge_lookup[frozenset((a, b))] = ei

    faces = []
    for i in range(6):
        for j in range(i + 1, 6):
            for c in coords:
                if c[i] < n and c[j] < n:
                    ci = list(c); ci[i] += 1; ci = tuple(ci)
                    cj = list(c); cj[j] += 1; cj = tuple(cj)
                    cij = list(c); cij[i] += 1; cij[j] += 1; cij = tuple(cij)
                    corners = [c, ci, cij, cj]  # CCW in (i,j) plane
                    faces.append(corners)
    F = len(faces)      # C(6,2) * n^2 * N^4

    # D1: F x E with boundary signs along the cyclic order
    f_rows, f_cols, f_vals = [], [], []
    for fi, corners in enumerate(faces):
        for a, b in zip(corners, corners[1:] + corners[:1]):
            e = edge_lookup[frozenset((vindex[a], vindex[b]))]
            # orient edge consistently: edge stored tail->head by +axis
            ea, eb, _ = edges[e]
            va, vb = vindex[a], vindex[b]
            # boundary sign: +1 if traversal a->b agrees with edge orient
            f_rows.append(fi)
            f_cols.append(e)
            f_vals.append(1 if (va == ea and vb == eb) else -1)
    D1 = sp_sparse.csr_matrix(
        (np.array(f_vals, dtype=np.int8), (f_rows, f_cols)), shape=(F, E)
    )
    return D0, D1, {"n": n, "V": len(coords), "E": E, "F": F}


def extremal_hodge_eigenvalues(D0, D1, k=8):
    """Extremal eigenvalues of the combinatorial edge Hodge operator.

    H1 = d0 d0^T + d1^T d1  (E x E), positive definite because the
    complex is acyclic (beta_1 = 0, no harmonic 1-modes). Its spectrum
    is the disjoint union of the exact-sector (vertex-Laplacian) and
    coexact-sector (K = d1^T d1) eigenvalues. No shift-invert needed:
    'SA'/'LA' on the sparse SPD operator give the band edges directly.
    """
    H1 = (D0 @ D0.T + D1.T @ D1).tocsr().astype(float)
    lam_min = spla.eigsh(H1, k=k, which="SA", return_eigenvectors=False,
                         tol=1e-8, maxiter=8000)
    lam_max = spla.eigsh(H1, k=k, which="LA", return_eigenvectors=False,
                         tol=1e-8, maxiter=8000)
    return np.sort(lam_min), np.sort(lam_max)


def probe():
    out = {"probe": "Q6_REFINEMENT_COMBINATORIAL_MAXWELL", "levels": {}}
    for n in (1, 2):
        D0, D1, dims = grid_complex(n)
        lam_min, lam_max = extremal_hodge_eigenvalues(D0, D1)
        h = 1.0 / n
        out["levels"][f"n={n}"] = {
            "dims": dims,
            "h": h,
            "hodge_smallest_eigenvalues": [float(x) for x in lam_min],
            "hodge_largest_eigenvalues": [float(x) for x in lam_max],
            "smallest_rescaled_inv_h2": [float(x / (h * h)) for x in lam_min],
            "largest_rescaled_inv_h2": [float(x / (h * h)) for x in lam_max],
        }
        print(f"n={n}: dims={dims}", flush=True)
        print("  min:", np.round(lam_min, 4), flush=True)
        print("  max:", np.round(lam_max, 4), flush=True)
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(probe(), indent=2))
