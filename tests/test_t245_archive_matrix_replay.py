"""Reproducible tests for T245 Archive Matrix Replay."""
from __future__ import annotations

import json
import os
from pathlib import Path
import numpy as np
import pytest

from scripts.audits.t245_archive_matrix_replay import (
    _check_d8_times_c2,
    exact_transporter_with_witnesses,
    run_replay,
)

REPO = Path(__file__).resolve().parents[1]
REPORT_PATH = REPO / "reports" / "T245_ARCHIVE_MATRIX_REPLAY.json"


def test_d8_times_c2_group_identifier():
    # Generate D8 x C2 in O(3) as signed permutations preserving axis 2 up to sign
    # (rotations/reflections in xy-plane x {+1, -1} on z)
    mats = []
    for a in range(4):
        c, s = int(round(np.cos(a * np.pi / 2))), int(round(np.sin(a * np.pi / 2)))
        R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=int)
        for refl in (1, -1):
            for zsign in (1, -1):
                M = R @ np.diag([1, refl, zsign])
                mats.append(M)
    cert = _check_d8_times_c2(mats)
    assert cert["group_order"] == 16
    assert cert["is_non_abelian"] is True
    assert cert["contains_central_inversion_minus_I"] is True
    assert cert["element_order_distribution"] == {"1": 1, "2": 11, "4": 4}
    assert cert["isomorphic_to_D8_times_C2"] is True


def test_exact_transporter_with_witnesses_distinguishes_hit_and_miss():
    src = np.array([[1, 0], [0, 1], [2, 3]], dtype=object)
    tgt_hit = np.array([[0, 1], [1, 0], [3, 2]], dtype=object)
    tgt_miss = np.array([[0, 1], [1, 0], [99, 2]], dtype=object)
    actions = [np.eye(3, dtype=int)]
    S_mats = [np.eye(3, dtype=int)]

    res_hit = exact_transporter_with_witnesses(src, tgt_hit, actions, S_mats)
    assert res_hit["success_count"] == 1
    assert res_hit["failure_count"] == 0

    res_miss = exact_transporter_with_witnesses(src, tgt_miss, actions, S_mats)
    assert res_miss["success_count"] == 0
    assert res_miss["failure_count"] == 1
    assert res_miss["failures"][0]["failure_witness"]["exact_rational_value"] != "0"


def test_archived_replay_report_certificates_and_witnesses():
    assert REPORT_PATH.exists(), "reports/T245_ARCHIVE_MATRIX_REPLAY.json must exist"
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    assert data["archive_sha256"]["188D_FINAL_BUNDLE.zip"] == (
        "a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2"
    )
    assert data["archive_sha256"]["A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip"] == (
        "7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922"
    )
    assert data["full_point_group_order"] == 48
    assert data["q6_preserving_subgroup"]["isomorphic_to_D8_times_C2"] is True

    for key in ("nodal_A_to_B", "nodal_B_to_A", "edge_A_to_B", "edge_B_to_A"):
        res = data["transporter_results"][key]
        assert res["success_count"] == 0
        assert res["failure_count"] == 16
        for fail in res["failures"]:
            assert "failure_witness" in fail
            assert fail["failure_witness"]["exact_rational_value"] != "0"


def test_live_replay_if_bundles_available():
    rgs = os.environ.get("T245_RGS_BUNDLE")
    a13 = os.environ.get("T245_A13_BUNDLE")
    if not (rgs and a13):
        pytest.skip("T245_RGS_BUNDLE and T245_A13_BUNDLE not set in environment")
    live = run_replay(Path(rgs), Path(a13))
    assert live["transporter_summary"] == {
        "nodal_A_to_B": 0,
        "nodal_B_to_A": 0,
        "edge_A_to_B": 0,
        "edge_B_to_A": 0,
    }
