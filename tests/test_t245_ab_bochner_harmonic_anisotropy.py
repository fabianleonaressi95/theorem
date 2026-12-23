"""Tests for T245 Passaggi 2, 3, 4: Bochner-Forman, harmonic coarse-graining, and anisotropic dynamics."""
from __future__ import annotations

import json
import os
from pathlib import Path
import numpy as np
import pytest

from scripts.audits.t245_ab_bochner_harmonic_anisotropy import (
    _fast_block_bochner,
    run_passaggi_2_3_4,
)
from src.q6_weitzenbock import block_bochner_weitzenboeck

REPO = Path(__file__).resolve().parents[1]
REPORT_PATH = REPO / "reports" / "T245_AB_BOCHNER_HARMONIC_ANISOTROPY.json"


def test_fast_block_bochner_matches_reference():
    rng = np.random.default_rng(245)
    M = rng.normal(size=(18, 18))
    A = 0.5 * (M + M.T)
    ref = block_bochner_weitzenboeck(A, block_size=3)
    B_fast, F_fast = _fast_block_bochner(A, block_size=3)
    assert np.allclose(B_fast, ref.bochner, atol=1e-12)
    assert np.allclose(F_fast, ref.forman, atol=1e-12)


def test_passaggi_2_3_4_report_distinguishes_A_and_B():
    assert REPORT_PATH.exists(), "reports/T245_AB_BOCHNER_HARMONIC_ANISOTROPY.json must exist"
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    p2 = data["passaggio_2_bochner_forman"]
    assert p2["A"]["L0_kernel_dim"] == 1
    assert p2["B"]["L0_kernel_dim"] == 1
    assert p2["A"]["B0_min_eig"] >= -1e-11
    assert p2["B"]["B0_min_eig"] >= -1e-11
    assert p2["A"]["B1_min_eig"] > 0.0
    assert p2["B"]["B1_min_eig"] > 0.0
    assert p2["forman_F1_difference_fro"] > 100.0

    p3 = data["passaggio_3_harmonic_coarse_graining"]
    assert p3["Q6_to_Q3_axes_012"]["macro_transition_diff_fro"] > 0.1
    assert p3["Q6_to_Q3_axes_345"]["macro_transition_diff_fro"] > 0.1

    p4 = data["passaggio_4_anisotropic_dynamics"]
    for s in ("A", "B"):
        assert -1e-10 <= p4[s]["normalized_B_min_eig"] <= 1e-9
        assert p4[s]["normalized_B_max_eig"] <= 2.0 + 1e-10
        assert p4[s]["max_transition_prob_sum_error"] < 1e-12


def test_live_passaggi_2_3_4_if_bundles_available():
    rgs = os.environ.get("T245_RGS_BUNDLE")
    a13 = os.environ.get("T245_A13_BUNDLE")
    if not (rgs and a13):
        pytest.skip("T245_RGS_BUNDLE and T245_A13_BUNDLE not set")
    res = run_passaggi_2_3_4(Path(rgs), Path(a13))
    assert res["passaggio_2_bochner_forman"]["forman_F1_difference_fro"] > 100.0
