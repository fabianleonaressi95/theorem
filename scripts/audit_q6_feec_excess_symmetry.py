"""Finite-dimensional diagnostic for the Q6 FEEC excess and cube symmetries.

The signed coordinate-permutation/reflection generators act on oriented edge
cochains. Their compressions to the six-dimensional coarse low spectral space
are measured together with leakage outside that space, mass invariance,
equivariance of the pulled-back excess Gramian, and an algebraic commutant
dimension.

A compressed commutant is representation-theoretically meaningful only when
the selected subspace is invariant under every generator and the compressed
actions form an orthogonal representation. In the current numerical audit,
the full six-space has large measured leakage; therefore its compressed
commutant dimension is reported only as an algebraic diagnostic. No
irreducibility, inequivalence, Schur-lemma scalarity, or symmetry-forced
triplet conclusion is certified by this script.
"""Audit symmetry and subspace leakage for the Q6 FEEC excess diagnostic.

Signed coordinate-permutation/reflection generators act on oriented edge
cochains. Their compressions to the six-dimensional coarse low eigenspace are
not assumed to form a representation: the audit measures metric invariance,
leakage outside the six-space, compressed orthogonality, and excess
equivariance separately. A compressed commutant is only an algebraic
diagnostic unless the representation hypotheses are verified.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix

from scripts.audit_q6_feec_eigenspace_transport import _hodge1_eigensystem
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_pullback_hodge_energy import _hodge_parts


def _cube_generators(complex_):
    """Signed permutation matrices for adjacent swaps and coordinate flips."""
    n = complex_.n
    vertex_set = set(complex_.vertices)
    edge_index = {e: i for i, e in enumerate(complex_.edges)}
    generators = []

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

    for name, transform in maps:
        rows, cols, data = [], [], []
        for col, (a, b) in enumerate(complex_.edges):
            aa, bb = transform(a), transform(b)
            if aa not in vertex_set or bb not in vertex_set:
                raise AssertionError("cube generator left the vertex set")
            key = (aa, bb) if aa < bb else (bb, aa)
            row = edge_index[key]
            sign = 1.0 if (aa, bb) == key else -1.0
            rows.append(row); cols.append(col); data.append(sign)
        S = csr_matrix((data, (rows, cols)),
                       shape=(len(complex_.edges), len(complex_.edges))).toarray()
        generators.append((name, S))
    return generators


def _commutant_dimension(representations, tol=1e-8):
    """Dimension of {C: C D_g = D_g C for every generator}."""
    d = representations[0].shape[0]
    eye = np.eye(d)
    constraints = []
    for D in representations:
        constraints.append(np.kron(eye, D) - np.kron(D.T, eye))
    stacked = np.vstack(constraints)
    singular = np.linalg.svd(stacked, compute_uv=False)
    threshold = tol * max(float(singular[0]), 1.0)
    rank = int(np.count_nonzero(singular > threshold))
    return d * d - rank, [float(x) for x in singular]


