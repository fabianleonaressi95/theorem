import numpy as np
import pytest

from models.quaternion_photon_ion import (
    apply_jones_quaternion,
    apply_pauli_channel,
    link_survival_probability,
    quaternion_conjugate,
    quaternion_multiply,
    quaternion_normalize,
    quaternion_rotate,
    quaternion_to_su2,
    run_baseline,
)


def test_unit_quaternion_inverse_and_rotation_preserve_norm():
    q = quaternion_normalize([0.7, 0.2, -0.3, 0.6])
    product = quaternion_multiply(q, quaternion_conjugate(q))
    assert np.allclose(product, [1, 0, 0, 0], atol=1e-12)
    v = np.array([1.0, -2.0, 3.0])
    assert np.isclose(np.linalg.norm(quaternion_rotate(q, v)), np.linalg.norm(v))


def test_quaternion_su2_is_unitary_with_unit_determinant():
    q = quaternion_normalize([0.8, 0.1, 0.2, -0.3])
    u = quaternion_to_su2(q)
    assert np.allclose(u.conj().T @ u, np.eye(2), atol=1e-12)
    assert np.isclose(np.linalg.det(u), 1.0, atol=1e-12)


def test_jones_action_preserves_density_matrix():
    rho = np.array([[0.7, 0.1j], [-0.1j, 0.3]], dtype=complex)
    q = quaternion_normalize([0.9, 0.1, 0.2, 0.3])
    out = apply_jones_quaternion(rho, q)
    assert np.isclose(np.trace(out), 1.0)
    assert np.allclose(out, out.conj().T)
    assert np.min(np.linalg.eigvalsh(out)) >= -1e-12


def test_pauli_channel_is_cptp_for_valid_probabilities():
    rho = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
    out = apply_pauli_channel(rho, [0.7, 0.1, 0.1, 0.1])
    assert np.isclose(np.trace(out), 1.0)
    assert np.min(np.linalg.eigvalsh(out)) >= -1e-12


def test_invalid_pauli_probabilities_are_rejected():
    rho = np.eye(2, dtype=complex) / 2
    with pytest.raises(ValueError):
        apply_pauli_channel(rho, [0.7, 0.1, 0.1, 0.2])


def test_db_conversion_is_power_transmission():
    assert np.isclose(link_survival_probability(0), 1.0)
    assert np.isclose(link_survival_probability(10), 0.1)
    assert np.isclose(link_survival_probability(55), 10 ** -5.5)


def test_baseline_audit_is_explicitly_non_experimental():
    result = run_baseline()
    assert result["status"] == "PASS"
    assert result["epistemic_status"] == "NUMERIC_BASELINE_ONLY"
    assert any("Q6 states" in item for item in result["not_established"])
