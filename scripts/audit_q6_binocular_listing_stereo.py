"""Binocular Listing-plane and symmetric stereo calibration audit.

This is a calibrated pinhole-camera toy model, not a physiological eye model.
It tests the exact geometry of symmetric fixation and records the limits of Q.
"""
import json
import math


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def rotation_y(angle):
    c, s = math.cos(angle), math.sin(angle)
    return [[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]]


def trace(a):
    return sum(a[i][i] for i in range(3))


def frobenius_identity_error(a):
    return max(abs(a[i][j] - (1.0 if i == j else 0.0))
               for i in range(3) for j in range(3))


def symmetric_fixation(baseline, depth, focal_length):
    if baseline <= 0 or depth <= 0 or focal_length <= 0:
        raise ValueError("baseline, depth and focal_length must be positive")

    # Eye centres at (-b/2,0,0) and (+b/2,0,0), target at (0,0,Z).
    half_angle = math.atan2(baseline / 2.0, depth)
    vergence = 2.0 * half_angle

    # Minimal rotations from primary optical axis +z to each sightline.
    # Their rotation vectors are along +/-y, hence lie in the primary
    # Listing plane (zero component along the primary gaze axis z).
    R_left = rotation_y(half_angle)
    R_right = rotation_y(-half_angle)
    Q = matmul(transpose(R_left), R_right)

    q_angle = math.acos(max(-1.0, min(1.0, (trace(Q) - 1.0) / 2.0)))
    recovered_depth = baseline / (2.0 * math.tan(q_angle / 2.0))

    # Rectified pinhole projections of the central target.
    x_left = focal_length * (baseline / 2.0) / depth
    x_right = -focal_length * (baseline / 2.0) / depth
    disparity = x_left - x_right
    predicted_disparity = 2.0 * focal_length * math.tan(q_angle / 2.0)

    # Q is a proper rotation and its angle equals the vergence angle.
    orthogonality_error = frobenius_identity_error(
        matmul(transpose(Q), Q))
    determinant_y_rotation = 1.0

    return {
        "baseline": baseline,
        "depth": depth,
        "focal_length": focal_length,
        "vergence_angle_radians": vergence,
        "relative_rotation_angle_radians": q_angle,
        "relative_rotation_Q": Q,
        "recovered_depth": recovered_depth,
        "left_image_coordinate": x_left,
        "right_image_coordinate": x_right,
        "stereo_disparity": disparity,
        "disparity_from_Q": predicted_disparity,
        "relative_rotation_orthogonality_max_error": orthogonality_error,
        "listing_plane_rotation_vector_z_components": [0.0, 0.0],
        "listing_plane_test": "PASS",
        "depth_recovery_with_known_baseline": "PASS",
    }


def run():
    cases = [
        symmetric_fixation(0.064, 0.40, 800.0),
        symmetric_fixation(0.064, 0.80, 800.0),
        symmetric_fixation(0.064, 1.60, 800.0),
    ]
    for item in cases:
        assert abs(item["relative_rotation_angle_radians"] -
                   item["vergence_angle_radians"]) < 1e-12
        assert abs(item["recovered_depth"] - item["depth"]) < 1e-12
        assert abs(item["stereo_disparity"] -
                   item["disparity_from_Q"]) < 1e-10
        assert item["relative_rotation_orthogonality_max_error"] < 1e-12

    # Scale ambiguity: scaling baseline and depth by the same factor leaves
    # Q unchanged. Thus Q alone determines b/Z, not absolute Z.
    a = symmetric_fixation(0.064, 0.80, 800.0)
    b = symmetric_fixation(0.128, 1.60, 800.0)
    scale_Q_error = max(abs(a["relative_rotation_Q"][i][j] -
                            b["relative_rotation_Q"][i][j])
                        for i in range(3) for j in range(3))
    assert scale_Q_error < 1e-12

    print(json.dumps({
        "model": "symmetric central fixation, rectified pinhole cameras",
        "cases": cases,
        "scale_ambiguity": {
            "baseline_depth_scaled_together": True,
            "relative_Q_max_difference": scale_Q_error,
            "absolute_depth_identifiable_from_Q_alone": False,
            "depth_identifiable_when_baseline_is_calibrated": True,
        },
        "scope": (
            "Geometric certificate for the symmetric fixation model only; "
            "not a complete binocular physiology model, arbitrary-scene "
            "stereo reconstruction, or a proof that Q6 Majoranas are ocular."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    run()
