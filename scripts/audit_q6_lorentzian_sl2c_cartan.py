#!/usr/bin/env python3
"""Lorentzian SL(2,C) Cartan links on the branched Q6 4-complex.

The 4D coframe comes from T163. The spatial SU(2) edge lift comes from T146,
with the T129 bit-relabel mask. A boost is fixed by the internal-time tilt of
each projected Q6 edge. This is an explicit finite lattice ansatz, not a
smooth Lorentzian manifold or a derived gravitational action.
"""
from __future__ import annotations

from itertools import combinations, permutations, product
import math
import numpy as np

try:
    from scripts.audit_q6_ivm_psu_spinor import (
        q6_vectors, q6_edges, shortest_spin_lift, spinor_matrix
    )
except ModuleNotFoundError:
    from audit_q6_ivm_psu_spinor import (
        q6_vectors, q6_edges, shortest_spin_lift, spinor_matrix
    )

ETA = np.diag([1.0, -1.0, -1.0, -1.0])
I2 = np.eye(2, dtype=complex)
I4 = np.eye(4)
SIGMA = (
    np.asarray([[0, 1], [1, 0]], dtype=complex),
    np.asarray([[0, -1j], [1j, 0]], dtype=complex),
    np.asarray([[1, 0], [0, -1]], dtype=complex),
)
MASK = 53
KAPPA_BOOST = 1.0



