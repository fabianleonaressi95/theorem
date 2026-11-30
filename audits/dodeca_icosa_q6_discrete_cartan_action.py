"""First-order discrete Cartan--Yang--Mills action on an oriented 2-complex.

The coframe e and O(n) edge transports U are independent variables.
This is a finite-dimensional lattice model, not a continuum theorem.
"""
from __future__ import annotations

import numpy as np
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _oriented_coframe(source, target, coframe, transport):
    """Read a canonical edge coframe in either orientation.

    If only the reverse orientation is stored, e_(source,target) is
    -U_(target,source) e_(target,source), expressed in the source frame.
    """
    if (source, target) in coframe:
        return np.asarray(coframe[(source, target)], dtype=float)
    if (target, source) in coframe:
        return -np.asarray(transport[(target, source)], dtype=float) @ np.asarray(
            coframe[(target, source)], dtype=float
        )
    raise KeyError(f"missing coframe for unoriented edge {{{source}, {target}}}")


def _face_cycles(face):
    """All dihedral re-rootings of a polygonal face."""
    reverse = tuple(reversed(face))
    return [
        cycle[index:] + cycle[:index]
        for cycle in (tuple(face), reverse)
        for index in range(len(face))
    ]


def _face_kinematics(face, coframe, transport, dimension):
    """Return base-frame torsion, based holonomy, and prefix transports."""
    prefix = np.eye(dimension)
    torsion = np.zeros(dimension)
    prefixes = []
    for source, target in zip(face, face[1:] + face[:1]):
        prefixes.append(prefix.copy())
        torsion += prefix.T @ _oriented_coframe(source, target, coframe, transport)
        prefix = np.asarray(transport[(source, target)], dtype=float) @ prefix
    return torsion, prefix, prefixes


def discrete_cartan_action(
    faces,
    coframe,
    reference_coframe,
    transport,
    *,
    kappa_e=1.0,
    kappa_t=1.0,
    kappa_r=1.0,
):
    """Evaluate S[e,U] with independent edge coframes and O(n) transports.

    S = k_e/2 sum_e ||e_e-e0_e||^2
      + k_t/2 sum_f ||T_f(e,U)||^2
      + k_r sum_f (n-tr(H_f(U))).

    Every face is an oriented cyclic vertex tuple. Store one coframe vector per
    unoriented edge, in the chosen canonical orientation. The reverse value
    is derived as e_vu=-U_uv e_uv in the reverse local frame.
    """
    if not faces:
        raise ValueError("at least one oriented face is required")
    dimension = int(np.asarray(next(iter(coframe.values()))).size)
    anchor = 0.5 * kappa_e * sum(
        float(np.dot(np.asarray(coframe[key]) - np.asarray(reference_coframe[key]),
                     np.asarray(coframe[key]) - np.asarray(reference_coframe[key])))
        for key in coframe
    )
    torsion_term = 0.0
    curvature_term = 0.0
    face_records = []
    for face in faces:
        cycles = _face_cycles(tuple(face))
        torsion_squared = []
        cycle_holonomies = []
        for cycle in cycles:
            torsion, holonomy, _ = _face_kinematics(
                cycle, coframe, transport, dimension
            )
            torsion_squared.append(float(np.dot(torsion, torsion)))
            cycle_holonomies.append(holonomy)
        mean_torsion_squared = float(np.mean(torsion_squared))
        holonomy = cycle_holonomies[0]
        torsion_term += 0.5 * kappa_t * mean_torsion_squared
        curvature_term += kappa_r * (dimension - float(np.trace(holonomy)))
        face_records.append({
            "torsion_norm": float(np.sqrt(mean_torsion_squared)),
            "holonomy_trace": float(np.trace(holonomy)),
            "holonomy_orthogonality_residual": float(
                max(np.max(np.abs(h.T @ h - np.eye(dimension))) for h in cycle_holonomies)
            ),
        })
    return {
        "total": float(anchor + torsion_term + curvature_term),
        "coframe_anchor": float(anchor),
        "torsion": float(torsion_term),
        "curvature": float(curvature_term),
        "faces": face_records,
    }


def coframe_gradient(faces, coframe, reference_coframe, transport, *, kappa_e=1.0, kappa_t=1.0):
    """Exact Euclidean gradient dS/de for the action above."""
    gradient = {
        key: kappa_e * (np.asarray(value, dtype=float) -
                        np.asarray(reference_coframe[key], dtype=float))
        for key, value in coframe.items()
    }
    dimension = int(np.asarray(next(iter(coframe.values()))).size)
    for face in faces:
        cycles = _face_cycles(tuple(face))
        weight = kappa_t / len(cycles)
        for cycle in cycles:
            torsion, _, prefixes = _face_kinematics(cycle, coframe, transport, dimension)
            for (source, target), prefix in zip(
                zip(cycle, cycle[1:] + cycle[:1]), prefixes
            ):
                key = (source, target)
                if key in coframe:
                    gradient[key] += weight * (prefix @ torsion)
                else:
                    reverse = (target, source)
                    reverse_transport = np.asarray(transport[reverse], dtype=float)
                    gradient[reverse] -= weight * (reverse_transport.T @ prefix @ torsion)
    return gradient


