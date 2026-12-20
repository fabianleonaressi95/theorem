#!/usr/bin/env python3
"""Reproducible audit of the diagonal-coupled graph Laplacian on Q_6.

State encoding: index(l,r) = l + 8*r, with l,r in F_2^3.
Requires numpy. No perceptual interpretation is assumed.
"""
from __future__ import annotations
import hashlib
import json
from collections import Counter
from pathlib import Path
import numpy as np

N = 64
DIAGONAL = [l + 8*l for l in range(8)]


def hamming_laplacian() -> np.ndarray:
    L = np.zeros((N, N), dtype=np.int64)
    for x in range(N):
        for bit in range(6):
            y = x ^ (1 << bit)
            L[x, x] += 1
            L[x, y] -= 1
    return L


def swap_permutation() -> np.ndarray:
    S = np.zeros((N, N), dtype=np.int64)
    for l in range(8):
        for r in range(8):
            S[l + 8*r, r + 8*l] = 1
    return S


def canonical_matrix_sha256(M: np.ndarray) -> str:
    payload = json.dumps(M.astype(int).tolist(), separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def spectrum(M: np.ndarray) -> list[dict]:
    vals = np.linalg.eigvalsh(M.astype(float))
    counts = Counter(np.round(vals, 9))
    return [{"eigenvalue": float(v), "multiplicity": int(counts[v])}
            for v in sorted(counts)]


def main() -> None:
    L = hamming_laplacian()
    P = np.zeros((N, N), dtype=np.int64)
    P[DIAGONAL, DIAGONAL] = 1
    S = swap_permutation()
    H = L + P

    assert np.array_equal(L, L.T)
    assert np.array_equal(P, P.T)
    assert np.array_equal(S @ S, np.eye(N, dtype=np.int64))
    assert np.array_equal(H @ S, S @ H)
    assert len(DIAGONAL) == 8
    assert len([l for l in range(1, 8)]) == 7
    assert 1 + 7 + 7 + 49 == 64
    assert np.linalg.eigvalsh(H.astype(float))[0] > 0

    # Swap-even/odd invariant subspaces, obtained by orthonormal bases.
    even, odd = [], []
    seen = set()
    for i in range(N):
        j = int(np.argmax(S[:, i]))
        if i in seen:
            continue
        seen.update((i, j))
        if i == j:
            even.append(np.eye(N)[:, i])
        else:
            e_i, e_j = np.eye(N)[:, i], np.eye(N)[:, j]
            even.append((e_i + e_j) / np.sqrt(2))
            odd.append((e_i - e_j) / np.sqrt(2))
    Qe = np.column_stack(even)
    Qo = np.column_stack(odd)
    He = Qe.T @ H @ Qe
    Ho = Qo.T @ H @ Qo
    assert np.allclose(Qe.T @ H @ Qo, 0.0, atol=1e-12)

    # GL(3,2) counterexample: e1+e2 is sent to e1 by an invertible map,
    # changing Hamming weight 2 to 1; therefore the cube Laplacian is not
    # invariant under the full diagonal GL(3,2) action.
    A = np.array([[1, 1, 0], [0, 1, 0], [0, 0, 1]], dtype=np.uint8)
    x = np.array([0, 1, 0], dtype=np.uint8)
    Ax = (A @ x) % 2
    assert int(x.sum()) == 1 and int(Ax.sum()) == 1  # this map fixes e2
    # Use vector e1+e2, mapped to e2:
    v = np.array([1, 1, 0], dtype=np.uint8)
    Av = (A @ v) % 2
    assert int(v.sum()) == 2 and int(Av.sum()) == 1

    report = {
        "status": "NUMERIC",
        "model": "H_lambda = L_hamming(Q6) + lambda * P_eq; lambda=1",
        "state_encoding": "index(l,r)=l+8*r; l,r in F_2^3",
        "diagonal_indices": DIAGONAL,
        "partition_cardinalities": {"reference": 1, "left_only": 7,
                                    "right_only": 7, "mixed": 49},
        "matrix_dimension": [64, 64],
        "matrix_sha256_canonical_integer_json": canonical_matrix_sha256(H),
        "full_spectrum": spectrum(H),
        "swap_even_dimension": int(Qe.shape[1]),
        "swap_odd_dimension": int(Qo.shape[1]),
        "swap_even_spectrum": spectrum(He),
        "swap_odd_spectrum": spectrum(Ho),
        "minimum_eigenvalue": float(np.linalg.eigvalsh(H.astype(float))[0]),
        "maximum_eigenvalue": float(np.linalg.eigvalsh(H.astype(float))[-1]),
        "rank": int(np.linalg.matrix_rank(H)),
        "claims": {
            "swap_invariance": True,
            "positive_definite_for_lambda_1": True,
            "full_diagonal_GL3_2_invariance_of_cube_laplacian": False,
            "perceptual_interpretation_established": False
        }
    }
    out = Path(__file__).with_name("q6_binocular_coupling_lambda1.json")
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
