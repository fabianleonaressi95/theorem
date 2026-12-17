import numpy as np

from src.q6_cubical_bianchi import (
    audit_cubical_bianchi,
    cube_bianchi_factors,
    cube_bianchi_product,
    face_loop_matches_sheaf_holonomy,
    links_from_sheaf,
    q6_cubes,
    random_so3_links,
)
from src.q6_degree_one_cubical_weitzenboeck import (
    audit_standard_connections,
    covariant_coboundaries_degree_0_1,
    cubical_face_cube_incidence,
    degree_one_bochner_report,
    random_orthogonal_connection,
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
    sheaf = random_orthogonal_connection()
    report, _, _ = degree_one_bochner_report(sheaf)
    assert report["d1d0_fro"] > 1e-8
    assert report["laplacian_min_eigenvalue"] > -1e-8
    assert report["decomposition_error_fro"] < 1e-8
    assert abs(report["d1d0_holonomy_match_fro"]) < 1e-8


def test_full_degree_one_audit():
    r = audit_standard_connections()
    assert r["status"] == "NUMERIC_AUDIT_WITH_EXACT_INCIDENCE_COUNTS"
    assert set(r["cases"]) == {"flat", "generic_curved"}
    bianchi = r["cubical_bianchi"]["cases"]
    assert set(bianchi) == {"flat_so2", "generic_curved_so2", "generic_so3"}
    for case in bianchi.values():
        assert case["n_cubes"] == 160
        assert case["cubes_over_tolerance"] == 0


def test_face_loop_holonomy_reproduces_square_holonomy():
    sheaf = random_orthogonal_connection()
    assert face_loop_matches_sheaf_holonomy(sheaf) < 1e-10


def test_flat_connection_satisfies_cubical_bianchi():
    links = links_from_sheaf(Q6BinocularSheaf.flat())
    report = audit_cubical_bianchi(links, tolerance=1e-12)
    assert report["n_cubes"] == 160
    assert report["max_residual"] < 1e-12
    assert report["cubes_over_tolerance"] == 0


def test_generic_so2_connection_satisfies_cubical_bianchi():
    links = links_from_sheaf(random_orthogonal_connection())
    report = audit_cubical_bianchi(links)
    assert report["stalk_dimension"] == 2
    assert report["max_residual"] < 1e-10
    assert report["cubes_over_tolerance"] == 0


def test_generic_so3_connection_satisfies_cubical_bianchi_nonabelian():
    links = random_so3_links(seed=20261217)
    report = audit_cubical_bianchi(links)
    assert report["stalk_dimension"] == 3
    assert report["max_residual"] < 1e-10
    assert report["cubes_over_tolerance"] == 0


def test_so3_bianchi_ordering_is_essential():
    # SO(2) is abelian and cannot detect a wrong factor order; SO(3) can.
    links = random_so3_links(seed=20261217)
    eye = np.eye(3)
    wrong_order_residuals = []
    for base, axes in q6_cubes():
        factors = cube_bianchi_factors(links, base, axes)
        reversed_product = eye.copy()
        for factor in reversed(factors):
            reversed_product = factor @ reversed_product
        wrong_order_residuals.append(
            float(np.linalg.norm(reversed_product - eye, ord="fro")))
    assert max(wrong_order_residuals) > 1e-6
    # Sanity: the permutohedron order itself is the identity.
    for base, axes in list(q6_cubes())[:8]:
        assert np.linalg.norm(
            cube_bianchi_product(links, base, axes) - eye, ord="fro") < 1e-10
