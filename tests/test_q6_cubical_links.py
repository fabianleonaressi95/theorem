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
    vertex_link = doubled_simplex_link(vertex)
    square_link = doubled_simplex_link(square)
    five_cell_link = doubled_simplex_link(five_cell)
    assert vertex_link["dimension"] == 5
    assert vertex_link["boundary_ranks_f2"] == (5, 10, 10, 5, 1)
    assert vertex_link["betti_f2"] == (1, 0, 0, 0, 0, 1)
    assert vertex_link["homology_matches_sphere_f2"] is True
    assert square_link["dimension"] == 3
    assert square_link["boundary_ranks_f2"] == (3, 3, 1)
    assert square_link["betti_f2"] == (1, 0, 0, 1)
    assert five_cell_link["betti_f2"] == (2,)
    top_cell_link = doubled_simplex_link((-1, -1, -1, -1, -1, -1))
    assert top_cell_link["dimension"] == -1
    assert top_cell_link["is_sphere_by_construction"] is True
    assert top_cell_link["homology_matches_sphere_f2"] is None


def test_invalid_face_encoding_is_rejected():
    try:
        face_dimension((0, 1, 2, -1, 0, 1))
    except ValueError as exc:
        assert "entries" in str(exc)
    else:
        raise AssertionError("invalid face encoding was accepted")


def test_barycentric_double_links_have_exact_symmetric_h_vectors():
    from src.q6_cubical_links import (
        barycentric_double_link_data,
        certify_lefschetz_candidates,
    )
    expected = {
        0: (1, 1),
        1: (1, 2, 1),
        2: (1, 5, 5, 1),
        3: (1, 12, 22, 12, 1),
        4: (1, 27, 92, 92, 27, 1),
        5: (1, 58, 359, 604, 359, 58, 1),
    }
    for dimension, h_vector in expected.items():
        data = barycentric_double_link_data(dimension)
        assert data["h_vector"] == h_vector
        assert data["h_symmetric"] is True
        assert data["h_nonnegative"] is True
        assert data["h_unimodal"] is True
        assert sum(data["balanced_color_class_sizes"]) == data["f_vector"][0]
    report = certify_lefschetz_candidates()
    assert report["dimensions_checked"] == (0, 1, 2, 3, 4, 5)
    assert report["balanced_l_sop_candidates"] is True
    assert report["hard_lefschetz_maps_tested"] is False


def test_double_simplex_cellular_boundary_ranks_in_all_link_dimensions():
    from src.q6_cubical_links import double_simplex_chain_betti
    expected = {
        0: ((), (2,)),
        1: ((1,), (1, 1)),
        2: ((2, 1), (1, 0, 1)),
        3: ((3, 3, 1), (1, 0, 0, 1)),
        4: ((4, 6, 4, 1), (1, 0, 0, 0, 1)),
        5: ((5, 10, 10, 5, 1), (1, 0, 0, 0, 0, 1)),
    }
    for dimension, (ranks, betti) in expected.items():
        data = double_simplex_chain_betti(dimension)
        assert data["boundary_ranks"] == ranks
        assert data["betti_f2"] == betti
