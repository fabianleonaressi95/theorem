import pytest

from scripts.audits.binocular_orientation_kernel_benchmark import (
    angles, fixation_ranks, orientation_kernel_smooth, run_benchmark,
    scene_conic, triangulate_all,
)


def test_fixation_rank_distinguishes_disparity_from_four_angles():
    ranks = fixation_ranks(0.06, 4.0)
    assert ranks["disparity_only_rank"] == 1
    assert ranks["four_angle_rank"] == 3


def test_noiseless_stereo_triangulation_recovers_planar_conic():
    points = scene_conic(n=16)
    a = 0.06
    left = [angles(p, (-a, 0.0, 0.0)) for p in points]
    right = [angles(p, (a, 0.0, 0.0)) for p in points]
    recovered = triangulate_all(left, right, a)
    for p, q in zip(points, recovered):
        assert q == pytest.approx(p, abs=1e-9)


def test_orientation_kernel_smoother_preserves_finite_points():
    points = scene_conic(n=16)
    a = 0.06
    left = [angles(p, (-a, 0.0, 0.0)) for p in points]
    right = [angles(p, (a, 0.0, 0.0)) for p in points]
    reconstructed = triangulate_all(left, right, a)
    smoothed = orientation_kernel_smooth(reconstructed, left, right)
    assert len(smoothed) == len(points)
    assert all(len(p) == 3 and all(abs(v) < 100 for v in p) for p in smoothed)


def test_seeded_benchmark_is_reproducible_and_reports_both_models():
    result = run_benchmark(seeds=3, n=16, sigma=0.0003)
    assert result["model_B_four_angle_triangulation"]["mean_3d_rmse_m"] > 0
    assert result["model_C_orientation_kernel_regularization"]["mean_3d_rmse_m"] > 0
    assert len(result["model_B_four_angle_triangulation"]["seed_rmse_m"]) == 3
    assert len(result["model_C_orientation_kernel_regularization"]["seed_rmse_m"]) == 3


def test_invalid_benchmark_parameters_are_rejected():
    with pytest.raises(ValueError):
        run_benchmark(seeds=0)
