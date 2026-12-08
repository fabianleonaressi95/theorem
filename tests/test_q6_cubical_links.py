from src.q6_cubical_links import (
    certify_q6_links,
    cubical_link,
    doubled_simplex_link,
    enumerate_cube_faces,
    face_dimension,
)


def test_q6_has_729_cubical_faces_with_expected_f_vector():
    report = certify_q6_links()
    assert report["n_faces"] == 729
    assert report["face_counts_by_dimension"] == (64, 192, 240, 160, 60, 12, 1)
    assert report["cube_f_vector"] == (64, 192, 240, 160, 60, 12, 1)
    assert report["cube_euler_characteristic"] == 1


def test_every_cubical_face_link_is_a_simplex_ball():
    faces = enumerate_cube_faces(6)
    assert len(faces) == 729
    for face in faces:
        k = face_dimension(face)
        link = cubical_link(face)
        assert link["dimension"] == 5 - k
        assert link["is_simplex"] is True
        assert link["is_sphere"] is False
        if k == 6:
            assert link["f_vector"] == ()
        else:
            assert link["is_ball"] is True


def test_double_of_cube_has_spherical_cell_links():
    report = certify_q6_links()
    assert report["double_link_checks"] == 729
    assert report["double_f_vector"] == (64, 192, 240, 160, 60, 12, 2)
    assert report["double_euler_characteristic"] == 2

    # A vertex has S^5 as link; a square has S^3; a 5-cell has S^0.
    vertex = (0, 0, 0, 0, 0, 0)
    square = (-1, -1, 0, 0, 0, 0)
    five_cell = (-1, -1, -1, -1, -1, 0)
    assert doubled_simplex_link(vertex)["dimension"] == 5
    assert doubled_simplex_link(square)["dimension"] == 3
    assert doubled_simplex_link(five_cell)["betti_f2"] == (2,)


def test_invalid_face_encoding_is_rejected():
    try:
        face_dimension((0, 1, 2, -1, 0, 1))
    except ValueError as exc:
        assert "entries" in str(exc)
    else:
        raise AssertionError("invalid face encoding was accepted")
