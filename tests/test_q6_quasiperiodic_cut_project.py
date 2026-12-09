import numpy as np
import pytest
from src.q6_quasiperiodic_cut_project import (
    audit_cut_project_model, cut_project_matrices, enumerate_q6_patch,
    q6_internal_decorations, structure_factor,
)


def test_cut_project_matrices_are_an_orthogonal_3_plus_3_split():
    p, w = cut_project_matrices()
    assert np.allclose(p @ p.T, np.eye(3), atol=1e-14)
    assert np.allclose(w @ w.T, np.eye(3), atol=1e-14)
    assert np.allclose(p @ w.T, np.zeros((3, 3)), atol=1e-14)
    assert np.allclose(np.vstack((p, w)) @ np.vstack((p, w)).T, np.eye(6))


def test_q6_decoration_uses_64_hexagrams_and_is_bounded():
    q = q6_internal_decorations()
    assert q.shape == (64, 3)
    assert np.max(np.abs(q)) <= 1.0
    assert len(np.unique(q, axis=0)) > 1


def test_audit_passes_without_icosahedral_claim():
    report = audit_cut_project_model()
    assert report["all_checks_passed"], report["checks"]
    assert "not icosahedral" in report["symmetry_claim"]


def test_finite_patch_is_reproducible_and_consistent():
    a = enumerate_q6_patch(bound=1, window_halfwidth=1.0, coupling=0.1)
    b = enumerate_q6_patch(bound=1, window_halfwidth=1.0, coupling=0.1)
    assert a["finite_truncation"] and len(a["points"]) > 0
    assert np.array_equal(a["points"], b["points"])
    assert np.array_equal(a["labels"], b["labels"])
    assert a["points"].shape == (len(a["labels"]), 3)
    assert a["lattice_indices"].shape == (len(a["labels"]), 6)
    assert np.all(np.abs(a["internal_coordinates"]) <= 1.0 + 1e-14)


def test_structure_factor_at_zero_wavevector():
    patch = enumerate_q6_patch(bound=1, window_halfwidth=1.0, coupling=0.1)
    result = structure_factor(patch["points"], np.zeros((1, 3)))
    assert result.shape == (1,)
    assert result[0] == pytest.approx(len(patch["points"]))


def test_parameter_validation():
    with pytest.raises(ValueError, match="bound"):
        enumerate_q6_patch(bound=-1)
    with pytest.raises(ValueError, match="window"):
        enumerate_q6_patch(window_halfwidth=0)
    with pytest.raises(ValueError, match="weights"):
        structure_factor(np.zeros((2, 3)), np.zeros((1, 3)), weights=np.ones(1))
