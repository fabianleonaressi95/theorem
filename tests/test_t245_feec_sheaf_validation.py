"""Tests for T245-FEEC-SHEAF-VALIDATION (consolidating PR #1902)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import pytest

from scripts.audits.t245_feec_sheaf_validation import run_validation

REPO = Path(__file__).resolve().parents[1]
REPORT_PATH = REPO / "reports" / "T245_FEEC_SHEAF_VALIDATION.json"


def test_t245_feec_sheaf_validation_report():
    assert REPORT_PATH.exists(), "reports/T245_FEEC_SHEAF_VALIDATION.json must exist"
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    hol = data["r_so3_chain_and_holonomy"]
    assert hol["n_squares"] == 240
    assert hol["is_flat_cochain_complex"] is False
    # Covariant D1 D0 matches the square holonomy defect
    assert abs(hol["covariant_D1_D0_fro"] - hol["square_holonomy_defect_fro"]) < 1e-11
    # Naive Kronecker D1 does NOT match the covariant holonomy defect
    assert abs(hol["naive_kronecker_D1_D0_fro"] - hol["square_holonomy_defect_fro"]) > 10.0

    # Unweighted Q6 -> Q3 is an exact harmonic morphism
    assert data["unweighted_q6_harmonic_control"]["is_exact_harmonic_morphism"] is True
    assert data["unweighted_q6_harmonic_control"]["intertwining_defect_fro"] == 0.0

    # Coherent flat weighted complex satisfies D1 D0 = 0, while weighted A/B walks
    # break exact harmonic intertwining (approximate aggregation, not exact harmonic morphism)
    for s in ("A", "B"):
        fw = data["sectors"][s]["coherent_flat_weighted"]
        assert fw["D1_D0_fro"] < 1e-12
        assert fw["B1_min_eig"] > 0.0
        for ax_key in ("axes_012", "axes_345"):
            hw = data["sectors"][s]["harmonic_intertwining"][ax_key]
            assert hw["is_exact_harmonic_morphism"] is False
            assert hw["intertwining_defect_fro"] > 0.5


def test_live_validation_if_bundles_available():
    rgs = os.environ.get("T245_RGS_BUNDLE")
    a13 = os.environ.get("T245_A13_BUNDLE")
    if not (rgs and a13):
        pytest.skip("T245_RGS_BUNDLE and T245_A13_BUNDLE not set")
    res = run_validation(Path(rgs), Path(a13))
    hol = res["r_so3_chain_and_holonomy"]
    assert abs(hol["covariant_D1_D0_fro"] - hol["square_holonomy_defect_fro"]) < 1e-11