def connection_directional_derivative(
    faces, coframe, reference_coframe, transport, edge, generator, *,
    epsilon=1e-6, kappa_e=1.0, kappa_t=1.0, kappa_r=1.0,
):
    """Central finite-difference variation along U_e -> exp(eps X) U_e.

    The reverse edge is updated by transpose, preserving U_ve=U_ev.T.
    X must be a skew generator supported on one coordinate 2-plane.
    """
    generator = np.asarray(generator, dtype=float)
    if not np.allclose(generator.T, -generator, atol=1e-12, rtol=0.0):
        raise ValueError("generator must be skew-symmetric")
    nz = np.argwhere(np.abs(generator) > 1e-12)
    if len(nz) != 2 or not np.isclose(np.linalg.norm(generator), np.sqrt(2.0)):
        raise ValueError("generator must be a unit coordinate-plane rotation generator")
    u, v = edge
    c, s = np.cos(epsilon), np.sin(epsilon)
    rotation = np.eye(generator.shape[0]) + s * generator + (1.0 - c) * (generator @ generator)

    def shifted(sign):
        updated = dict(transport)
        candidate = rotation if sign > 0 else rotation.T
        updated[(u, v)] = candidate @ np.asarray(transport[(u, v)])
        updated[(v, u)] = updated[(u, v)].T
        return discrete_cartan_action(
            faces, coframe, reference_coframe, updated,
            kappa_e=kappa_e, kappa_t=kappa_t, kappa_r=kappa_r
        )["total"]

    return float((shifted(+1) - shifted(-1)) / (2.0 * epsilon))


def audit_q6_discrete_cartan_action():
    """Instantiate the independent action on all Q6 edges and square faces."""
    from audits.dodeca_icosa_q6_nonradial_metric import build_nonradial_q6_embedding
    from audits.dodeca_icosa_q6_grassmann_connection import (
        _lexicographic_procrustes_completion, _symmetric_inverse_sqrt,
    )
    from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (
        q6_edge_complex, q6_square_complex,
    )

    coordinates, _, _, a5_actions = build_nonradial_q6_embedding()
    edges, edge_index, _ = q6_edge_complex()
    squares, _, _, _ = q6_square_complex(edges, edge_index)
    frames = np.empty((64, coordinates.shape[1], 6), dtype=float)
    for vertex in range(64):
        incident = np.column_stack([
            coordinates[vertex ^ (1 << axis)] - coordinates[vertex]
            for axis in range(6)
        ])
        frames[vertex] = incident @ _symmetric_inverse_sqrt(incident.T @ incident)

    coframe = {}
    transport = {}
    for first, second in edges:
        u, v = (first, second) if first < second else (second, first)
        coframe[(u, v)] = frames[u].T @ (coordinates[v] - coordinates[u])
        uv, record = _lexicographic_procrustes_completion(frames[v].T @ frames[u])
        if not record["secondary_unique"]:
            raise AssertionError("Q6 action requires a unique selected edge transport")
        transport[(u, v)] = uv
        transport[(v, u)] = uv.T

    faces = []
    for base, axis_i, axis_j in squares:
        faces.append((
            base,
            base | (1 << axis_i),
            base | (1 << axis_i) | (1 << axis_j),
            base | (1 << axis_j),
        ))
    result = discrete_cartan_action(
        faces, coframe, coframe, transport,
        kappa_e=1.0, kappa_t=1.0, kappa_r=1.0,
    )
    face_lookup = {frozenset(face): i for i, face in enumerate(faces)}
    torsion_covariance_residual = 0.0
    holonomy_covariance_residual = 0.0
    transport_covariance_residual = 0.0
    coframe_covariance_residual = 0.0
    for qmap, _ in a5_actions:
        permutation = []
        for axis in range(6):
            image_axis_code = int(qmap[1 << axis]) ^ int(qmap[0])
            permutation.append(image_axis_code.bit_length() - 1)
        p = np.zeros((6, 6), dtype=float)
        for axis, image_axis in enumerate(permutation):
            p[image_axis, axis] = 1.0
        for (u, v), edge_value in coframe.items():
            gu, gv = int(qmap[u]), int(qmap[v])
            transport_covariance_residual = max(
                transport_covariance_residual,
                float(np.max(np.abs(
                    transport[(gu, gv)] - p @ transport[(u, v)] @ p.T
                ))),
            )
            mapped_coframe = _oriented_coframe(gu, gv, coframe, transport)
            coframe_covariance_residual = max(
                coframe_covariance_residual,
                float(np.max(np.abs(mapped_coframe - p @ edge_value))),
            )
        for index, face in enumerate(faces):
            image = frozenset(int(qmap[vertex]) for vertex in face)
            target = face_lookup[image]
            left = result["faces"][index]
            right = result["faces"][target]
            torsion_covariance_residual = max(
                torsion_covariance_residual,
                abs(left["torsion_norm"] - right["torsion_norm"]),
            )
            holonomy_covariance_residual = max(
                holonomy_covariance_residual,
                abs(left["holonomy_trace"] - right["holonomy_trace"]),
            )
    orthogonality_residual = max(
        row["holonomy_orthogonality_residual"] for row in result["faces"]
    )
    return {
        "q6_vertices": 64,
        "q6_edges": len(edges),
        "q6_square_faces": len(faces),
        "action": {key: result[key] for key in ("total", "coframe_anchor", "torsion", "curvature")},
        "maximum_face_holonomy_orthogonality_residual": orthogonality_residual,
        "a5_face_torsion_norm_covariance_residual": torsion_covariance_residual,
        "a5_face_holonomy_trace_covariance_residual": holonomy_covariance_residual,
        "a5_edge_transport_covariance_residual": transport_covariance_residual,
        "a5_edge_coframe_covariance_residual": coframe_covariance_residual,
        "a5_group_order": len(a5_actions),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_discrete_cartan_action(), indent=2, sort_keys=True))
