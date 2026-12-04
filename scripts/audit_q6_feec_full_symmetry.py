"""Full-complex B6 symmetry audit for the intrinsic Q6 FEEC Hodge operator.

The earlier six-mode compression showed large leakage outside the selected
coarse spectral window. This audit checks the prerequisite symmetry on the
entire degree-0/1/2 cochain complex before interpreting any compressed
commutant: signed actions, chain-map identities, all three mass matrices,
and the assembled generalized Hodge-1 stiffness.

The low-six-space leakage is retained as a diagnostic only. No Schur-lemma
claim is made unless that subspace is independently shown to be invariant.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.linalg import splu

from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_eigenspace_transport import _hodge1_eigensystem


def _generators(n: int):
    maps = []
    for i in range(5):
        def swap(v, i=i):
            w = list(v)
            w[i], w[i + 1] = w[i + 1], w[i]
            return tuple(w)
        maps.append((f"swap_{i}_{i+1}", swap))
    for i in range(6):
        def flip(v, i=i):
            w = list(v)
            w[i] = n - w[i]
            return tuple(w)
        maps.append((f"flip_{i}", flip))
    return maps


def _cyclic_equal(a, b):
    return any(tuple(a[k:] + a[:k]) == tuple(b) for k in range(len(a)))


def _actions(complex_, transform):
    """Return signed permutation actions on vertices, oriented edges, faces."""
    vertices = complex_.vertices
    edges = complex_.edges
    faces = complex_.faces
    vi = {v: i for i, v in enumerate(vertices)}
    ei = {e: i for i, e in enumerate(edges)}
    fi = {tuple(sorted(face)): i for i, face in enumerate(faces)}

    r0, c0, d0 = [], [], []
    for col, v in enumerate(vertices):
        r0.append(vi[transform(v)]); c0.append(col); d0.append(1)
    T0 = csr_matrix((d0, (r0, c0)), shape=(len(vertices), len(vertices)))

    r1, c1, d1 = [], [], []
    for col, (a, b) in enumerate(edges):
        aa, bb = transform(a), transform(b)
        key = (aa, bb) if aa < bb else (bb, aa)
        r1.append(ei[key]); c1.append(col)
        d1.append(1 if (aa, bb) == key else -1)
    T1 = csr_matrix((d1, (r1, c1)), shape=(len(edges), len(edges)))

    r2, c2, d2 = [], [], []
    for col, face in enumerate(faces):
        mapped = tuple(transform(v) for v in face)
        target = fi[tuple(sorted(mapped))]
        target_face = faces[target]
        if _cyclic_equal(list(mapped), list(target_face)):
            sign = 1
        elif _cyclic_equal(list(mapped), list(reversed(target_face))):
            sign = -1
        else:
            raise AssertionError("mapped square boundary is not the target face orientation")
        r2.append(target); c2.append(col); d2.append(sign)
    T2 = csr_matrix((d2, (r2, c2)), shape=(len(faces), len(faces)))
    return T0, T1, T2


def _relative_sparse_defect(A, B):
    D = (A - B).tocsr()
    numerator = np.linalg.norm(D.data)
    denominator = max(np.linalg.norm(A.data), np.linalg.norm(B.data), 1e-30)
    return float(numerator / denominator)


def _hodge1_stiffness(complex_, masses):
    M0, M1, M2 = masses
    d0, d1 = complex_.d0.astype(float), complex_.d1.astype(float)
    solved = splu(M0.tocsc()).solve((d0.T @ M1).toarray())
    A = M1 @ d0 @ csr_matrix(solved) + d1.T @ M2 @ d1
    return ((A + A.T) * 0.5).tocsr()


def full_hypercube_symmetry_audit(n=1, low_k=6):
    complex_ = build_q6_two_skeleton_refinement(n)
    masses = assemble_l2_masses(complex_)
    M0, M1, M2 = masses
    A = _hodge1_stiffness(complex_, masses)
    rows = []

    for name, transform in _generators(complex_.n):
        T0, T1, T2 = _actions(complex_, transform)
        chain0 = _relative_sparse_defect(T1 @ complex_.d0, complex_.d0 @ T0)
        chain1 = _relative_sparse_defect(T2 @ complex_.d1, complex_.d1 @ T1)
        mass0 = _relative_sparse_defect(T0.T @ M0 @ T0, M0)
        mass1 = _relative_sparse_defect(T1.T @ M1 @ T1, M1)
        mass2 = _relative_sparse_defect(T2.T @ M2 @ T2, M2)
        stiffness = _relative_sparse_defect(T1.T @ A @ T1, A)
        rows.append({
            "generator": name,
            "vertex_action_orthogonality_defect": float(np.linalg.norm((T0.T @ T0 - csr_matrix(np.eye(T0.shape[0]))).data)),
            "edge_action_orthogonality_defect": float(np.linalg.norm((T1.T @ T1 - csr_matrix(np.eye(T1.shape[0]))).data)),
            "face_action_orthogonality_defect": float(np.linalg.norm((T2.T @ T2 - csr_matrix(np.eye(T2.shape[0]))).data)),
            "d0_chain_map_relative_defect": chain0,
            "d1_chain_map_relative_defect": chain1,
            "M0_invariance_relative_defect": mass0,
            "M1_invariance_relative_defect": mass1,
            "M2_invariance_relative_defect": mass2,
            "Hodge1_stiffness_equivariance_relative_defect": stiffness,
        })

    # The low-six eigenspace is checked only after full-complex invariance.
    # This metric leakage is a diagnostic; it is not used to define a group
    # representation if it is appreciable.
    _, M1e, values, X, residuals = _hodge1_eigensystem(n, low_k)
    # Do not assume the eigensolver returned an exactly M1-orthonormal basis.
    # Build the metric projector using the measured Gram matrix, and audit
    # commutators plus transformed generalized-eigenvector residuals directly.
    # Use the actual M1 Gram matrix in the metric projector. The previous
    # diagnostic implicitly assumed X.T M1 X = I without measuring it.
    G = np.asarray(X.T @ (M1e @ X), dtype=float)
    G = 0.5 * (G + G.T)
    gram_defect = float(np.linalg.norm(G - np.eye(low_k)))
    leakage = []
    for name, transform in _generators(complex_.n):
        _, T1, _ = _actions(complex_, transform)
        TX = T1 @ X
        cross = np.asarray(X.T @ (M1e @ TX), dtype=float)
        D = np.linalg.solve(G, cross)
        R = TX - X @ D
        numerator = np.sqrt(max(float(np.trace(R.T @ (M1e @ R))), 0.0))
        denominator = max(np.sqrt(max(float(np.trace(TX.T @ (M1e @ TX))), 0.0)), 1e-30)
        comm_A = _relative_sparse_defect(A @ T1, T1 @ A)
        comm_M = _relative_sparse_defect(M1 @ T1, T1 @ M1)
        transformed_residuals = []
        for j, value in enumerate(values):
            y = TX[:, j]
            Ay = A @ y
            My = M1e @ y
            transformed_residuals.append(float(
                np.linalg.norm(Ay - value * My)
                / max(np.linalg.norm(Ay) + abs(value) * np.linalg.norm(My), 1e-30)
            ))
        leakage.append({
            "generator": name,
            "compressed_action_orthogonality_defect": float(np.linalg.norm(D.T @ G @ D - G)),
            "low_spectral_subspace_leakage_relative": float(numerator / denominator),
            "Hodge1_stiffness_commutator_relative_defect": comm_A,
            "M1_commutator_relative_defect": comm_M,
            "max_transformed_eigenvector_relative_residual": max(transformed_residuals, default=0.0),
        })

    keys = [
        "vertex_action_orthogonality_defect",
        "edge_action_orthogonality_defect",
        "face_action_orthogonality_defect",
        "d0_chain_map_relative_defect",
        "d1_chain_map_relative_defect",
        "M0_invariance_relative_defect",
        "M1_invariance_relative_defect",
        "M2_invariance_relative_defect",
        "Hodge1_stiffness_equivariance_relative_defect",
    ]
    maxima = {key: max(row[key] for row in rows) for key in keys}
    full_complex_invariant = all(value < 1e-10 for value in maxima.values())
    low_space_invariant = max(
        row["low_spectral_subspace_leakage_relative"] for row in leakage
    ) < 1e-10
    return {
        "group": "B6 = (Z2)^6 semidirect S6",
        "refinement_n": int(n),
        "cell_counts": list(complex_.cell_counts),
        "low_spectrum": [float(x) for x in values],
        "max_generalized_eigen_residual": float(max(residuals, default=0.0)),
        "eigenvector_M1_gram_defect_from_identity": gram_defect,
        "generator_checks": rows,
        "max_full_complex_defects": maxima,
        "full_complex_symmetry_verified": bool(full_complex_invariant),
        "low_spectral_subspace_invariant": bool(low_space_invariant),
        "low_spectral_subspace_checks": leakage,
        "interpretation": (
            "The B6 action is a valid symmetry of the FEEC Hodge problem only "
            "when the chain-map, all mass-invariance, and stiffness-equivariance "
            "checks pass. A compressed six-mode commutant has no representation-"
            "theoretic force if the selected spectral subspace leaks."
        ),
        "status": "finite-dimensional structural symmetry audit; no continuum convergence claim",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(full_hypercube_symmetry_audit(), indent=2))
