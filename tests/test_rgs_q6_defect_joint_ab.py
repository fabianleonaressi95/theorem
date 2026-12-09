import numpy as np
import pytest

from scripts.audit_rgs_q6_defect_joint_ab import (
    analyze_level, block_decoupling_invariant, _joint_invariants,
)


def test_joint_invariants_are_squares_of_joint_singular_values():
    result = _joint_invariants([3, 2, 1, 0.5, 0.25, 0.1])
    expected = np.sort(np.array([3, 2, 1, 0.5, 0.25, 0.1]) ** 2)
    assert np.allclose(result["joint_eigenvalues_ascending"], expected)
    assert np.isclose(result["trace"], expected.sum())
    assert np.isclose(result["trace_square"], np.sum(expected ** 2))
    assert np.isclose(result["determinant"], np.prod(expected))


def test_nonzero_cross_block_is_an_obstruction_to_sector_preserving_decoupling():
    rng = np.random.default_rng(20261204)
    C = rng.normal(size=(3, 3))
    QA, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    QB, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    result = block_decoupling_invariant(C, QA, QB)
    assert result["invariance_error"] < 1e-12
    assert result["transformed_frobenius"] > 0.0


def test_zero_cross_block_stays_zero_under_sector_rotations():
    rng = np.random.default_rng(17)
    QA, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    QB, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    result = block_decoupling_invariant(np.zeros((3, 3)), QA, QB)
    assert result["zero_block_preserved"]
    assert result["invariance_error"] == 0.0


def test_archive_report_levels_reconstruct_cross_coupling_ratio():
    level = {
        "n": 2,
        "singular_values_descending": [
            1.1959379282, 1.0674824068, 0.9706225313,
            0.8425099631, 0.8164288784, 0.7433469234,
        ],
        "A": {"eigenvalues": [0.6475630462, 0.8521633231, 1.0528653723]},
        "B": {"eigenvalues": [0.703432725, 0.9162323978, 1.2673307658]},
        "AB_cross_frobenius": 0.38298392353,
        "AB_cross_relative": 0.14108043218,
    }
    result = analyze_level(level)
    assert result["cross_block"]["sector_preserving_decoupling_possible"] is False
    assert result["cross_block"]["relative_value_reconstruction_error"] < 1e-10
    assert result["joint_symmetric_operator_invariants"]["determinant"] > 0


def test_zero_refinement_level_is_not_misclassified_as_coupled():
    level = {
        "n": 1, "singular_values_descending": [0] * 6,
        "A": {"eigenvalues": [0] * 3}, "B": {"eigenvalues": [0] * 3},
        "AB_cross_frobenius": 0, "AB_cross_relative": 0,
    }
    result = analyze_level(level)
    assert result["cross_block"]["sector_preserving_decoupling_possible"]
