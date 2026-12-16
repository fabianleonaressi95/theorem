import math
import pytest

from src.q6_binocular_so3 import (
    BinocularSO3State,
    binocular_state_from_quaternions,
    exp_so3,
    log_so3,
    matrix_to_quaternion,
    ocular_torsion,
    binocular_torsion_modes,
    q6_pair_index,
    q6_pair_sector,
    quaternion_to_matrix,
)


def assert_matrix_close(a, b, tol=1e-9):
    for i in range(3):
        for j in range(3):
            assert a[i][j] == pytest.approx(b[i][j], abs=tol)


@pytest.mark.parametrize("phi", [
    (0.0, 0.0, 0.0),
    (1e-10, -2e-10, 3e-10),
    (0.2, -0.3, 0.1),
    (1.1, 0.2, -0.4),
    (math.pi, 0.0, 0.0),
    (0.0, -math.pi, 0.0),
])
def test_so3_exp_log_roundtrip(phi):
    assert_matrix_close(exp_so3(log_so3(exp_so3(phi))), exp_so3(phi), tol=2e-8)


def test_quaternion_matrix_roundtrip_up_to_sign():
    q = (0.7, -0.2, 0.3, 0.6)
    r = quaternion_to_matrix(q)
    q2 = matrix_to_quaternion(r)
    assert_matrix_close(quaternion_to_matrix(q2), r)
    assert sum(x*x for x in q2) == pytest.approx(1.0)


def test_binocular_configuration_is_six_dimensional_and_reconstructs():
    left = exp_so3((0.2, -0.1, 0.05))
    right = exp_so3((-0.15, 0.25, 0.12))
    state = BinocularSO3State(left, right)
    modes = state.decompose()
    rebuilt = modes.reconstruct()
    assert state.dimension == modes.dimension == 6
    assert_matrix_close(rebuilt.left, left, tol=2e-8)
    assert_matrix_close(rebuilt.right, right, tol=2e-8)


def test_common_and_relative_modes_are_not_euler_angle_sum_difference():
    left = exp_so3((0.7, 0.0, 0.0))
    right = exp_so3((0.0, 0.8, 0.0))
    modes = BinocularSO3State(left, right).decompose()
    # Non-commuting rotations produce a genuinely Lie-group relative mode.
    assert abs(modes.differential[2]) > 1e-3
    rebuilt = modes.reconstruct()
    assert_matrix_close(rebuilt.left, left, tol=2e-8)
    assert_matrix_close(rebuilt.right, right, tol=2e-8)


def test_quaternion_input_builds_same_binocular_state():
    left = exp_so3((0.1, 0.2, -0.1))
    right = exp_so3((-0.2, 0.1, 0.3))
    ql, qr = matrix_to_quaternion(left), matrix_to_quaternion(right)
    state = binocular_state_from_quaternions(ql, qr)
    assert_matrix_close(state.left, left)
    assert_matrix_close(state.right, right)


def test_q6_pair_partition_is_exactly_1_7_7_49():
    counts = {"1": 0, "7_L": 0, "7_R": 0, "49": 0}
    indices = set()
    for left in range(8):
        for right in range(8):
            indices.add(q6_pair_index(left, right))
            counts[q6_pair_sector(left, right)] += 1
    assert indices == set(range(64))
    assert counts == {"1": 1, "7_L": 7, "7_R": 7, "49": 49}


@pytest.mark.parametrize("left,right", [(-1, 0), (0, 8), (8, 8)])
def test_q6_pair_rejects_invalid_eye_zones(left, right):
    with pytest.raises(ValueError):
        q6_pair_index(left, right)


def test_ocular_torsion_about_calibrated_visual_axis():
    angle = 0.37
    assert ocular_torsion(exp_so3((0.0, 0.0, angle))) == pytest.approx(angle)


def test_ocular_torsion_uses_calibrated_axis_not_fixed_global_z():
    angle = -0.42
    rotation = exp_so3((angle, 0.0, 0.0))
    assert ocular_torsion(rotation, (1.0, 0.0, 0.0)) == pytest.approx(angle)
    assert ocular_torsion(rotation, (0.0, 0.0, 1.0)) == pytest.approx(0.0)


def test_cycloversion_and_cyclovergence_modes():
    modes = binocular_torsion_modes(
        exp_so3((0.0, 0.0, 0.30)), exp_so3((0.0, 0.0, 0.10)))
    assert modes.left == pytest.approx(0.30)
    assert modes.right == pytest.approx(0.10)
    assert modes.cycloversion == pytest.approx(0.20)
    assert modes.cyclovergence == pytest.approx(0.10)


def test_binocular_torsion_rejects_zero_visual_axis():
    with pytest.raises(ValueError):
        ocular_torsion(exp_so3((0.0, 0.0, 0.1)), (0.0, 0.0, 0.0))
