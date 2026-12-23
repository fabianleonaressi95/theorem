"""Tests for T245 Passaggio 1: FEEC degree-1 spectral comparison of sectors A and B."""
from __future__ import annotations

import json
import os
from pathlib import Path
import numpy as np
import pytest

from scripts.audits.t245_feec_ab_spectral_comparison import (
    build_archive_hodge_operators,
    run_feec_ab_comparison,
)
from src.q6_sheaf_vision import q6_edges

REPO = Path(__file__).resolve().parents[1]
REPORT_PATH = REPO / "reports" / "T245_FEEC_AB_SPECTRAL_COMPARISON.json"


def test_build_archive_hodge_operators_on_canonical_q6():
    edges = np.array([[u, v, ax] for u, v, ax in q6_edges()], dtype=int)
    Adj = np.zeros((64, 64), dtype=int)
    for u, v, _ in edges:
        Adj[u, v] = 1
        Adj[v, u] = 1
    D0, D1 = build_archive_hodge_operators(Adj, edges)
    assert D0.shape == (192, 64)
    assert D1.shape == (240, 192)
    assert np.array_equal(D1 @ D0, np.zeros((240, 64), dtype=np.int64))


def test_feec_ab_spectral_comparison_report():
    assert REPORT_PATH.exists(), "reports/T245_FEEC_AB_SPECTRAL_COMPARISON.json must exist"
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert data["archive_sha256"]["188D_FINAL_BUNDLE.zip"] == (
        "a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2"
    )
    assert data["archive_sha256"]["A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip"] == (
        "7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922"
    )
    secA = data["sectors"]["A"]["combinatorial_feec"]
    secB = data["sectors"]["B"]["combinatorial_feec"]
    # Sector A has a strictly higher curl-to-gradient trace ratio than Sector B
    assert secA["curl_to_grad_trace_ratio"] > 1.30
    assert secB["curl_to_grad_trace_ratio"] < 1.10
    assert secA["total_L1"]["generalized_eigenvalues"][0] > 0.0
    assert secB["total_L1"]["generalized_eigenvalues"][0] > 0.0


def test_live_feec_comparison_if_bundles_available():
    rgs = os.environ.get("T245_RGS_BUNDLE")
    a13 = os.environ.get("T245_A13_BUNDLE")
    if not (rgs and a13):
        pytest.skip("T245_RGS_BUNDLE and T245_A13_BUNDLE not set")
    res = run_feec_ab_comparison(Path(rgs), Path(a13))
    assert (
        res["sectors"]["A"]["combinatorial_feec"]["curl_to_grad_trace_ratio"]
        > res["sectors"]["B"]["combinatorial_feec"]["curl_to_grad_trace_ratio"]
    )
