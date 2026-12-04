"""Tests for the Q6 refinement spectral probe (fast exact parts)."""
from __future__ import annotations

import numpy as np

from audits.audit_q6_refinement_spectral_probe import grid_complex


def test_level0_reproduces_q6_dimensions():
    D0, D1, dims = grid_complex(1)
    assert dims == {"n": 1, "V": 64, "E": 192, "F": 240}
    assert D0.shape == (192, 64)
    assert D1.shape == (240, 192)


def test_coboundary_complex_exact_at_both_levels():
    for n in (1, 2):
        D0, D1, dims = grid_complex(n)
        assert (D1 @ D0).nnz == 0          # d1 d0 = 0 exactly
        # D0 has exactly two nonzeros per row (+1/-1)
        assert np.all(np.abs(D0.data) == 1)
        assert D0.shape[0] == dims["E"]
        assert D1.shape == (dims["F"], dims["E"])


def test_level1_dimensions():
    _, _, dims = grid_complex(2)
    assert dims == {"n": 2, "V": 729, "E": 2916, "F": 4860}
