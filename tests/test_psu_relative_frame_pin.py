import numpy as np
import pytest

from src.psu_relative_frame_pin import (
    ETA,
    dirac_gamma_matrices_minus_plus_plus_plus,
    factor_orientation_reversing_transition,
    pin_lift_spacelike_reflection,
    relative_lorentz_frame_map,
    spacelike_reflection_matrix,
)


def test_same_surface_normal_reversal_is_o_not_so():
    plus = np.eye(4)
    minus = plus @ np.diag([1., 1., 1., -1.])
    result = relative_lorentz_frame_map(plus[None], minus[None])
    lam = result["lambda_minus_to_plus"][0]
    assert np.allclose(lam, np.diag([1., 1., 1., -1.]))
    assert np.linalg.det(lam) == pytest.approx(-1.0)
    assert result["pin_required_for_orientation_reversal"][0]
    assert not result["spin_group_eligible"][0]


def test_identical_frames_have_identity_transition():
    frames = np.eye(4)[None]
    result = relative_lorentz_frame_map(frames, frames)
    assert np.allclose(result["lambda_minus_to_plus"][0], np.eye(4))
    assert result["spin_group_eligible"][0]


def test_lorentz_map_preserves_eta():
    angle = 0.37
    boost = np.array([
        [np.cosh(angle), np.sinh(angle), 0., 0.],
        [np.sinh(angle), np.cosh(angle), 0., 0.],
        [0., 0., 1., 0.],
        [0., 0., 0., 1.],
    ])
    result = relative_lorentz_frame_map(np.eye(4)[None], boost[None])
    lam = result["lambda_minus_to_plus"][0]
    assert np.allclose(lam.T @ ETA @ lam, ETA, atol=1e-12)
    assert result["spin_group_eligible"][0]


@pytest.mark.parametrize("normal", [
    np.array([0., 0., 0., 1.]),
    np.array([0., 1., 0., 0.]),
])
def test_pin_twisted_adjoint_reproduces_spacelike_reflection(normal):
    result = pin_lift_spacelike_reflection(normal)
    assert np.allclose(result["pin_matrix"] @ result["pin_matrix"], np.eye(4))
    assert np.allclose(result["induced_vector_map"], result["reflection_matrix"], atol=1e-12)
    assert np.linalg.det(result["reflection_matrix"]) == pytest.approx(-1.0)


def test_clifford_algebra_has_minus_plus_plus_plus_signature():
    gamma = dirac_gamma_matrices_minus_plus_plus_plus()
    for a in range(4):
        for b in range(4):
            anticommutator = gamma[a] @ gamma[b] + gamma[b] @ gamma[a]
            assert np.allclose(anticommutator, 2 * ETA[a, b] * np.eye(4), atol=1e-12)


def test_general_orientation_reversing_map_factors_into_proper_and_reflection():
    angle = 0.23
    boost = np.array([
        [np.cosh(angle), np.sinh(angle), 0., 0.],
        [np.sinh(angle), np.cosh(angle), 0., 0.],
        [0., 0., 1., 0.],
        [0., 0., 0., 1.],
    ])
    reflection = np.diag([1., 1., 1., -1.])
    result = factor_orientation_reversing_transition(boost @ reflection)
    assert np.allclose(result["proper_lorentz_factor"], boost)
    assert np.allclose(result["reconstruction"], boost @ reflection)


def test_rejects_non_lorentz_and_non_unit_normal():
    with pytest.raises(ValueError, match="Lorentz"):
        factor_orientation_reversing_transition(np.diag([1., 1., 2., -1.]))
    with pytest.raises(ValueError, match="unit spacelike"):
        spacelike_reflection_matrix([0., 0., 0., 2.])


def test_relative_map_rejects_non_orthonormal_frame():
    bad = np.eye(4)
    bad[1, 1] = 2.
    with pytest.raises(ValueError, match="Lorentz-orthonormal"):
        relative_lorentz_frame_map(np.eye(4)[None], bad[None])
