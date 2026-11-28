import numpy as np

from scripts.audit_q6_lorentzian_sl2c_cartan import (
    ETA,
    audit,
    build_lorentzian_links,
    q6_edges,
)


def test_t163_frame_and_q6_edge_causality():
    data = build_lorentzian_links()
    frame = data["frame"]
    assert frame.shape == (4, 6)
    assert np.allclose(frame @ frame.T, np.eye(4), atol=1e-12)
    assert data["min_minor"] > 1e-10
    for g, h, _axis in q6_edges():
        edge = data["coordinates"][h] - data["coordinates"][g]
        assert edge @ ETA @ edge < 0.0


def test_global_sl2c_edge_links_and_lorentz_vector_representation():
    data = build_lorentzian_links()
    for (g, h), A in data["spin_links"].items():
        assert abs(np.linalg.det(A) - 1.0) < 1e-10
        L = data["links"][(g, h)]
        assert np.linalg.norm(L.T @ ETA @ L - ETA) < 1e-9
        assert np.linalg.det(L) > 0.0
        assert L[0, 0] > 0.0
        reverse = data["spin_links"][(h, g)]
        assert np.linalg.norm(reverse @ A - np.eye(2)) < 1e-10


def test_all_240_faces_have_curvature_and_torsion_and_160_cube_bianchi():
    report = audit()
    assert report["carrier"]["square_faces"] == 240
    assert report["carrier"]["coordinate_3_cubes"] == 160
    assert report["face_cartan"]["all_faces_have_nonzero_curvature"]
    assert report["face_cartan"]["all_faces_have_nonzero_torsion"]
    assert report["cubical_bianchi"]["all_residuals_below_1e-8"]


def test_full_sl2c_gauge_covariance():
    report = audit()["full_SL2C_gauge_covariance"]
    assert report["face_holonomy_gauge_covariance_max"] < 1e-8
    assert report["face_torsion_gauge_covariance_max"] < 1e-8
    assert report["gauged_cube_bianchi_max"] < 1e-8
