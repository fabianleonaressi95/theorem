"""Regression test for T177: FEEC energy excess is sector-isotropic."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_feec_energy_excess_spectra import run


@pytest.fixture(scope="module")
def result():
    return run(n_values=(2,))


def test_eigenspace_dims(result):
    dims = result["eigenspace_dims"]
    assert dims["exact_12_7"] == 6
    assert dims["coexact_24_13"] == 15


def test_exact_sector_isotropic_n2(result):
    ref = result["refinements"][0]
    w = np.array(ref["B_ex_eigenvalues"])
    assert np.ptp(w) < 1e-10          # all six eigenvalues equal
    assert abs(w[0] - 243.0 / 140.0) < 1e-10


def test_coexact_sector_vanishes_n2(result):
    ref = result["refinements"][0]
    w = np.array(ref["B_coexact_eigenvalues"])
    assert np.max(np.abs(w)) < 1e-12
    assert abs(ref["B_coexact_trace"]) < 1e-10


def test_cross_block_decouples(result):
    ref = result["refinements"][0]
    assert ref["cross_block_frobenius"] < 1e-10
