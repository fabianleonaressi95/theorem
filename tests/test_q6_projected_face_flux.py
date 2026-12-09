import numpy as np
import pytest

from audits.q6_projected_face_flux import (
    project_q6_square_faces, q6_face_emf_phasors,
    q6_face_flux_linkages, q6_face_vertices, q6_square_faces,
)

P = np.array([
    [1, 0, 1, 0, 1, 2],
    [0, 1, 1, 2, 1, 0],
    [1, 1, 0, 1, 2, 1],
], dtype=float)


def test_q6_has_240_coordinate_squares_and_projected_vertices():
    assert len(q6_square_faces()) == 240
    result = project_q6_square_faces(P, scale=0.25)
    assert result["vertices"].shape == (240, 4, 3)
    assert result["area_vectors"].shape == (240, 3)
    assert len(result["metadata"]) == 240


def test_projected_face_area_is_cross_product_of_projected_axes():
    scale = 0.4
    result = project_q6_square_faces(P, scale=scale)
    expected = scale**2 * np.cross(P[:, 0], P[:, 1])
    np.testing.assert_allclose(result["area_vectors"][0], expected)


def test_translation_does_not_change_face_flux_oriented_areas():
    a = project_q6_square_faces(P, scale=0.7)
    shift = np.array([3.0, -2.0, 8.0])
    b = project_q6_square_faces(P, scale=0.7, origin=shift)
    np.testing.assert_allclose(a["area_vectors"], b["area_vectors"])
    expected_shift = np.broadcast_to(shift, a["vertices"].shape)
    np.testing.assert_allclose(b["vertices"] - a["vertices"], expected_shift)


def test_swapping_face_orientation_reverses_area_vector():
    face = q6_square_faces()[0]
    i, j, bits = face
    v = q6_face_vertices(face)
    vr = q6_face_vertices((j, i, bits))
    # In R6 the reversed boundary order is v0, v3, v2, v1.
    np.testing.assert_allclose(vr, v[[0, 3, 2, 1]])
    # Under any 3D projection, swapping the coordinate axes reverses
    # the oriented area bivector's 3D dual vector.
    np.testing.assert_allclose(
        np.cross(P[:, j], P[:, i]),
        -np.cross(P[:, i], P[:, j]),
    )


def test_flux_linkage_and_faraday_frequency_scaling():
    result = project_q6_square_faces(P, scale=0.5)
    b = np.array([0.3 + 0.1j, -0.2j, 0.4])
    lam = q6_face_flux_linkages(result, b, turns=7)
    emf = q6_face_emf_phasors(result, b, 120.0, turns=7)
    np.testing.assert_allclose(emf, -1j * 120.0 * lam)
    np.testing.assert_allclose(lam[0], 7 * np.dot(result["area_vectors"][0], b))


def test_per_face_turn_counts_are_respected():
    result = project_q6_square_faces(P)
    turns = np.arange(1, 241)
    b = np.array([1.0, 0.0, 0.0])
    values = q6_face_flux_linkages(result, b, turns=turns)
    np.testing.assert_allclose(values, turns * result["area_vectors"][:, 0])


def test_collapsed_projected_face_is_rejected():
    p = np.zeros((3, 6))
    p[:, 0] = [1, 0, 0]
    p[:, 1] = [2, 0, 0]
    with pytest.raises(ValueError, match="collapses Q6 face"):
        project_q6_square_faces(p)


def test_invalid_scale_and_turn_count_are_rejected():
    with pytest.raises(ValueError):
        project_q6_square_faces(P, scale=0)
    result = project_q6_square_faces(P)
    with pytest.raises(ValueError):
        q6_face_flux_linkages(result, [1, 0, 0], turns=0)
