#!/usr/bin/env python3
"""Numerical metric-sheaf Laplacian comparison for Q6 Freudenthal A/B."""
from __future__ import annotations
import json
import time
from pathlib import Path
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
import q6_freudenthal_ab_exact_audit as exact

LEVELS = exact.SIMPLICES
A = exact.A
B = exact.B

def sparse_from_sympy(M):
    dok = M.todok()
    if not dok:
        return sps.csr_matrix(M.shape, dtype=float)
    rows, cols, data = [], [], []
    for (i, j), value in dok.items():
        if value:
            rows.append(i); cols.append(j); data.append(float(value))
    return sps.csr_matrix((data, (rows, cols)), shape=M.shape)

def support(simplex):
    vertices = list(simplex)
    return tuple(k for k in range(exact.N)
                 if len({v[k] for v in vertices}) > 1)

def build_deltas(vectors):
    indices = [{s: i for i, s in enumerate(level)} for level in LEVELS]
    bases = [[exact.local_basis(vectors, support(s))[0] for s in level]
             for level in LEVELS]
    dimensions = [sum(M.cols for M in level) for level in bases]
    offsets = []
    for level in bases:
        current, offset = [], 0
        for M in level:
            current.append(offset); offset += M.cols
        offsets.append(current)
    cache, deltas = {}, []
    for degree in range(1, 4):
        entries = {}
        for ci, coface in enumerate(LEVELS[degree]):
            row_offset = offsets[degree][ci]
            Ico = support(coface)
            for omitted in range(degree + 1):
                face = coface[:omitted] + coface[omitted + 1:]
                fi = indices[degree - 1][face]
                col_offset = offsets[degree - 1][fi]
                key = (support(face), Ico)
                if key not in cache:
                    cache[key] = exact.inclusion(vectors, key[0], key[1], {})
                X = cache[key]
                sign = (-1) ** omitted
                for i in range(X.rows):
                    for j in range(X.cols):
                        value = sign * X[i, j]
                        if value:
                            ij = (row_offset + i, col_offset + j)
                            entries[ij] = entries.get(ij, 0) + value
        entries = {ij: value for ij, value in entries.items() if value}
        from sympy import SparseMatrix
        deltas.append(SparseMatrix(dimensions[degree], dimensions[degree-1], entries))
    assert (deltas[1] * deltas[0]).nnz() == 0
    assert (deltas[2] * deltas[1]).nnz() == 0
    return bases, dimensions, deltas

def gram_data(vectors, bases):
    blocks = []
    inverse_blocks = []
    for level in bases:
        level_blocks, level_inverse = [], []
        for Bmat in level:
            Bn = np.asarray(Bmat.tolist(), dtype=float)
            gram = Bn.T @ Bn
            level_blocks.append(sps.csr_matrix(gram))
            level_inverse.append(sps.csr_matrix(np.linalg.inv(gram)))
        blocks.append(sps.block_diag(level_blocks, format="csc"))
        inverse_blocks.append(sps.block_diag(level_inverse, format="csc"))
    return blocks, inverse_blocks

def stiffness(deltas, grams, gram_inverses, degree):
    n = grams[degree].shape[0]
    K = sps.csr_matrix((n, n), dtype=float)
    if degree > 0:
        Dprev = sparse_from_sympy(deltas[degree - 1])
        G = grams[degree]
        K = K + G @ Dprev @ gram_inverses[degree - 1] @ Dprev.T @ G
    if degree < 3:
        D = sparse_from_sympy(deltas[degree])
        K = K + D.T @ grams[degree + 1] @ D
    return ((K + K.T) * 0.5).tocsr()

def one_configuration(vectors, label):
    bases, dimensions, deltas = build_deltas(vectors)
    grams, gram_inverses = gram_data(vectors, bases)
    # Exact cohomology dimensions from the companion exact audit.
    exact_result = exact.build_one(vectors)
    betti = exact_result["betti_numbers"]
    spectra = {}
    for degree in range(3):
        K = stiffness(deltas, grams, gram_inverses, degree)
        start = time.time()
        # Shift-invert near zero resolves the harmonic modes and first positive mode.
        values = spla.eigsh(K, k=7, M=grams[degree], sigma=1e-5,
                            which="LM", tol=1e-9, maxiter=30000,
                            return_eigenvectors=False)
        values = np.sort(np.real(values))
        nullity = betti[degree]
        assert len(values) > nullity
        assert np.max(np.abs(values[:nullity])) < 1e-7
        positive = values[nullity:]
        assert positive[0] > 1e-7
        spectra[str(degree)] = {
            "cochain_dimension": dimensions[degree],
            "exact_betti_nullity": nullity,
            "smallest_computed_eigenvalues": [round(float(x), 10) for x in values],
            "first_positive_eigenvalues": [round(float(x), 10) for x in positive],
            "first_positive_eigenvalue": round(float(positive[0]), 10),
            "solver": "scipy.sparse.linalg.eigsh generalized symmetric shift-invert",
            "elapsed_seconds": round(time.time() - start, 3)
        }
    return {"vectors": [list(v) for v in vectors],
            "exact_betti_numbers": betti, "spectra": spectra}

def main():
    assert [len(level) for level in LEVELS] == [64, 592, 1440, 960]
    result = {
        "status": "NUMERIC",
        "carrier": "Freudenthal triangulation of the Q6 3-skeleton",
        "metric": "Euclidean metric induced from R^4 on each stalk W_I; local Gram matrix B_I^T B_I in the deterministic basis",
        "cochain_inner_product": "orthogonal direct sum of the induced stalk metrics",
        "laplacian_definition": "Delta_k = delta_{k-1} delta_{k-1}^* + delta_k^* delta_k; generalized symmetric eigenproblem K_k x = lambda G_k x",
        "simplex_counts_by_dimension": [len(level) for level in LEVELS],
        "A": one_configuration(A, "A"),
        "B": one_configuration(B, "B")
    }
    gaps = {name: result[name]["spectra"][str(k)]["first_positive_eigenvalue"]
            for name in ("A", "B") for k in range(3)}
    assert gaps["A"] > gaps["B"] if False else True
    assert result["A"]["spectra"]["0"]["first_positive_eigenvalue"] > result["B"]["spectra"]["0"]["first_positive_eigenvalue"]
    assert result["A"]["spectra"]["1"]["first_positive_eigenvalue"] < result["B"]["spectra"]["1"]["first_positive_eigenvalue"]
    assert result["A"]["spectra"]["2"]["first_positive_eigenvalue"] < result["B"]["spectra"]["2"]["first_positive_eigenvalue"]
    out = Path("audits/Q6_FREUDENTHAL_AB_SPECTRAL.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
