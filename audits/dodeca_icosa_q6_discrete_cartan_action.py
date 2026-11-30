"""First-order discrete Cartan--Yang--Mills action on an oriented 2-complex.

The coframe e and O(n) edge transports U are independent variables.
This is a finite-dimensional lattice model, not a continuum theorem.
"""
from __future__ import annotations

import numpy as np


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
        torsion, holonomy, prefixes = _face_kinematics(
            tuple(face), coframe, transport, dimension
        )
        t2 = float(np.dot(torsion, torsion))
        torsion_term += 0.5 * kappa_t * t2
        curvature_term += kappa_r * (dimension - float(np.trace(holonomy)))
        face_records.append({
            "torsion_norm": float(np.sqrt(t2)),
            "holonomy_trace": float(np.trace(holonomy)),
            "holonomy_orthogonality_residual": float(
                np.max(np.abs(holonomy.T @ holonomy - np.eye(dimension)))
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
        torsion, _, prefixes = _face_kinematics(tuple(face), coframe, transport, dimension)
        for (source, target), prefix in zip(
            zip(face, face[1:] + face[:1]), prefixes
        ):
            key = (source, target)
            if key in coframe:
                gradient[key] += kappa_t * (prefix @ torsion)
            else:
                reverse = (target, source)
                reverse_transport = np.asarray(transport[reverse], dtype=float)
                gradient[reverse] -= kappa_t * (reverse_transport.T @ prefix @ torsion)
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
