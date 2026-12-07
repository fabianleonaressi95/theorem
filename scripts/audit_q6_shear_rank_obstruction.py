"""Algebraic gate for mapping six Q6 modes to 3D trace-free shear.

A symmetric 3x3 tensor has six independent components; its trace-free
subspace has dimension five. This module makes the rank obstruction explicit.

Crucially, the map from the six FEEC modes to Sym(3) is NOT inferred here.
The caller must supply a geometrically justified 6x6 coordinate map Q.
The script then tests whether the scalar/trace kernel aligns with a proposed
one-dimensional direction and whether the two FEEC triplets survive as
meaningful sectors after trace removal.

No physical identification is certified by this algebraic audit alone.
"""
from __future__ import annotations

import numpy as np


def symmetric_tensor_basis() -> tuple[np.ndarray, ...]:
    """Frobenius-orthonormal basis of Sym(3), ordered xx, yy, zz, xy, xz, yz."""
    E = []
    for i in range(3):
        A = np.zeros((3, 3))
        A[i, i] = 1.0
        E.append(A)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        A = np.zeros((3, 3))
        A[i, j] = A[j, i] = 1.0 / np.sqrt(2.0)
        E.append(A)
    return tuple(E)


def trace_free_projector() -> np.ndarray:
    """Orthogonal projector in Sym(3) coordinates onto Sym_0(3)."""
    t = np.array([1.0, 1.0, 1.0, 0.0, 0.0, 0.0]) / np.sqrt(3.0)
    return np.eye(6) - np.outer(t, t)


def audit_six_to_shear(
    Q: np.ndarray,
    triplet_split: int = 3,
    proposed_kernel: np.ndarray | None = None,
    tol: float = 1e-10,
) -> dict:
    """Audit a supplied map from six FEEC coordinates to Sym(3) coordinates.

    Q convention: y = Q @ x, where x are FEEC mode coefficients and y are
    Frobenius-orthonormal Sym(3) coordinates. The trace-free map is P_tf @ Q.

    proposed_kernel, if supplied, is a six-vector in FEEC coordinates.
    """
    Q = np.asarray(Q, dtype=float)
    if Q.shape != (6, 6):
        raise ValueError("Q must be a 6x6 map from FEEC coordinates to Sym(3)")
    if triplet_split != 3:
        raise ValueError("the current audit expects a 3+3 FEEC split")
    if not np.all(np.isfinite(Q)):
        raise ValueError("Q contains non-finite entries")

    P = trace_free_projector()
    A = P @ Q
    singular = np.linalg.svd(A, compute_uv=False)
    rank = int(np.linalg.matrix_rank(A, tol=tol))
    _, _, vh = np.linalg.svd(A)
    kernel = vh[-1, :]
    kernel /= np.linalg.norm(kernel)

    # Invariance of each proposed triplet under the trace-free projection:
    # report how much of each triplet is sent into the trace direction.
    trace_covector = np.array(
        [1.0, 1.0, 1.0, 0.0, 0.0, 0.0]
    ) / np.sqrt(3.0)
    trace_row = trace_covector @ Q
    eA = np.eye(6)[:, :3]
    eB = np.eye(6)[:, 3:]
    leakage_A = float(np.linalg.norm(trace_row @ eA))
    leakage_B = float(np.linalg.norm(trace_row @ eB))

    result = {
        "input_map_shape": list(Q.shape),
        "Q_orthogonality_defect": float(np.linalg.norm(Q.T @ Q - np.eye(6))),
        "trace_free_projector_rank": int(np.linalg.matrix_rank(P, tol=tol)),
        "trace_free_map_rank": rank,
        "trace_free_map_singular_values": [float(x) for x in singular],
        "kernel_unit_vector_in_FEEC_coordinates": [float(x) for x in kernel],
        "triplet_A_trace_leakage": leakage_A,
        "triplet_B_trace_leakage": leakage_B,
        "kernel_alignment_with_triplet_A": float(np.linalg.norm(kernel[:3])),
        "kernel_alignment_with_triplet_B": float(np.linalg.norm(kernel[3:])),
        "status": (
            "rank-five trace-free map; candidate kernel identified"
            if rank == 5 else
            "unexpected rank; inspect supplied geometric map"
        ),
        "interpretation": (
            "The map Q must be derived independently from the geometric "
            "embedding or tensorial reconstruction. A numerical choice of Q "
            "that forces a desired kernel is not evidence for the physical "
            "identification."
        ),
    }

    if proposed_kernel is not None:
        k = np.asarray(proposed_kernel, dtype=float).reshape(-1)
        if k.shape != (6,) or np.linalg.norm(k) <= tol:
            raise ValueError("proposed_kernel must be a nonzero six-vector")
        k /= np.linalg.norm(k)
        result["proposed_kernel_alignment"] = float(abs(kernel @ k))
        result["proposed_kernel_residual"] = float(
            np.sqrt(max(0.0, 1.0 - (kernel @ k) ** 2))
        )
    return result


def self_test() -> dict:
    """Verify the canonical Sym(3)->Sym_0(3) rank/kernel algebra only."""
    P = trace_free_projector()
    t = np.array([1.0, 1.0, 1.0, 0.0, 0.0, 0.0]) / np.sqrt(3.0)
    assert np.linalg.norm(P @ P - P) < 1e-12
    assert np.linalg.norm(P.T - P) < 1e-12
    assert np.linalg.norm(P @ t) < 1e-12
    assert np.linalg.matrix_rank(P, tol=1e-12) == 5
    return {
        "projector_idempotence_defect": float(np.linalg.norm(P @ P - P)),
        "projector_symmetry_defect": float(np.linalg.norm(P.T - P)),
        "trace_direction_annihilation": float(np.linalg.norm(P @ t)),
        "rank": int(np.linalg.matrix_rank(P, tol=1e-12)),
        "status": "PASS: canonical linear-algebra identities only",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(self_test(), indent=2))
