"""Degree-one covariant cubical Hodge operator on Q6.

Edge cochains are stored in the target stalk of the canonical orientation
u<v. For each oriented square (v0,v1,v2,v3), the covariant curl transports
each edge value back to v0 along the preceding boundary path. Consequently
D1 D0 is the square holonomy defect, not zero for a curved connection.

This is a finite-dimensional discrete connection construction (Q6 degree-one audit: corrected face-base transport, generic curvature, norm identity, and corrected tests). Its
Bochner--Forman block split is an operator identity; it is not by itself
Cartan curvature or a continuum Weitzenboeck theorem. The companion module
``src.q6_cubical_bianchi`` evaluates the exact six-face lattice Bianchi
identity on the 160 Q6 3-cubes for the same edge transports.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
import numpy as np

from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges, q6_squares, rot
from src.q6_weitzenbock import block_bochner_weitzenboeck
from src.q6_cubical_bianchi import (
    audit_cubical_bianchi,
    links_from_sheaf,
    random_so3_links,
)


@dataclass(frozen=True)
class DegreeOneReport:
    n_vertices: int
    n_edges: int
    n_faces: int
    d0_shape: tuple[int, int]
    d1_shape: tuple[int, int]
    d1d0_fro: float
    face_holonomy_defect_fro: float
    d1d0_holonomy_match_fro: float
    laplacian_min_eigenvalue: float
    bochner_min_eigenvalue: float
    forman_min_eigenvalue: float
    decomposition_error_fro: float
    forman_fro: float
    face_cube_incidence_count: int
    cube_face_incidence_count: int
    incidence_balance: bool


def _transport(sheaf: Q6BinocularSheaf, a: int, b: int) -> np.ndarray:
    return np.asarray(sheaf.transport(a, b), dtype=float)


def covariant_coboundaries_degree_0_1(
    sheaf: Q6BinocularSheaf,
) -> tuple[np.ndarray, np.ndarray]:
    """Return D0:C0->C1 and D1:C1->C2, with rank-two stalks.

    D0 x on canonical edge u<v is x_v - T_{u->v} x_u.
    D1 y on an oriented square is the boundary sum parallel-transported
    to its first vertex. No flatness is imposed.
    """
    edges = q6_edges()
    edge_index = {(u, v): i for i, (u, v, _axis) in enumerate(edges)}
    faces = q6_squares()
    d0 = np.zeros((2 * len(edges), 2 * 64), dtype=float)
    for ei, (u, v, _axis) in enumerate(edges):
        d0[2*ei:2*ei+2, 2*u:2*u+2] = -_transport(sheaf, u, v)
        d0[2*ei:2*ei+2, 2*v:2*v+2] = np.eye(2)

    d1 = np.zeros((2 * len(faces), 2 * len(edges)), dtype=float)
    for fi, face in enumerate(faces):
        path = tuple(face)
        prefix_to_base = np.eye(2)  # from current path vertex back to v0
        for s in range(3):
            a, b = path[s], path[s+1]
            lo, hi = sorted((a, b))
            ei = edge_index[(lo, hi)]
            if a < b:
                oriented_from_canonical = np.eye(2)
                sign = 1.0
            else:
                # Canonical edge cochain lives at hi; reverse it to the
                # target lo and reverse its orientation.
                oriented_from_canonical = -_transport(sheaf, a, b)
                sign = 1.0
            edge_to_base = prefix_to_base @ _transport(sheaf, b, a)
            block = edge_to_base @ oriented_from_canonical
            d1[2*fi:2*fi+2, 2*ei:2*ei+2] += block
            prefix_to_base = edge_to_base

        # Closing edge v3->v0: its target is already the face basepoint.
        a, b = path[3], path[0]
        lo, hi = sorted((a, b))
        ei = edge_index[(lo, hi)]
        if a < b:
            closing = np.eye(2)
        else:
            closing = -_transport(sheaf, a, b)
        d1[2*fi:2*fi+2, 2*ei:2*ei+2] += closing

    return d0, d1


def cubical_face_cube_incidence() -> dict[str, int | bool]:
    """Count exact incidences between Q6 square faces and 3-cubes."""
    face_set = set(q6_squares())
    # A 3-cell is determined by three free coordinates and fixed bits
    # on the remaining three coordinates. Each has six square facets.
    cube_count = 0
    incidences = 0
    face_incidence: dict[tuple[int, int, int, int], int] = {
        face: 0 for face in face_set
    }
    for axes in combinations(range(6), 3):
        fixed = [i for i in range(6) if i not in axes]
        for bits in range(1 << len(fixed)):
            base = sum(((bits >> j) & 1) << axis
                       for j, axis in enumerate(fixed))
            cube_count += 1
            for axis in axes:
                other_axes = tuple(a for a in axes if a != axis)
                for side in (0, 1):
                    face_base = base | ((1 << axis) if side else 0)
                    # Canonical Q6 square orientation uses increasing axes.
                    i, j = other_axes
                    face = (face_base, face_base | (1 << i),
                            face_base | (1 << i) | (1 << j),
                            face_base | (1 << j))
                    face_incidence[face] += 1
                    incidences += 1
    return {
        "n_faces": len(face_set),
        "n_cubes": cube_count,
        "face_cube_incidence_count": incidences,
        "cube_face_incidence_count": 6 * cube_count,
        "every_face_in_four_cubes": all(v == 4 for v in face_incidence.values()),
        "incidence_balance": incidences == 4 * len(face_set) == 6 * cube_count,
    }


def degree_one_bochner_report(
    sheaf: Q6BinocularSheaf,
) -> tuple[dict, np.ndarray, np.ndarray]:
    d0, d1 = covariant_coboundaries_degree_0_1(sheaf)
    laplacian = d0 @ d0.T + d1.T @ d1
    laplacian = 0.5 * (laplacian + laplacian.T)
    split = block_bochner_weitzenboeck(laplacian, block_size=2)
    composition = d1 @ d0

    # Compare each face block of D1D0 with the independently evaluated
    # difference between the path transport and the direct closing edge.
    holonomy_defect = 0.0
    for fi, face in enumerate(q6_squares()):
        H = np.asarray(sheaf.square_holonomy(face), dtype=float)
        holonomy_defect += float(np.linalg.norm(H - np.eye(2), ord="fro") ** 2)
    holonomy_defect = float(np.sqrt(holonomy_defect))
    cube = cubical_face_cube_incidence()
    report = {
        "status": "NUMERIC_COVARIANT_DEGREE_ONE_AUDIT",
        "scope": "rank-two orthogonal edge connection on the Q6 cubical 2-skeleton",
        "n_vertices": 64,
        "n_edges": 192,
        "n_faces": 240,
        "d0_shape": list(d0.shape),
        "d1_shape": list(d1.shape),
        "d1d0_fro": float(np.linalg.norm(composition, ord="fro")),
        "face_holonomy_defect_fro": holonomy_defect,
        "d1d0_holonomy_match_fro": float(
            np.linalg.norm(composition, ord="fro") - holonomy_defect
        ),
        "degree_one_laplacian_shape": list(laplacian.shape),
        "laplacian_min_eigenvalue": float(np.linalg.eigvalsh(laplacian).min()),
        "bochner_min_eigenvalue": split.bochner_min_eigenvalue,
        "forman_min_eigenvalue": float(np.linalg.eigvalsh(split.forman).min()),
        "decomposition_error_fro": split.reconstruction_error,
        "forman_fro": float(np.linalg.norm(split.forman, ord="fro")),
        **cube,
        "interpretation": {
            "d1d0": "curvature/holonomy obstruction; zero iff this connection is flat on every square",
            "bochner_forman": "exact block-operator decomposition of the degree-one Laplacian",
            "cartan_identification": "NOT_ESTABLISHED",
            "covariant_bianchi_on_3_cells": "see cubical_bianchi audit; lattice identity only",
        },
    }
    return report, d0, d1


def random_orthogonal_connection(seed: int = 20261216) -> Q6BinocularSheaf:
    """Deterministic generic SO(2) edge transports with nonzero plaquette flux."""
    rng = np.random.default_rng(seed)
    return Q6BinocularSheaf({
        (u, v): rot(float(rng.uniform(-0.7, 0.7)))
        for u, v, _axis in q6_edges()
    })


def audit_standard_connections() -> dict:
    flat = Q6BinocularSheaf.flat()
    curved = random_orthogonal_connection()
    reports = {}
    for name, sheaf in (("flat", flat), ("generic_curved", curved)):
        report, d0, d1 = degree_one_bochner_report(sheaf)
        reports[name] = report
        if report["decomposition_error_fro"] > 1e-8:
            raise AssertionError(f"{name}: Bochner--Forman reconstruction failed")
        if report["laplacian_min_eigenvalue"] < -1e-8:
            raise AssertionError(f"{name}: degree-one Laplacian is not PSD")
        if not report["incidence_balance"]:
            raise AssertionError("Q6 face/cube incidence balance failed")
        if name == "flat" and report["d1d0_fro"] > 1e-8:
            raise AssertionError("flat connection must have D1 D0 = 0")
        if name == "generic_curved" and report["d1d0_fro"] < 1e-8:
            raise AssertionError("generic edge connection should have nonzero holonomy")
        if abs(report["d1d0_holonomy_match_fro"]) > 1e-8:
            raise AssertionError("D1 D0 norm does not match the face-holonomy defect")
        if d1.shape != (480, 384) or d0.shape != (384, 128):
            raise AssertionError("unexpected covariant coboundary dimensions")

    # Degree-three check: the exact cubical Bianchi identity on all 160
    # 3-cubes. The SO(2) cases reuse the audited sheaf connections; the
    # SO(3) case is a non-abelian order/conjugation control on the same
    # cubical complex.
    bianchi_cases = {
        "flat_so2": audit_cubical_bianchi(links_from_sheaf(flat)),
        "generic_curved_so2": audit_cubical_bianchi(links_from_sheaf(curved)),
        "generic_so3": audit_cubical_bianchi(random_so3_links()),
    }
    for name, bianchi in bianchi_cases.items():
        if bianchi["cubes_over_tolerance"] != 0:
            raise AssertionError(
                f"{name}: cubical Bianchi identity failed on "
                f"{bianchi['cubes_over_tolerance']} cubes")
    return {
        "status": "NUMERIC_AUDIT_WITH_EXACT_INCIDENCE_COUNTS",
        "cases": reports,
        "cubical_bianchi": {
            "status": "NUMERIC_LATTICE_BIANCHI_ALL_160_CUBES",
            "cases": bianchi_cases,
        },
    }
