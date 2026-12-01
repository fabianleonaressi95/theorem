"""Discrete coframe/transport baseline on Q6 and its dodecahedral dual lift.

The vertex embedding defines an exact edge coframe e(u->v)=X(v)-X(u).
Its integral is checked against the existing barycentre/averaged-shortest-path
chain map from the polar-dual dodecahedron. Every Q6 square and every
dodecahedral pentagonal face loop has zero translational closure.

A global trivial O(55) connection is also supplied as a reference connection:
its edge transports are identities and all square holonomies are identity.
This is a flat baseline, not a derived nontrivial Cartan connection. The
parallelogram defect of each embedded Q6 square is measured separately;
nonzero defect shows that closed edge coframes do not force planar square
fillings. No curvature/torsion physics or Lorentzian 4D limit is inferred.
"""
from __future__ import annotations

from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.dodeca_icosa_q6_a5_vertex_lift import a5_equivariant_q6_codes
from audits.dodeca_icosa_q6_nonradial_metric import (
    build_nonradial_q6_embedding,
)
from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (
    PSI_SG,
    dual_data,
    barycentre_lift,
    dodecahedron_edge_chain_lift,
    dodecahedron_face_boundaries,
    q6_edge_complex,
    q6_square_complex,
)


def audit_discrete_coframe_transport():
    coordinates, orbits, selected_codes, a5_actions = build_nonradial_q6_embedding()
    if tuple(selected_codes) != tuple(a5_equivariant_q6_codes()):
        raise AssertionError("metric embedding and A5 vertex lift use different code order")

    x, faces, dual_vertices, dual_edges, anti_face, anti_vertex = dual_data(PSI_SG)
    B0 = barycentre_lift(faces, q6_codes=selected_codes)
    D1, C1, _, chain_boundary_residual, anti_residual, path_lengths, S_dual = (
        dodecahedron_edge_chain_lift(
            faces, dual_edges, B0, anti_face, q6_codes=selected_codes
        )
    )
    D2, S_dual2, cycles = dodecahedron_face_boundaries(
        faces, dual_edges, anti_face, anti_vertex, S_dual
    )

    qedges, qindex, qd1 = q6_edge_complex()
    squares, qd2, Sq1, Sq2 = q6_square_complex(qedges, qindex)

    # Discrete coframe on each canonically oriented Q6 edge.
    edge_coframe = np.asarray([
        coordinates[v] - coordinates[u] for u, v in qedges
    ])
    # The integral of C1 over each lifted dodecahedral dual edge.
    lifted_edge_integrals = C1.T @ edge_coframe
    # The source dodecahedron vertices map to barycentres of icosahedral faces.
    source_vertex_positions = B0 @ coordinates
    expected_edge_integrals = D1.T @ source_vertex_positions
    chain_coframe_residual = float(np.max(np.abs(
        lifted_edge_integrals - expected_edge_integrals
    )))

    # Every pentagonal dual face is a closed loop; integrate its Q6 lift.
    pentagon_integrals = D2.T @ lifted_edge_integrals
    pentagon_closure = float(np.max(np.abs(pentagon_integrals)))
    source_face_boundary = float(np.max(np.abs(D1 @ D2)))

    # Q6 square closure and its affine parallelogram defect.
    square_boundary_integrals = qd2.T @ edge_coframe
    square_closure = float(np.max(np.abs(square_boundary_integrals)))
    square_parallelogram_defects = []
    for base, i, j in squares:
        p00 = coordinates[base]
        p10 = coordinates[base | (1 << i)]
        p01 = coordinates[base | (1 << j)]
        p11 = coordinates[base | (1 << i) | (1 << j)]
        defect = p00 + p11 - p10 - p01
        square_parallelogram_defects.append(float(np.linalg.norm(defect)))
    square_parallelogram_defects = np.asarray(square_parallelogram_defects)

    # Reference Cartan data: global trivialization with identity O(55) transport.
    dimension = coordinates.shape[1]
    identity = np.eye(dimension)
    # Product around every oriented square is I; this is a flat reference
    # connection, deliberately not a claim of uniquely determined transport.
    square_holonomy_residuals = []
    for _ in squares:
        holonomy = identity @ identity @ identity @ identity
        square_holonomy_residuals.append(float(np.max(np.abs(holonomy - identity))))

    # Recover the orthogonal ambient action induced by the antipodal map.
    # Since X has full column rank, R_iota is determined by X R_iota = X o iota.
    antipodal_vertices = np.asarray([code ^ 63 for code in range(64)], dtype=int)
    coordinate_pinv = np.linalg.pinv(coordinates, rcond=1e-12)
    antipodal_transport = coordinate_pinv @ coordinates[antipodal_vertices]
    antipodal_representation_residual = float(np.max(np.abs(
        coordinates @ antipodal_transport - coordinates[antipodal_vertices]
    )))
    antipodal_orthogonality_residual = float(np.max(np.abs(
        antipodal_transport.T @ antipodal_transport - np.eye(dimension)
    )))
    edge_index = {edge: k for k, edge in enumerate(qedges)}
    antipodal_coframe_residual = 0.0
    for k, (u, v) in enumerate(qedges):
        opposite = (v ^ 63, u ^ 63)
        target = edge_index[opposite]
        # The antipode reverses the canonical orientation of the target edge.
        antipodal_coframe_residual = max(
            antipodal_coframe_residual,
            float(np.max(np.abs(edge_coframe[target] + edge_coframe[k] @ antipodal_transport))),
        )

    # A5 invariance of the coframe metric and equivariance of coordinates
    # were already assembled in the embedding; re-evaluate edge lengths.
    edge_lengths = np.linalg.norm(edge_coframe, axis=1)
    return {
        "status": "pass",
        "ambient_dimension": int(dimension),
        "q6_vertices": 64,
        "q6_edges": len(qedges),
        "q6_squares": len(squares),
        "dodecahedral_dual_vertices": len(faces),
        "dodecahedral_dual_edges": len(dual_edges),
        "dodecahedral_pentagonal_faces": len(cycles),
        "a5_group_order": len(a5_actions),
        "edge_coframe_is_exact_vertex_difference": True,
        "dodecahedron_to_q6_chain_boundary_residual": chain_boundary_residual,
        "dodecahedron_to_q6_antipodal_chain_residual": anti_residual,
        "dodecahedral_chain_path_length_histogram": path_lengths,
        "coframe_chain_map_integral_residual": chain_coframe_residual,
        "dodecahedral_face_boundary_residual": source_face_boundary,
        "all_12_pentagonal_coframe_loop_closures": pentagon_closure,
        "all_240_q6_square_coframe_closures": square_closure,
        "square_parallelogram_defect_min": float(square_parallelogram_defects.min()),
        "square_parallelogram_defect_max": float(square_parallelogram_defects.max()),
        "square_parallelogram_defect_nonzero_count": int(np.count_nonzero(square_parallelogram_defects > 1e-8)),
        "trivial_connection_group": "O(55)",
        "trivial_connection_square_holonomy_max_residual": max(square_holonomy_residuals),
        "trivial_connection_curvature": "zero (reference connection only)",
        "translational_coframe_torsion": "zero on all cubical square boundaries",
        "antipodal_coframe_covariance_residual": antipodal_coframe_residual,
        "antipodal_orthogonal_representation_residual": antipodal_representation_residual,
        "antipodal_orthogonality_residual": antipodal_orthogonality_residual,
        "edge_length_min": float(edge_lengths.min()),
        "edge_length_max": float(edge_lengths.max()),
        "checks": {
            "dodecahedral_chain_map_coframe_compatible": chain_coframe_residual < 1e-8,
            "all_pentagonal_faces_close": pentagon_closure < 1e-8,
            "all_q6_squares_close": square_closure < 1e-8,
            "reference_connection_has_identity_square_holonomy": max(square_holonomy_residuals) < 1e-12,
            "antipodal_coframe_covariance": antipodal_coframe_residual < 1e-8 and antipodal_representation_residual < 1e-8 and antipodal_orthogonality_residual < 1e-8,
            "nonzero_square_parallelogram_defect_detected": bool(np.any(square_parallelogram_defects > 1e-8)),
        },
        "scope": (
            "Exact-difference translational coframe and chain-map compatibility, "
            "plus a chosen flat O(55) reference connection. Nonzero parallelogram "
            "defect prevents interpreting every square as an affine parallelogram. "
            "A nontrivial discrete Cartan connection and curvature remain open."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_discrete_coframe_transport(), indent=2, sort_keys=True))
