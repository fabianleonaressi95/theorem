#!/usr/bin/env python3
"""Tests for the Q6 spectral-sector audit and exact rational certification.

Certifies the multiplicity-corrected picture:
  - lambda = 12/7 eigenspace has dimension 6 (not a triplet), is purely
    in the gradient channel, and carries ||d0^T M1 psi||^2 = 5 = l0(1)
    for EVERY unit vector in the space (basis-independent).
  - lambda = 24/13 eigenspace has dimension 15, purely curl/Kirchhoff.
  - parity under the signed antipode is uniform on each full eigenspace.
  - vertex sectors V_k (dim C(6,k)) have exact closed forms
    m0(k) = (2(8-k)^2+7)/36,  l0(k) = k(17-2k)/3,  mu = l0/m0,
    verified in exact rational arithmetic by the certification script.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_spectral_sectors import run as run_numeric
from scripts.audit_q6_sector_exact_certification import run as run_exact


def test_vertex_sector_closed_forms_numeric():
    d = run_numeric()
    secs = {s["k"]: s for s in d["vertex_sectors"]}
    assert sorted(secs) == list(range(7))
    for k, s in secs.items():
        assert s["mult"] == int(__import__("math").comb(6, k))
        assert s["m0_closed_form_err"] < 1e-10, (k, s)
        assert s["l0_closed_form_err"] < 1e-10, (k, s)
    # the two key values
    assert abs(secs[1]["l0"] - 5.0) < 1e-9
    assert abs(secs[1]["mu"] - 12.0 / 7.0) < 1e-9


def test_eigenspace_multiplicities_and_channels():
    d = run_numeric()
    assert d["edge_eigenvalue_12_7"]["multiplicity"] == 6
    assert d["edge_eigenvalue_24_13"]["multiplicity"] == 15
    chA = d["channel_12_7"]
    chB = d["channel_24_13"]
    # pure channels on the FULL eigenspaces
    assert chA["E_curl_total"] < 1e-20
    assert chA["max_d1_entry"] < 1e-10
    assert chB["E_gradient_total"] < 1e-20
    assert chB["mean_divergence_sq"] < 1e-20


def test_sqrt5_is_basis_independent():
    d = run_numeric()
    samples = d["divergence_sq_samples_12_7"]
    assert all(abs(s - 5.0) < 1e-9 for s in samples)
    assert abs(d["predicted_l0_k1"] - 5.0) < 1e-9


def test_parity_uniform_on_full_eigenspaces():
    d = run_numeric()
    # parity_split reports eigenvalues of (-P_signed): the gradient
    # sector has P_signed = -1 uniformly (reported "even" under -P),
    # the curl sector has P_signed = +1 uniformly (reported "odd").
    assert d["parity_12_7"]["n_even"] == 6 and d["parity_12_7"]["n_odd"] == 0
    assert d["parity_24_13"]["n_odd"] == 15 and d["parity_24_13"]["n_even"] == 0
    # cluster traces are w.r.t. P_signed itself: -6 and +15
    tr = {round(cl["lambda"], 6): cl["parity_trace"]
          for cl in d["low_eigenvalue_parity_clusters"]}
    assert abs(tr[round(12 / 7, 6)] + 6) < 1e-6
    assert abs(tr[round(24 / 13, 6)] - 15) < 1e-6


def test_m1_projection_concentrated_on_top_level():
    d = run_numeric()
    proj = d["M1_projection_weights_12_7"]
    # essentially all weight on the maximum M1 eigenvalue 5/2
    assert proj["5/2"] > 14.9
    assert proj["7/6"] < 1e-20  # the 2/(7/6) chain is NOT the mechanism


def test_exact_rational_certification():
    d = run_exact()
    assert d["all_closed_forms_exact"]
    assert d["all_scalar_on_sectors"]
    secs = {int(s["k"]): s for s in d["sectors"]}
    assert secs[1]["l0"] == "5"
    assert secs[1]["mu"] == "12/7"
    assert secs[1]["m0"] == "35/12"
    assert secs[0]["m0"] == "15/4"
    assert secs[6]["m0"] == "5/12"
    assert secs[3]["l0"] == "11"


def test_adjacency_polynomial_identities():
    d = run_numeric()
    ids = d["adjacency_polynomial_identities"]
    assert ids["M0_equals_(A^2+20A+114I)/72_max_abs_err"] < 1e-10
    assert ids["L0_equals_(-A^2-5A+66I)/6_max_abs_err"] < 1e-10
