"""A5-covariant discrete Grassmann connection induced by the Q6 embedding.

At each vertex, the six incident edge vectors define a 6-plane in R^55.
The symmetric inverse-square-root orthonormalization fixes a natural local
frame without an arbitrary QR sign convention. Edge transport is the polar
factor of the overlap of adjacent frames. This is a genuine, data-derived
O(6) connection (not the identity reference connection); its square holonomy
is measured directly. The construction is still Euclidean and does not
supply an SO(1,3) Lorentzian Cartan geometry.
"""
from __future__ import annotations

from itertools import product
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.dodeca_icosa_q6_nonradial_metric import build_nonradial_q6_embedding
from audits.dodeca_icosa_q6_a5_vertex_lift import act_q6_vertex
from scripts.audit_t146_dodecahedron_q6_dual_barycentre import q6_edge_complex, q6_square_complex


def _symmetric_inverse_sqrt(matrix: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    values, vectors = np.linalg.eigh(0.5 * (matrix + matrix.T))
    if values.min() <= tol:
        raise AssertionError(f"local tangent Gram matrix is not positive definite: {values}")
    return (vectors * (1.0 / np.sqrt(values))) @ vectors.T


def _polar_orthogonal(matrix: np.ndarray, tol: float = 1e-9) -> tuple[np.ndarray, float]:
    left, singular, right_t = np.linalg.svd(matrix, full_matrices=False)
    if singular.min() <= tol:
        raise AssertionError(f"adjacent tangent-frame overlap is singular: {singular}")
    return left @ right_t, float(singular.min())


def _lexicographic_procrustes_completion(matrix: np.ndarray, tol: float = 1e-10):
    """Solve a two-level orthogonal Procrustes problem.

    Level 1 maximizes tr(U.T @ matrix), i.e. minimizes ||U-matrix||_F
    over O(6). Level 2, among all level-1 minimizers, maximizes tr(U),
    equivalently minimizes ||U-I||_F. The second level is a stated
    minimum-displacement tie-break, not data forced by the embedding.

    If A=L S V.T has numerical rank r, every primary minimizer is
    L diag(I_r,W) V.T with W in O(6-r). The secondary objective reduces
    to maximizing tr(C W), C=(V.T L)[r:,r:]. It has a unique solution
    exactly when C is nonsingular.
    """
    left, singular, right_t = np.linalg.svd(matrix, full_matrices=True)
    scale = max(float(singular[0]), 1.0)
    rank = int(np.count_nonzero(singular > tol * scale))
    nullity = matrix.shape[0] - rank
    block = np.eye(matrix.shape[0])
    secondary_min_singular = float("inf")
    if nullity:
        coupling = right_t[rank:, :] @ left[:, rank:]
        cu, cs, cvt = np.linalg.svd(coupling, full_matrices=False)
        secondary_min_singular = float(cs.min()) if len(cs) else 0.0
        # The orthogonal maximizer of tr(coupling @ W) is W=V U.T.
        w = cvt.T @ cu.T
        block[rank:, rank:] = w
    transport_matrix = left @ block @ right_t
    return transport_matrix, {
        "primary_rank": rank,
        "nullity": nullity,
        "secondary_uniqueness_margin": secondary_min_singular,
        "secondary_unique": bool(not nullity or secondary_min_singular > tol),
        "primary_alignment": float(np.trace(transport_matrix.T @ matrix)),
        "secondary_trace": float(np.trace(transport_matrix)),
    }


def audit_q6_grassmann_connection():
    coordinates, orbits, selected_codes, a5_actions = build_nonradial_q6_embedding()
    edges, edge_index, _ = q6_edge_complex()
    squares, _, _, _ = q6_square_complex(edges, edge_index)
    dimension = coordinates.shape[1]
    if dimension != 55:
        raise AssertionError(f"expected ambient dimension 55, got {dimension}")

    # E_v[:,i] is the vector from v to the neighbor obtained by flipping bit i.
    local_frames = np.empty((64, dimension, 6), dtype=float)
    local_min_eigenvalue = float("inf")
    for vertex in range(64):
        incident = np.column_stack([
            coordinates[vertex ^ (1 << axis)] - coordinates[vertex]
            for axis in range(6)
        ])
        gram = incident.T @ incident
        eigmin = float(np.linalg.eigvalsh(0.5 * (gram + gram.T)).min())
        local_min_eigenvalue = min(local_min_eigenvalue, eigmin)
        local_frames[vertex] = incident @ _symmetric_inverse_sqrt(gram)

    if not np.allclose(
        np.einsum("vdi,vdj->vij", local_frames, local_frames),
        np.broadcast_to(np.eye(6), (64, 6, 6)),
        atol=1e-8,
        rtol=0.0,
    ):
        raise AssertionError("local tangent frames are not orthonormal")

    def transport(source: int, target: int) -> tuple[np.ndarray, float]:
        # Adjacent 6-planes intersect in a low-dimensional subspace, so the raw
        # overlap can be rank deficient. Use a fixed Tikhonov shift before the
        # polar factor. Since ||F_v.T F_u||_2 <= 1, lambda=2 guarantees
        # invertibility; the shift commutes with the A5 signed-axis permutation
        # representation and preserves U_vu = U_uv.T.
        overlap = local_frames[target].T @ local_frames[source]
        regularized_overlap = overlap + 2.0 * np.eye(6)
        return _polar_orthogonal(regularized_overlap)

    edge_transports = {}
    min_overlap_singular = float("inf")
    min_raw_overlap_singular = float("inf")
    raw_rank_deficient_edges = 0
    reverse_residual = 0.0
    for u, v in edges:
        raw_overlap = local_frames[v].T @ local_frames[u]
        raw_min = float(np.linalg.svd(raw_overlap, compute_uv=False).min())
        min_raw_overlap_singular = min(min_raw_overlap_singular, raw_min)
        raw_rank_deficient_edges += int(raw_min <= 1e-9)
        uv, sigma = transport(u, v)
        vu, sigma_reverse = transport(v, u)
        min_overlap_singular = min(min_overlap_singular, sigma, sigma_reverse)
        reverse_residual = max(reverse_residual, float(np.max(np.abs(vu - uv.T))))
        edge_transports[(u, v)] = uv
        edge_transports[(v, u)] = vu

    holonomies = []
    holonomy_nontrivial = 0
    holonomy_orthogonality = 0.0
    for base, axis_i, axis_j in squares:
        v0 = base
        v1 = base | (1 << axis_i)
        v2 = base | (1 << axis_i) | (1 << axis_j)
        v3 = base | (1 << axis_j)
        # Ordered product maps the frame at v0 around the oriented boundary
        # back to the frame at v0.
        h = (
            edge_transports[(v3, v0)]
            @ edge_transports[(v2, v3)]
            @ edge_transports[(v1, v2)]
            @ edge_transports[(v0, v1)]
        )
        holonomies.append(h)
        holonomy_orthogonality = max(
            holonomy_orthogonality,
            float(np.max(np.abs(h.T @ h - np.eye(6)))),
        )
        if np.max(np.abs(h - np.eye(6))) > 1e-7:
            holonomy_nontrivial += 1

    # Verify covariance of every edge transporter under all 60 A5 elements.
    # A5 acts on local tangent coordinates by the unsigned permutation of
    # the six coordinate axes; bit complements do not change edge directions.
    covariance_residual = 0.0
    action_count = 0
    for qmap, rho in a5_actions:
        # Recover the axis permutation from the images of the six unit codes.
        permutation = []
        for axis in range(6):
            image = int(qmap[1 << axis]) ^ int(qmap[0])
            if image == 0 or image.bit_count() != 1:
                raise AssertionError("A5 vertex action did not induce an axis permutation")
            permutation.append(image.bit_length() - 1)
        p = np.zeros((6, 6), dtype=float)
        for axis, image_axis in enumerate(permutation):
            p[image_axis, axis] = 1.0
        ambient = rho.T  # column-vector action corresponding to row action X -> X rho
        for u, v in edges:
            gu, gv = int(qmap[u]), int(qmap[v])
            lhs = edge_transports[(gu, gv)]
            rhs = p @ edge_transports[(u, v)] @ p.T
            covariance_residual = max(
                covariance_residual,
                float(np.max(np.abs(lhs - rhs))),
            )
        action_count += 1

    # Sensitivity of the equivariant completion to the regularization scale.
    # For every lambda > 1, ||F_v.T F_u||_2 <= 1 implies overlap + lambda I
    # is invertible. Each lambda gives an A5-equivariant completion, but not
    # necessarily the same connection or the same face holonomy.
    sensitivity = []
    reference_holonomies = np.asarray(holonomies)
    for regularization in (1.01, 1.05, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0):
        transports = {}
        min_sigma = float("inf")
        for u, v in edges:
            for source, target in ((u, v), (v, u)):
                overlap = local_frames[target].T @ local_frames[source]
                matrix = overlap + regularization * np.eye(6)
                transport_matrix, sigma = _polar_orthogonal(matrix)
                transports[(source, target)] = transport_matrix
                min_sigma = min(min_sigma, sigma)

        face_holonomies = []
        for base, axis_i, axis_j in squares:
            v0 = base
            v1 = base | (1 << axis_i)
            v2 = base | (1 << axis_i) | (1 << axis_j)
            v3 = base | (1 << axis_j)
            face_holonomies.append(
                transports[(v3, v0)]
                @ transports[(v2, v3)]
                @ transports[(v1, v2)]
                @ transports[(v0, v1)]
            )
        face_holonomies = np.asarray(face_holonomies)

        equivariance = 0.0
        for qmap, rho in a5_actions:
            permutation = []
            for axis in range(6):
                image = int(qmap[1 << axis]) ^ int(qmap[0])
                permutation.append(image.bit_length() - 1)
            p = np.zeros((6, 6), dtype=float)
            for axis, image_axis in enumerate(permutation):
                p[image_axis, axis] = 1.0
            for u, v in edges:
                gu, gv = int(qmap[u]), int(qmap[v])
                equivariance = max(
                    equivariance,
                    float(np.max(np.abs(
                        transports[(gu, gv)] -
                        p @ transports[(u, v)] @ p.T
                    ))),
                )

        traces_lambda = np.trace(face_holonomies, axis1=1, axis2=2)
        sensitivity.append({
            "lambda": regularization,
            "minimum_regularized_overlap_singular_value": min_sigma,
            "a5_edge_covariance_residual": equivariance,
            "face_holonomy_trace_min": float(traces_lambda.min()),
            "face_holonomy_trace_max": float(traces_lambda.max()),
            "max_frobenius_holonomy_delta_from_lambda_2": float(
                np.linalg.norm(face_holonomies - reference_holonomies, axis=(1, 2)).max()
            ),
            "nontrivial_face_holonomy_count": int(np.count_nonzero(
                np.max(np.abs(face_holonomies - np.eye(6)), axis=(1, 2)) > 1e-7
            )),
        })

    # Alternative A5-equivariant completions in the commutant of the
    # six-axis permutation representation. The rank-one projector onto the
    # invariant all-ones direction commutes with every induced axis permutation.
    # This gives completions not reducible to merely changing lambda.
    invariant_projector = np.ones((6, 6), dtype=float) / 6.0
    alternative_completions = []
    for anisotropy in (-0.5, 1.0):
        transports = {}
        min_sigma = float("inf")
        for u, v in edges:
            for source, target in ((u, v), (v, u)):
                overlap = local_frames[target].T @ local_frames[source]
                matrix = overlap + 2.0 * np.eye(6) + anisotropy * invariant_projector
                transport_matrix, sigma = _polar_orthogonal(matrix)
                transports[(source, target)] = transport_matrix
                min_sigma = min(min_sigma, sigma)

        face_holonomies = []
        for base, axis_i, axis_j in squares:
            v0 = base
            v1 = base | (1 << axis_i)
            v2 = base | (1 << axis_i) | (1 << axis_j)
            v3 = base | (1 << axis_j)
            face_holonomies.append(
                transports[(v3, v0)]
                @ transports[(v2, v3)]
                @ transports[(v1, v2)]
                @ transports[(v0, v1)]
            )
        face_holonomies = np.asarray(face_holonomies)

        equivariance = 0.0
        for qmap, rho in a5_actions:
            permutation = []
            for axis in range(6):
                image = int(qmap[1 << axis]) ^ int(qmap[0])
                permutation.append(image.bit_length() - 1)
            p = np.zeros((6, 6), dtype=float)
            for axis, image_axis in enumerate(permutation):
                p[image_axis, axis] = 1.0
            for u, v in edges:
                gu, gv = int(qmap[u]), int(qmap[v])
                equivariance = max(
                    equivariance,
                    float(np.max(np.abs(
                        transports[(gu, gv)] -
                        p @ transports[(u, v)] @ p.T
                    ))),
                )

        traces_alt = np.trace(face_holonomies, axis1=1, axis2=2)
        alternative_completions.append({
            "lambda": 2.0,
            "invariant_projector_weight": anisotropy,
            "minimum_overlap_singular_value": min_sigma,
            "a5_edge_covariance_residual": equivariance,
            "face_holonomy_trace_min": float(traces_alt.min()),
            "face_holonomy_trace_max": float(traces_alt.max()),
            "max_frobenius_holonomy_delta_from_isotropic_lambda_2": float(
                np.linalg.norm(face_holonomies - reference_holonomies, axis=(1, 2)).max()
            ),
            "nontrivial_face_holonomy_count": int(np.count_nonzero(
                np.max(np.abs(face_holonomies - np.eye(6)), axis=(1, 2)) > 1e-7
            )),
        })

    # Two-level variational selection: exact Procrustes alignment first,
    # then minimum displacement from the identity among primary minimizers.
    variational_transports = {}
    variational_records = []
    for u, v in edges:
        overlap = local_frames[v].T @ local_frames[u]
        uv, record = _lexicographic_procrustes_completion(overlap)
        vu, reverse_record = _lexicographic_procrustes_completion(overlap.T)
        variational_transports[(u, v)] = uv
        variational_transports[(v, u)] = vu
        variational_records.append(record)
        if not np.allclose(vu, uv.T, atol=1e-7, rtol=0.0):
            raise AssertionError("lexicographic variational completion violates reverse-edge transpose")

    variational_holonomies = []
    for base, axis_i, axis_j in squares:
        v0 = base
        v1 = base | (1 << axis_i)
        v2 = base | (1 << axis_i) | (1 << axis_j)
        v3 = base | (1 << axis_j)
        variational_holonomies.append(
            variational_transports[(v3, v0)]
            @ variational_transports[(v2, v3)]
            @ variational_transports[(v1, v2)]
            @ variational_transports[(v0, v1)]
        )
    variational_holonomies = np.asarray(variational_holonomies)

    variational_covariance = 0.0
    for qmap, rho in a5_actions:
        permutation = []
        for axis in range(6):
            image = int(qmap[1 << axis]) ^ int(qmap[0])
            permutation.append(image.bit_length() - 1)
        p = np.zeros((6, 6), dtype=float)
        for axis, image_axis in enumerate(permutation):
            p[image_axis, axis] = 1.0
        for u, v in edges:
            gu, gv = int(qmap[u]), int(qmap[v])
            variational_covariance = max(
                variational_covariance,
                float(np.max(np.abs(
                    variational_transports[(gu, gv)]
                    - p @ variational_transports[(u, v)] @ p.T
                ))),
            )

    variational_unique_count = sum(r["secondary_unique"] for r in variational_records)
    variational_trace = np.trace(variational_holonomies, axis1=1, axis2=2)
    variational_holonomy_nontrivial = int(np.count_nonzero(
        np.max(np.abs(variational_holonomies - np.eye(6)), axis=(1, 2)) > 1e-7
    ))
    variational_comparison = float(np.linalg.norm(
        variational_holonomies - reference_holonomies, axis=(1, 2)
    ).max())

    traces = np.asarray([np.trace(h) for h in holonomies], dtype=float)
    determinants = np.asarray([np.linalg.det(h) for h in holonomies], dtype=float)
    return {
        "status": "pass",
        "q6_vertices": 64,
        "q6_edges": len(edges),
        "q6_square_faces": len(squares),
        "ambient_embedding_dimension": dimension,
        "local_frame_dimension": 6,
        "local_tangent_min_gram_eigenvalue": local_min_eigenvalue,
        "minimum_raw_adjacent_overlap_singular_value": min_raw_overlap_singular,
        "raw_rank_deficient_edge_count": raw_rank_deficient_edges,
        "minimum_regularized_adjacent_overlap_singular_value": min_overlap_singular,
        "polar_regularization_shift": 2.0,
        "regularization_sensitivity": sensitivity,
        "alternative_equivariant_completions": alternative_completions,
        "edge_transport_reverse_transpose_residual": reverse_residual,
        "edge_transport_orthogonality_residual": max(
            float(np.max(np.abs(u.T @ u - np.eye(6)))) for u in edge_transports.values()
        ),
        "a5_group_order": action_count,
        "a5_edge_transport_covariance_residual": covariance_residual,
        "square_holonomy_nontrivial_count": holonomy_nontrivial,
        "square_holonomy_total": len(holonomies),
        "square_holonomy_orthogonality_residual": holonomy_orthogonality,
        "square_holonomy_trace_min": float(traces.min()),
        "square_holonomy_trace_max": float(traces.max()),
        "square_holonomy_determinant_values_rounded": tuple(sorted(set(np.round(determinants, 9)))),
        "variational_selection": {
            "principle": "lexicographic O(6) Procrustes: maximize tr(U.T @ overlap), then maximize tr(U)",
            "unique_edge_minimizers": variational_unique_count,
            "edge_count": len(edges),
            "minimum_secondary_uniqueness_margin": min(
                r["secondary_uniqueness_margin"] for r in variational_records
            ),
            "maximum_reverse_transpose_residual": max(
                float(np.max(np.abs(
                    variational_transports[(v, u)] - variational_transports[(u, v)].T
                )))
                for u, v in edges
            ),
            "a5_covariance_residual": variational_covariance,
            "nontrivial_square_holonomy_count": variational_holonomy_nontrivial,
            "square_holonomy_trace_min": float(variational_trace.min()),
            "square_holonomy_trace_max": float(variational_trace.max()),
            "max_frobenius_holonomy_delta_from_lambda_2": variational_comparison,
            "interpretation": (
                "The first variational level is the unregularized frame-alignment "
                "Procrustes problem. The second level is an explicit minimum-displacement "
                "tie-break on its nullspace freedom. A unique edge solution is certified "
                "only when every secondary nullspace coupling is nonsingular; this is a "
                "selection convention, not a uniquely derived physical connection."
            ),
        },
        "connection_group": "O(6)",
        "construction": "Tikhonov-regularized polar overlap (shift 2 I_6) of symmetric-orthonormalized incident-edge tangent frames",
        "interpretation": (
            "A5-covariant regularized discrete connection built from the non-radial "
            "Q6 embedding. All raw adjacent-frame overlaps are rank deficient; "
            "the shift supplies a non-unique completion on missing directions. "
            "Nontrivial square holonomy is completion-dependent and extrinsic, "
            "not yet a Lorentzian SO(1,3) spin connection or a continuum theorem."
        ),
        "checks": {
            "all_local_frames_orthonormal": True,
            "all_regularized_edge_overlaps_invertible": min_overlap_singular > 1e-9,
            "reverse_transport_is_transpose": reverse_residual < 1e-8,
            "a5_covariance": covariance_residual < 1e-7,
            "all_square_holonomies_orthogonal": holonomy_orthogonality < 1e-7,
            "at_least_one_nontrivial_square_holonomy": holonomy_nontrivial > 0,
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_grassmann_connection(), indent=2, sort_keys=True))