def q6_lorentzian_cut_project_frame():
    """NumPy-only reproduction of T163's selected 4x6 Lorentzian frame."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    phi_star = (1.0 - math.sqrt(5.0)) / 2.0
    def A(p):
        return np.asarray([
            [0.0, 0.0, 1.0, -1.0, p, p],
            [1.0, -1.0, p, p, 0.0, 0.0],
            [p, p, 0.0, 0.0, 1.0, -1.0],
        ], dtype=float)
    physical = A(phi) / math.sqrt(2.0 * (2.0 + phi))
    internal = A(phi_star) / math.sqrt(2.0 * (2.0 + phi_star))
    coeff = np.asarray([1.0, 1.0, 2.0])
    time_row = coeff @ internal / np.linalg.norm(coeff)
    frame = np.vstack((time_row, physical))
    minors = [abs(float(np.linalg.det(frame[:, axes])))
              for axes in combinations(range(6), 4)]
    if np.linalg.norm(frame @ frame.T - np.eye(4)) > 1e-10:
        raise AssertionError("T163 Lorentzian frame is not row-orthonormal")
    if min(minors) <= 1e-10:
        raise AssertionError("T163 selected time row has a degenerate 4x4 minor")
    return frame, min(minors)


def boost_spin(n: np.ndarray, rapidity: float) -> np.ndarray:
    n = np.asarray(n, dtype=float)
    n = n / np.linalg.norm(n)
    sigma_n = sum(n[i] * SIGMA[i] for i in range(3))
    return math.cosh(rapidity / 2.0) * I2 + math.sinh(rapidity / 2.0) * sigma_n


def lorentz_vector_representation(A: np.ndarray) -> np.ndarray:
    """Return Lambda(A) from X -> A X A^dagger in Hermitian Pauli coordinates."""
    basis = (I2, *SIGMA)
    out = np.zeros((4, 4), dtype=float)
    for mu, B in enumerate(basis):
        Y = A @ B @ A.conj().T
        for nu, S in enumerate(basis):
            out[nu, mu] = float(np.real(np.trace(S @ Y) / 2.0))
    return out


def q6_square_faces():
    faces = []
    for i, j in combinations(range(6), 2):
        for base in range(64):
            if (base >> i) & 1 or (base >> j) & 1:
                continue
            vi = base ^ (1 << i)
            vij = vi ^ (1 << j)
            vj = base ^ (1 << j)
            faces.append((base, vi, vij, vj))
    return tuple(faces)


def q6_three_cubes():
    cubes = []
    for axes in combinations(range(6), 3):
        fixed = tuple(i for i in range(6) if i not in axes)
        for bits in product((0, 1), repeat=3):
            base = sum(bit << axis for axis, bit in zip(fixed, bits))
            cubes.append((base, tuple(axes)))
    return tuple(cubes)


def path_transport(links, start: int, axes):
    current = int(start)
    total = I4.copy()
    for axis in axes:
        nxt = current ^ (1 << axis)
        total = links[(current, nxt)] @ total
        current = nxt
    return total, current


def face_holonomy(links, base: int, i: int, j: int):
    vi = base ^ (1 << i)
    vj = base ^ (1 << j)
    vij = vi ^ (1 << j)
    path_ij = links[(vi, vij)] @ links[(base, vi)]
    path_ji = links[(vj, vij)] @ links[(base, vj)]
    return np.linalg.inv(path_ji) @ path_ij


def cube_bianchi(links, base: int, axes):
    a, b, c = axes
    perms = [
        (a, b, c), (b, a, c), (b, c, a),
        (c, b, a), (c, a, b), (a, c, b), (a, b, c),
    ]
    total = I4.copy()
    for p, q in zip(perms[:-1], perms[1:]):
        swap = next(k for k in range(2) if p[k] != q[k])
        prefix = p[:swap]
        i, j = p[swap], p[swap + 1]
        face_base = int(base)
        for axis in prefix:
            face_base ^= 1 << axis
        H_face = face_holonomy(links, face_base, i, j)
        P, _ = path_transport(links, base, prefix)
        H_at_base = np.linalg.inv(P) @ H_face @ P
        total = H_at_base @ total
    return total


def build_lorentzian_links():
    frame, min_minor = q6_lorentzian_cut_project_frame()
    bits, golden_points = q6_vectors()
    coordinates = (bits.astype(float) - 0.5) @ frame.T

    spatial_columns = frame[1:, :]
    spatial_norms = np.linalg.norm(spatial_columns, axis=0)
    if np.min(spatial_norms) <= 1e-12:
        raise ValueError("a Q6 axis has zero spatial projection")
    axis_directions = spatial_columns / spatial_norms[None, :]
    rapidities = KAPPA_BOOST * np.arctanh(frame[0, :] / spatial_norms)

    spin_links = {}
    links = {}
    coframes = {}
    for g, h, axis in q6_edges():
        # The T129 physical projection uses the fixed bit-relabel mask 53.
        q = shortest_spin_lift(golden_points[g ^ MASK], golden_points[h ^ MASK])
        U = spinor_matrix(q)
        B = boost_spin(axis_directions[:, axis], float(rapidities[axis]))
        A = B @ U
        L = lorentz_vector_representation(A)
        spin_links[(g, h)] = A
        spin_links[(h, g)] = np.linalg.inv(A)
        links[(g, h)] = L
        links[(h, g)] = np.linalg.inv(L)
        delta = coordinates[h] - coordinates[g]
        coframes[(g, h)] = delta
        coframes[(h, g)] = -delta

    return {
        "frame": frame,
        "min_minor": float(min_minor),
        "coordinates": coordinates,
        "axis_directions": axis_directions,
        "rapidities": rapidities,
        "spin_links": spin_links,
        "links": links,
        "coframes": coframes,
    }


def face_observables(data, links=None, coframes=None):
    links = data["links"] if links is None else links
    coframes = data["coframes"] if coframes is None else coframes
    curvature, torsion, spin_holonomy_residual = [], [], []
    for base, vi, vij, vj in q6_square_faces():
        loop = (base, vi, vij, vj, base)
        P = I4.copy()
        tau = np.zeros(4)
        Hspin = np.eye(2, dtype=complex)
        for u, v in zip(loop[:-1], loop[1:]):
            tau += np.linalg.inv(P) @ coframes[(u, v)]
            P = links[(u, v)] @ P
        for u, v in zip(loop[:-1], loop[1:]):
            Hspin = data["spin_links"][(u, v)] @ Hspin
        curvature.append(float(np.linalg.norm(P - I4)))
        torsion.append(float(np.linalg.norm(tau)))
        spin_holonomy_residual.append(
            float(np.linalg.norm(lorentz_vector_representation(Hspin) - P))
        )
    return np.asarray(curvature), np.asarray(torsion), np.asarray(spin_holonomy_residual)


def random_sl2c_gauges(seed=20261128):
    rng = np.random.default_rng(seed)
    gauges = []
    for _ in range(64):
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        U = q[0] * I2 - 1j * sum(q[i + 1] * SIGMA[i] for i in range(3))
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        chi = float(rng.normal(scale=0.12))
        gauges.append(boost_spin(n, chi) @ U)
    return gauges


def gauge_covariance_audit(data):
    gauges = random_sl2c_gauges()
    gauge_L = [lorentz_vector_representation(S) for S in gauges]
    links_g, coframes_g = {}, {}
    for (g, h), A in data["spin_links"].items():
        Ag = gauges[h] @ A @ np.linalg.inv(gauges[g])
        links_g[(g, h)] = lorentz_vector_representation(Ag)
        coframes_g[(g, h)] = gauge_L[g] @ data["coframes"][(g, h)]

    curvature_residuals, torsion_residuals = [], []
    for base, vi, vij, vj in q6_square_faces():
        loop = (base, vi, vij, vj, base)
        P0, Pg = I4.copy(), I4.copy()
        t0, tg = np.zeros(4), np.zeros(4)
        for u, v in zip(loop[:-1], loop[1:]):
            t0 += np.linalg.inv(P0) @ data["coframes"][(u, v)]
            P0 = data["links"][(u, v)] @ P0
            tg += np.linalg.inv(Pg) @ coframes_g[(u, v)]
            Pg = links_g[(u, v)] @ Pg
        expected_H = gauge_L[base] @ P0 @ np.linalg.inv(gauge_L[base])
        expected_T = gauge_L[base] @ t0
        curvature_residuals.append(float(np.linalg.norm(Pg - expected_H)))
        torsion_residuals.append(float(np.linalg.norm(tg - expected_T)))

    bianchi_residuals = []
    for base, axes in q6_three_cubes():
        bianchi_residuals.append(float(np.linalg.norm(cube_bianchi(links_g, base, axes) - I4)))
    return {
        "face_holonomy_gauge_covariance_max": max(curvature_residuals),
        "face_torsion_gauge_covariance_max": max(torsion_residuals),
        "gauged_cube_bianchi_max": max(bianchi_residuals),
    }


def audit():
    data = build_lorentzian_links()
    links = data["links"]
    spin_links = data["spin_links"]
    eta = ETA
    sl_det = [abs(np.linalg.det(A) - 1.0) for A in spin_links.values()]
    lor_metric = [np.linalg.norm(L.T @ eta @ L - eta) for L in links.values()]
    lor_det = [abs(np.linalg.det(L) - 1.0) for L in links.values()]
    time_orientation = [L[0, 0] for L in links.values()]
    reverse_residual = [
        np.linalg.norm(spin_links[(h, g)] @ spin_links[(g, h)] - np.eye(2))
        for g, h, _ in q6_edges()
    ]

    edge_minkowski_norms = np.asarray([
        (data["coordinates"][h] - data["coordinates"][g]) @ eta
        @ (data["coordinates"][h] - data["coordinates"][g])
        for g, h, _ in q6_edges()
    ])
    curvature, torsion, spin_match = face_observables(data)

    cubes = q6_three_cubes()
    bianchi = np.asarray([
        np.linalg.norm(cube_bianchi(links, base, axes) - I4)
        for base, axes in cubes
    ])
    gauge = gauge_covariance_audit(data)

    return {
        "status": "FINITE_LORENTZIAN_SL2C_CARTAN_LINKS_ON_BRANCHED_Q6_4_COMPLEX",
        "carrier": {
            "vertices": 64, "edges": 192, "square_faces": 240,
            "coordinate_4_cells": 60, "coordinate_3_cubes": 160,
            "freudenthal_4_simplices": 1440,
            "vertex_links": "T166 obstruction remains: raw 4-skeleton is not a PL 4-manifold",
        },
        "4d_cut_project": {
            "frame_row_orthogonality_residual": float(np.linalg.norm(data["frame"] @ data["frame"].T - np.eye(4))),
            "minimum_abs_4x4_minor": data["min_minor"],
            "time_internal_direction": [1, 1, 2],
            "six_edge_minkowski_norms": edge_minkowski_norms.tolist(),
            "all_q6_edges_spacelike": bool(np.all(edge_minkowski_norms < 0.0)),
            "boost_rapidities_by_axis": data["rapidities"].tolist(),
        },
        "spin_connection": {
            "group": "SL(2,C), with spatial SU(2) lift and T163-derived edge boosts",
            "edge_link_determinant_residual_max": max(sl_det),
            "edge_reverse_inverse_residual_max": max(reverse_residual),
            "Lorentz_metric_residual_max": max(lor_metric),
            "Lorentz_determinant_residual_max": max(lor_det),
            "time_orientation_min_L00": min(time_orientation),
            "spin_to_vector_face_holonomy_residual_max": float(spin_match.max()),
        },
        "face_cartan": {
            "faces_audited": int(len(curvature)),
            "curvature_norm_min_mean_max": [float(curvature.min()), float(curvature.mean()), float(curvature.max())],
            "torsion_norm_min_mean_max": [float(torsion.min()), float(torsion.mean()), float(torsion.max())],
            "all_faces_have_nonzero_curvature": bool(np.all(curvature > 1e-9)),
            "all_faces_have_nonzero_torsion": bool(np.all(torsion > 1e-9)),
        },
        "cubical_bianchi": {
            "three_cubes_audited": int(len(cubes)),
            "residual_min_mean_max": [float(bianchi.min()), float(bianchi.mean()), float(bianchi.max())],
            "all_residuals_below_1e-8": bool(np.all(bianchi < 1e-8)),
        },
        "full_SL2C_gauge_covariance": gauge,
    }


def main():
    report = audit()
    import json
    print(json.dumps(report, indent=2))
    checks = [
        report["spin_connection"]["edge_link_determinant_residual_max"] < 1e-10,
        report["spin_connection"]["edge_reverse_inverse_residual_max"] < 1e-10,
        report["spin_connection"]["Lorentz_metric_residual_max"] < 1e-9,
        report["spin_connection"]["Lorentz_determinant_residual_max"] < 1e-9,
        report["spin_connection"]["time_orientation_min_L00"] > 0.0,
        report["face_cartan"]["all_faces_have_nonzero_curvature"],
        report["face_cartan"]["all_faces_have_nonzero_torsion"],
        report["cubical_bianchi"]["all_residuals_below_1e-8"],
        report["full_SL2C_gauge_covariance"]["face_holonomy_gauge_covariance_max"] < 1e-8,
        report["full_SL2C_gauge_covariance"]["face_torsion_gauge_covariance_max"] < 1e-8,
        report["full_SL2C_gauge_covariance"]["gauged_cube_bianchi_max"] < 1e-8,
    ]
    if not all(checks):
        raise SystemExit("Lorentzian SL(2,C) Cartan audit failed")


if __name__ == "__main__":
    main()
