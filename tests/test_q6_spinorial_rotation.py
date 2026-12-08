import numpy as np
import pytest

from src.q6_spinorial_rotation import (
    pauli_matrices,
    spinor_rotation,
    so3_rotation,
    spinor_adjoint_rotation,
    two_face_exchange_operator,
    spin_central_element,
)


@pytest.mark.parametrize("axis", [
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0],
    [1.0, -2.0, 3.0],
])
def test_spin_half_rotation_is_minus_identity_at_360_degrees(axis):
    assert np.allclose(spinor_rotation(axis, 2*np.pi), -np.eye(2), atol=1e-12)


@pytest.mark.parametrize("axis", [
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0],
    [1.0, -2.0, 3.0],
])
def test_spin_half_rotation_returns_to_identity_at_720_degrees(axis):
    assert np.allclose(spinor_rotation(axis, 4*np.pi), np.eye(2), atol=1e-12)


def test_two_pi_changes_spinor_sign_but_not_projector():
    psi = np.array([1.0 + 2.0j, -0.5j], dtype=complex)
    psi /= np.linalg.norm(psi)
    rotated = spinor_rotation([1, 2, -1], 2*np.pi) @ psi
    assert np.allclose(rotated, -psi, atol=1e-12)
    assert np.allclose(np.outer(rotated, rotated.conj()),
                       np.outer(psi, psi.conj()), atol=1e-12)


def test_spinor_lift_has_four_pi_periodicity_and_two_pi_antiperiodicity():
    axis = [0.3, -0.4, 0.5]
    for angle in (-2.7, -0.2, 0.0, 1.1, 5.3):
        U = spinor_rotation(axis, angle)
        assert np.allclose(spinor_rotation(axis, angle + 2*np.pi), -U, atol=1e-12)
        assert np.allclose(spinor_rotation(axis, angle + 4*np.pi), U, atol=1e-12)


@pytest.mark.parametrize("axis,angle", [
    ([1, 0, 0], 0.7),
    ([0, 1, 0], -1.2),
    ([0, 0, 1], 2.4),
    ([1, 2, 3], 1.7),
])
def test_adjoint_spin_action_projects_to_rodrigues_so3(axis, angle):
    U = spinor_rotation(axis, angle)
    assert np.allclose(U.conj().T @ U, np.eye(2), atol=1e-12)
    assert np.allclose(np.linalg.det(U), 1.0, atol=1e-12)
    assert np.allclose(spinor_adjoint_rotation(axis, angle),
                       so3_rotation(axis, angle), atol=1e-12)


def test_face_exchange_and_spin_central_sign_are_distinct_actions():
    face_swap = two_face_exchange_operator()
    spin_minus = spin_central_element()
    assert np.allclose(face_swap @ face_swap, np.eye(2))
    assert np.allclose(spin_minus @ spin_minus, np.eye(2))
    # They act on different tensor factors of C^2_face tensor C^2_spin.
    face_action = np.kron(face_swap, np.eye(2))
    spin_action = np.kron(np.eye(2), spin_minus)
    expected_face = np.array([
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
    ], dtype=complex)
    assert np.allclose(face_action, expected_face)
    assert np.allclose(spin_action, -np.eye(4))
    assert np.allclose(face_action @ spin_action, spin_action @ face_action)
    assert not np.allclose(face_action, spin_action)
    assert np.trace(face_action) == 0
    assert np.trace(spin_action) == -4


@pytest.mark.parametrize("axis", [[0, 0, 0], [np.nan, 0, 1], [1, 2]])
def test_invalid_rotation_axes_are_rejected(axis):
    with pytest.raises(ValueError):
        spinor_rotation(axis, np.pi)


def test_pauli_algebra():
    sx, sy, sz = pauli_matrices()
    sigma = (sx, sy, sz)
    for i in range(3):
        for j in range(3):
            assert np.allclose(sigma[i] @ sigma[j] + sigma[j] @ sigma[i],
                               2.0 * (i == j) * np.eye(2))
