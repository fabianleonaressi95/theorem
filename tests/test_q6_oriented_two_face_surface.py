import numpy as np
import pytest
from src.q6_oriented_two_face_surface import build_oriented_two_face_surface, extrinsic_curvature_side_pair


def tetrahedron():
    x = np.array([[1., 1., 1.], [-1., -1., 1.], [-1., 1., -1.], [1., -1., -1.]])
    tri = np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]])
    return x, tri


def test_two_faces_share_support_metric_and_area():
    x, tri = tetrahedron()
    data = build_oriented_two_face_surface(x, tri)
    assert np.array_equal(data["triangles_minus"], tri[:, [0, 2, 1]])
    assert np.allclose(data["area_by_face"][0], data["area_by_face"][1])
    assert np.allclose(data["first_fundamental_form_by_face"][0],
                       data["first_fundamental_form_by_face"][1])
    assert data["geometric_support_shared"] is True


def test_two_face_normals_are_opposite():
    x, tri = tetrahedron()
    data = build_oriented_two_face_surface(x, tri)
    assert np.allclose(data["unit_normal_by_face"][0],
                       -data["unit_normal_by_face"][1], atol=1e-14)


def test_side_exchange_is_an_involution_and_pairs_each_face():
    x, tri = tetrahedron()
    data = build_oriented_two_face_surface(x, tri)
    swap = data["side_exchange"]
    assert np.array_equal(swap[swap], np.arange(2 * len(tri)))
    assert np.array_equal(data["pairing"][:, 1], swap[data["pairing"][:, 0]])


def test_extrinsic_curvature_changes_sign_with_normal():
    k = np.array([[2., .25], [.25, -1.]])
    pair = extrinsic_curvature_side_pair(k)
    assert np.array_equal(pair[0], k)
    assert np.array_equal(pair[1], -k)


def test_rejects_degenerate_triangle():
    x = np.array([[0., 0., 0.], [1., 0., 0.], [2., 0., 0.]])
    with pytest.raises(ValueError, match="degenerate"):
        build_oriented_two_face_surface(x, np.array([[0, 1, 2]]))


def test_rejects_repeated_vertex_in_triangle():
    x, _ = tetrahedron()
    with pytest.raises(ValueError, match="distinct"):
        build_oriented_two_face_surface(x, np.array([[0, 1, 1]]))
