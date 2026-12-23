"""Tests for the Q6 -> S^2 cut-and-project candidate map."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import q6_sign_s2 as m  # noqa: E402


def test_q_orthogonal():
    assert np.abs(m.Q @ m.Q.T - np.eye(6)).max() < 1e-12


def test_antipodal_state_maps_to_antipodal_direction():
    d = m.s2_directions()
    assert np.allclose(d[0], -d[63], atol=1e-12)


def test_radial_directions_are_degenerate_2to1():
    """Honest certificate of the CORRECTED claim: exactly 32 distinct
    directions, each with multiplicity 2 (PR #1439's '64 distinct'
    was a sympy structural-equality artefact)."""
    for perp in (False, True):
        d = m.s2_directions(perp=perp)
        keys = {tuple(np.round(row, 9)) for row in d}
        assert len(keys) == 32
        # every direction hit exactly twice
        from collections import Counter
        cnt = Counter(tuple(np.round(row, 9)) for row in d)
        assert set(cnt.values()) == {2}


def test_edge_squared_length_two_unnormalised():
    P = m.projected_points()
    for s in range(64):
        for k in range(6):
            t = s | (1 << k)
            if t > s:
                assert abs(np.sum((P[s] - P[t]) ** 2) - 2.0) < 1e-9


def test_kabsch_recovers_known_rotation():
    rng = np.random.default_rng(0)
    F = rng.normal(size=(64, 3))
    F /= np.linalg.norm(F, axis=1, keepdims=True)
    ang = 0.7
    Rz = np.array([[np.cos(ang), -np.sin(ang), 0],
                   [np.sin(ang), np.cos(ang), 0],
                   [0, 0, 1.0]])
    D = F @ Rz.T
    R = m.kabsch_rotation(F, D)
    assert np.allclose(R, Rz, atol=1e-8)


def test_alignment_report_beats_permutation_null():
    rng = np.random.default_rng(1)
    F = rng.normal(size=(64, 3))
    F /= np.linalg.norm(F, axis=1, keepdims=True)
    D = F @ np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])
    rep = m.alignment_report(F, D, n_perm=50, seed=0)
    assert rep["mean_cos_aligned"] > 0.99
    assert rep["z_vs_null"] > 3