def excess_symmetry_audit(n_values=(2, 3, 4), coarse_k=6, cluster_size=3):
    coarse, M1c, coarse_values, X, _ = _hodge1_eigensystem(1, coarse_k)
    Mc = assemble_l2_masses(coarse)
    delta_c, _, _ = _hodge_parts(coarse, Mc)

    generators = _cube_generators(coarse)
    restricted = []
    generator_rows = []
    for name, S in generators:
        D = np.asarray(X.T @ (M1c @ (S @ X)), dtype=float)
        restricted.append(D)
        residual = S @ X - X @ D
        residual_mass = float(np.trace(residual.T @ (M1c @ residual)))
        transformed_mass = float(np.trace((S @ X).T @ (M1c @ (S @ X))))
        full_leakage = np.sqrt(max(residual_mass, 0.0)) / max(np.sqrt(max(transformed_mass, 0.0)), 1e-30)
        triplet_leakage = []
        for start in range(0, coarse_k, cluster_size):
            stop = min(start + cluster_size, coarse_k)
            residual_block = S @ X[:, start:stop] - X @ D[:, start:stop]
            block_mass = float(np.trace(residual_block.T @ (M1c @ residual_block)))
            source_mass = float(np.trace((S @ X[:, start:stop]).T @ (M1c @ (S @ X[:, start:stop]))))
            triplet_leakage.append(float(np.sqrt(max(block_mass, 0.0)) / max(np.sqrt(max(source_mass, 0.0)), 1e-30)))
        generator_rows.append({
            "generator": name,
            "edge_action_orthogonality_defect": float(
                np.linalg.norm(S.T @ S - np.eye(S.shape[0]))
            ),
            "mass_invariance_defect_relative": float(
                np.linalg.norm((csr_matrix(S).T @ M1c @ csr_matrix(S) - M1c).toarray())
                / max(np.linalg.norm(M1c.toarray()), 1e-30)
            ),
            "compressed_action_orthogonality_defect": float(
                np.linalg.norm(D.T @ D - np.eye(coarse_k))
            ),
            "full_subspace_leakage_relative": float(full_leakage),
            "triplet_subspace_leakage_relative": triplet_leakage,
            "cluster_mixing_inside_compressed_space": float(
                np.linalg.norm(D[:cluster_size, cluster_size:])
                + np.linalg.norm(D[cluster_size:, :cluster_size])
            ),
        })
    compressed_commutant_dim, commutant_singular = _commutant_dimension(restricted)
    representation_invariant = all(
        item["mass_invariance_defect_relative"] < 1e-10
        and item["full_subspace_leakage_relative"] < 1e-10
        and item["compressed_action_orthogonality_defect"] < 1e-10
        for item in generator_rows
    )

    rows = []
    for n in n_values:
        coarse_n, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        if coarse_n.cell_counts != coarse.cell_counts:
            raise RuntimeError("coarse complex mismatch")
        M0f, M1f, M2f = assemble_l2_masses(fine)
        I0 = P0.astype(float) / (n * n)
        I1 = P1.astype(float) / (n * n)
        delta_f, _, _ = _hodge_parts(fine, (M0f, M1f, M2f))
        R = (delta_f @ I1 - I0 @ delta_c).tocsr()
        G = (R.T @ M0f @ R).toarray()
        B = np.asarray(X.T @ G @ X, dtype=float)
        B = (B + B.T) * 0.5

        equivariance = []
        for D in restricted:
            equivariance.append(float(
                np.linalg.norm(D.T @ B @ D - B) / max(np.linalg.norm(B), 1e-30)
            ))
        blocks = []
        for start in range(0, coarse_k, cluster_size):
            stop = min(start + cluster_size, coarse_k)
            block = B[start:stop, start:stop]
            scalar = np.trace(block) / max(stop - start, 1)
            blocks.append({
                "cluster": [start, stop],
                "excess_eigenvalues": [float(x) for x in np.linalg.eigvalsh(block)],
                "scalar_block_defect_relative": float(
                    np.linalg.norm(block - scalar * np.eye(stop-start))
                    / max(np.linalg.norm(block), 1e-30)
                ),
                "mean_excess_eigenvalue": float(scalar),
            })
        cross = B[:cluster_size, cluster_size:]
        rows.append({
            "n": int(n),
            "max_generator_equivariance_defect": max(equivariance, default=0.0),
            "generator_equivariance_defects": equivariance,
            "inter_cluster_coupling_relative": float(
                np.linalg.norm(cross) / max(np.linalg.norm(B), 1e-30)
            ),
            "triplet_blocks": blocks,
        })

    return {
        "group": "hyperoctahedral automorphism group B6=(Z2)^6 semidirect S6",
        "generators": "five adjacent coordinate swaps and six coordinate reflections",
        "coarse_subspace_invariant_under_all_generators": representation_invariant,
        "restricted_representation_commutant_dimension": (compressed_commutant_dim if representation_invariant else None),
        "compressed_matrices_commutant_dimension_not_a_representation_claim": compressed_commutant_dim,
        "commutant_singular_values": commutant_singular,
        "coarse_eigenvalues": [float(x) for x in coarse_values],
        "generator_checks": generator_rows,
        "rows": rows,
        "interpretation": (
            "A Schur-lemma interpretation is permitted only if the assembled "
            "M1 metric is invariant, the full six-dimensional coarse space "
            "is invariant under every generator (including leakage outside "
            "the six-space), the compressed actions are orthogonal, and the "
            "excess is equivariant. Otherwise the compressed commutant is "
            "reported only as an algebraic diagnostic, not as a group "
            "representation commutant."
        ),
        "status": "finite-dimensional symmetry diagnostic; invariance conditions are measured rather than assumed; no continuum convergence claim",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(excess_symmetry_audit(), indent=2))
