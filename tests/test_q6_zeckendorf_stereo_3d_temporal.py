from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_zeckendorf_stereo_3d_temporal.py"
SPEC = importlib.util.spec_from_file_location("q6_stereo_audit", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)


def test_seven_place_zeckendorf_count_and_unique_values():
    words = AUDIT.zeckendorf_words()
    assert len(words) == 34
    assert len({AUDIT.zvalue(w) for w in words}) == 34


def test_q6_feature_lift_has_64_slots_and_rank_one_mixed_block():
    words = AUDIT.zeckendorf_words()
    a, b = np.asarray(words[17]), np.asarray(words[29])
    assert AUDIT.lift(a, b).shape == (64,)
    assert np.linalg.matrix_rank(np.outer(a, b)) <= 1
    assert len(words) ** 2 == 1156


def test_stereo_reconstructs_seven_synthetic_landmarks():
    center = np.array([0.12, -0.04, 2.4])
    points = AUDIT.sphere_landmarks(center, 0.11)
    left = np.array([-AUDIT.BASELINE / 2, 0.0, 0.0])
    right = np.array([AUDIT.BASELINE / 2, 0.0, 0.0])
    rec, gaps, _, _ = AUDIT.reconstruct(points, left, right, np.eye(3))
    assert np.max(np.linalg.norm(rec - points, axis=1)) < 1e-9
    assert np.max(gaps) < 1e-10


def test_stereo_is_invariant_under_common_rigid_frame_change():
    center = np.array([0.12, -0.04, 2.4])
    points = AUDIT.sphere_landmarks(center, 0.11)
    left = np.array([-AUDIT.BASELINE / 2, 0.0, 0.0])
    right = np.array([AUDIT.BASELINE / 2, 0.0, 0.0])
    original, _, _, _ = AUDIT.reconstruct(points, left, right, np.eye(3))
    R = AUDIT.rotations()
    shift = np.array([1.7, -0.8, 0.45])
    moved_points = (R @ points.T).T + shift
    moved_left, moved_right = R @ left + shift, R @ right + shift
    moved, _, _, _ = AUDIT.reconstruct(moved_points, moved_left, moved_right, R)
    back = (R.T @ (moved - shift).T).T
    assert np.max(np.linalg.norm(back - original, axis=1)) < 1e-9


def test_temporal_outer_product_update_identity():
    words = AUDIT.zeckendorf_words()
    seq = [(np.asarray(words[i]), np.asarray(words[j]))
           for i, j in [(0, 33), (7, 21), (18, 4), (33, 0)]]
    for (a, b), (an, bn) in zip(seq[:-1], seq[1:]):
        lhs = np.outer(an, bn) - np.outer(a, b)
        rhs = (np.outer(an - a, b) + np.outer(a, bn - b)
               + np.outer(an - a, bn - b))
        assert np.array_equal(lhs, rhs)
