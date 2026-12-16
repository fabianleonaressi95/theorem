import numpy as np

from src.q6_degree_one_cubical_weitzenboeck import (
    audit_standard_connections,
    covariant_coboundaries_degree_0_1,
    cubical_face_cube_incidence,
    degree_one_bochner_report,
)
from src.q6_sheaf_vision import Q6BinocularSheaf


def test_q6_face_cube_incidence_is_exact():
    r = cubical_face_cube_incidence()
    assert r["n_faces"] == 240
    assert r["n_cubes"] == 160
    assert r["face_cube_incidence_count"] == 960
    assert r["cube_face_incidence_count"] == 960
    assert r["every_face_in_four_cubes"]
    assert r["incidence_balance"]


def test_flat_connection_has_covariant_complex_at_degree_zero_to_one():
    d0, d1 = covariant_coboundaries_degree_0_1(Q6BinocularSheaf.flat())
    assert d0.shape == (384, 128)
    assert d1.shape == (480, 384)
    assert np.linalg.norm(d1 @ d0, ord="fro") < 1e-10


def test_generic_orthogonal_connection_has_face_curvature_obstruction():
    sheaf = Q6BinocularSheaf.coordinate_rotations(
        (0.13, -0.21, 0.31, -0.17, 0.23, -0.29)
    )
    report, _, _ = degree_one_bochner_report(sheaf)
    assert report["d1d0_fro"] > 1e-8
    assert report["laplacian_min_eigenvalue"] > -1e-8
    assert report["decomposition_error_fro"] < 1e-8
    assert report["d1d0_holonomy_match_fro"] < 1e-8


def test_full_degree_one_audit():
    r = audit_standard_connections()
    assert r["status"] == "NUMERIC_AUDIT_WITH_EXACT_INCIDENCE_COUNTS"
    assert set(r["cases"]) == {"flat", "coordinate_orthogonal"}
