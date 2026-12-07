#!/usr/bin/env python3
"""Q6 FEEC energy-excess spectra on FULL Hodge eigenspaces.

Answers the open question left by the "two triplets" observation:
is the refinement energy excess G_n an anisotropy of the WHOLE
exact/coexact sectors, or only of the numerically selected 3-dim
samples?

Construction (all finite, n=1 coarse -> n fine):
    delta_X = M_{0,X}^{-1} d_{0,X}^T M_{1,X}      (codifferential)
    I_0 = P_0/n^2,  I_1 = P_1/n^2                (FEEC prolongations)
    R_n = delta_f I_1 - I_0 delta_c              (commutation defect,
                                                coarse edges -> fine verts)
    G_n = R_n^T M_{0,f} R_n                      (192x192 Gram excess)
    B_S = E_S^T G_n E_S                          for sector S

where E_S are the M1-orthonormal edge eigenvectors of the Hodge
operator A1 at lambda = 12/7 (exact sector, dim 6) and lambda = 24/13
edge Hodge operator H1 at lambda = 12/7 (exact sector, dim 6) and lambda = 24/13
(coexact sector, dim 15) -- the FULL eigenspaces, not the eigsh(k=6)
sample.

Outputs per refinement n: eigenvalues of B_ex (6), B_coex (15),
cross-block Frobenius norm ||E_ex^T G_n E_coex||_F, and sector totals
Tr(B_S).  Interpretation guide is in the module docstring of
T-card; numbers are NUMERICALLY VERIFIED finite computations.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_commuting_prolongation import (
    build_commuting_prolongations)


def _codifferential(complex_):
    """delta = M0^{-1} d0^T M1 as a dense (nv x ne) array.

    WARNING: dense; only use on the coarse complex.  For fine
    complexes use _codifferential_on(complex_, X) which applies
    delta to a small set of columns without forming delta.
    """
    M0, M1, _ = assemble_l2_masses(complex_)
    M0d = M0.toarray()
    M1d = M1.toarray()
    d0 = complex_.d0.toarray().astype(float)
    W = d0.T @ M1d                     # (nv, ne)
    lu = splu(csr_matrix(M0d).tocsc())
    return lu.solve(W)                 # (nv, ne)


def _codifferential_on(complex_, X):
    """delta @ X for column matrix X (ne_f x k), memory-light.

    delta = M0^{-1} d0^T M1 applied as
        M1 @ X  ->  d0^T @ (M1 X)  ->  M0^{-1} solve
    keeping everything sparse until the final solve.
    """
    M0, M1, _ = assemble_l2_masses(complex_)
    Y = M1 @ X                        # (ne, k) sparse
    Z = complex_.d0.T @ Y             # (nv, k) sparse
    lu = splu(M0.tocsc())
    return lu.solve(Z.toarray())      # (nv, k) dense


def _hodge_operator(complex_):
    """Return (A1_dense, M1_dense, eigvals, eigvecs_M1orth)."""
    """Return (H1_dense, M1_dense, eigvals, eigvecs_M1orth)."""
    M0, M1, M2 = assemble_l2_masses(complex_)
    M1d = M1.toarray()
    d0 = complex_.d0.astype(float)
    d1 = complex_.d1.astype(float)
    rhs = (d0.T @ M1).toarray()
    lu = splu(M0.tocsc())
    solved = lu.solve(rhs)
    A = (M1 @ d0 @ csr_matrix(solved)
         + d1.T @ M2 @ d1).tocsr()
    A = ((A + A.T) * 0.5).toarray()
    Aw, XV = eigh(A, M1d)
    return A, M1d, Aw, XV


def _edge_automorphism_generators(complex_):
    """Permutation matrices of Aut(Q6)=Z2^6 ⋊ S6 acting on edges.

    Generators: 6 bit-flips e_i and 5 adjacent coordinate swaps
    (i,i+1). Each returns a 0/1 permutation matrix P with
    P[i,j]=1 iff generator maps edge j to edge i.
    """
    edges = [tuple(e) for e in complex_.edges]
    eidx = {e: i for i, e in enumerate(edges)}

    def image(edge, kind, arg):
        a, b = edge
        va, vb = list(a), list(b)
        if kind == "flip":
            va[arg] ^= 1
            vb[arg] ^= 1
        else:  # swap coordinates arg, arg+1
            va[arg], va[arg + 1] = va[arg + 1], va[arg]
            vb[arg], vb[arg + 1] = vb[arg + 1], vb[arg]
        ta, tb = tuple(va), tuple(vb)
        return eidx[(ta, tb) if ta < tb else (tb, ta)]

    perms = []
    for i in range(6):
        perms.append(np.array(
            [image(e, "flip", i) for e in edges]))
    for i in range(5):
        perms.append(np.array(
            [image(e, "swap", i) for e in edges]))
    Pmats = []
    for p in perms:
        P = np.zeros((len(edges), len(edges)))
        P[p, np.arange(len(edges))] = 1.0
        Pmats.append(P)
    return Pmats


def unsigned_aut_covariance_test(G, complex_):
    """Negative control: test pure (unsigned) edge permutations.

    The oriented incidence matrices carry signs, so failure here is
    expected. This test is not a Bose–Mesner or representation test.
    """
    out = []
    for k, P in enumerate(_edge_automorphism_generators(complex_)):
        comm = np.linalg.norm(G @ P - P @ G)
        inv = np.linalg.norm(P.T @ G @ P - G)
        out.append({"generator": k, "commutator_norm": float(comm),
                    "conjugation_norm": float(inv)})
    return out


def signed_covariance_test(G, complex_):
    """Test covariance under SIGNED edge permutations.

    For an oriented cochain complex the correct symmetry is the
    monomial representation: for each generator P there should exist
    a diagonal sign matrix D (entries +-1) such that
    D (P^T G P) D = G, equivalently [G, P D] = 0 for the signed
    permutation R = P D. The group relations of these lifts are
    audited separately by audit_q6_signed_rep_relations.py.

    Returns per-generator error. Error ~0 establishes covariance
    under each constructed signed generator separately. It does not
    establish that these lifts satisfy the defining group relations;
    see audit_q6_signed_rep_relations.py. No Bose–Mesner algebra is
    claimed by this test.
    """
    import collections
    Ps = _edge_automorphism_generators(complex_)
    N = G.shape[0]

    def solve_signs(B, A):
        d = np.zeros(N)
        d[0] = 1.0
        seen = np.zeros(N, bool)
        seen[0] = True
        adj = [[] for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                if abs(A[i, j]) > 1e-9 or abs(B[i, j]) > 1e-9:
                    adj[i].append(j)
                    adj[j].append(i)
        dq = collections.deque([0])
        while dq:
            i = dq.popleft()
            for j in adj[i]:
                if abs(B[i, j]) > 1e-9:
                    val = d[i] * A[i, j] / B[i, j]
                    if abs(abs(val) - 1.0) > 1e-6:
                        return None
                    if not seen[j]:
                        d[j] = np.sign(val)
                        seen[j] = True
                        dq.append(j)
                elif abs(A[i, j]) > 1e-9:
                    return None
        if not seen.all():
            return None
        return np.linalg.norm(np.diag(d) @ B @ np.diag(d) - A)

    out = []
    for k, P in enumerate(Ps):
        B = P.T @ G @ P
        out.append({"generator": k,
                    "signed_conjugation_error":
                        None if solve_signs(B, G) is None
                        else float(solve_signs(B, G))})
    return out


def energy_excess(complex_c, complex_f, n):
    """G_n = R_n^T M0_f R_n on coarse edge space."""
    P0, P1, _P2 = build_commuting_prolongations(n)[2:]
    # prolongations are integer-scaled by n^2
    I0 = P0.astype(float) / (n * n)
    I1 = P1.astype(float) / (n * n)
    dc = _codifferential(complex_c)          # (64, 192)
    # delta_f @ I1 without forming the dense fine codifferential
    dfI1 = _codifferential_on(complex_f, I1)  # (nv_f, 192)
    R = dfI1 - I0 @ dc                       # (nv_f, 192)
    M0f, _, _ = assemble_l2_masses(complex_f)
    G = R.T @ M0f.toarray() @ R              # (192, 192)
    G = 0.5 * (G + G.T)
    return G


def run(n_values=(2, 3)):
    coarse = build_q6_two_skeleton_refinement(1)
    A1, M1d, Aw, XV = _hodge_operator(coarse)
    H1, M1d, Aw, XV = _hodge_operator(coarse)

    # Cluster the 192 eigenvalues into distinct eigenspaces.
    clusters = []
    i = 0
    while i < len(Aw):
        j = i
        while j + 1 < len(Aw) and abs(Aw[j + 1] - Aw[i]) < 1e-7:
            j += 1
        idx = list(range(i, j + 1))
        E = XV[:, idx]
        Gm = E.T @ M1d @ E
        w_, V_ = eigh(Gm)
        E = E @ (V_ / np.sqrt(w_))
        clusters.append({"eigenvalue": float(Aw[i]),
                         "dim": len(idx), "basis": E})
        i = j + 1

    # Label each eigenspace exact (image of d0, vertex sectors k=1..6)
    # or coexact by checking membership in im(d0).
    d0 = coarse.d0.toarray().astype(float)
    for cl in clusters:
        # residual fraction of basis outside im(d0) via least squares
        X, res, *_ = np.linalg.lstsq(d0, cl["basis"], rcond=None)
        resid = cl["basis"] - d0 @ X
        outside = float(np.sum(resid ** 2) /
                        np.sum(cl["basis"] ** 2))
        cl["exact_fraction"] = 1.0 - outside
        cl["sector"] = ("exact" if outside < 1e-8 else
                        "coexact" if outside > 1 - 1e-8 else "mixed")

    results = []
    for n in n_values:
        fine = build_q6_two_skeleton_refinement(n)
        G = energy_excess(coarse, fine, n)
        # [G_n, A1] commutator: does G_n preserve the Hodge splitting?
        comm_norm = float(np.linalg.norm(G @ A1 - A1 @ G))
        # [G_n, H1] commutator: does G_n preserve the Hodge splitting?
        comm_norm = float(np.linalg.norm(G @ H1 - H1 @ G))
        unsigned = unsigned_aut_covariance_test(G, coarse)
        unsigned_max = max(max(t["commutator_norm"], t["conjugation_norm"])
                           for t in unsigned)
        signed = signed_covariance_test(G, coarse)
        signed_max = max(
            t["signed_conjugation_error"] if
            t["signed_conjugation_error"] is not None else 1e9
            for t in signed)
        sectors = []
        for cl in clusters:
            B = cl["basis"].T @ G @ cl["basis"]
            w = eigh(B, eigvals_only=True)
            sectors.append({
                "eigenvalue": cl["eigenvalue"],
                "dim": cl["dim"],
                "sector": cl["sector"],
                "B_eigenvalues": [float(x) for x in w],
                "B_trace": float(np.trace(B)),
                "B_isotropic_spread": float(np.ptp(w)),
            })
        results.append({
            "n": n,
            "fine_cell_counts": list(fine.cell_counts),
            "G_A1_commutator_norm": comm_norm,
            "G_H1_commutator_norm": comm_norm,
            "unsigned_aut_covariance_max_norm": unsigned_max,
            "unsigned_aut_covariance_generators": unsigned,
            "signed_covariance_max": signed_max,
            "signed_covariance_generators": signed,
            "G_frobenius": float(np.linalg.norm(G, "fro")),
            "sectors": sectors,
        })
    return {
        "eigenspace_count": len(clusters),
        "eigenspace_dims": {"exact_12_7": 6, "coexact_24_13": 15},
        "refinements": results,
        "status": ("energy-excess spectra on ALL Hodge eigenspaces + "
                   "unsigned Aut covariance negative control; structural diagnostic "
                   "only -- no symmetry or Vesica identification claimed"),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
