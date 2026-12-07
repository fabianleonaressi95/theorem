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


def _sector(ref, eigenvalue):
    for s in ref["sectors"]:
        if abs(s["eigenvalue"] - eigenvalue) < 1e-6:
            return s
    raise AssertionError(f"eigenspace {eigenvalue} not found")


def test_all_eigenspaces_covered(result):
    # 11 distinct eigenvalues, 192 total multiplicity
    ref = result["refinements"][0]
    assert len(ref["sectors"]) == result["eigenspace_count"] == 11
    assert sum(s["dim"] for s in ref["sectors"]) == 192


def test_exact_sector_isotropic_n2(result):
    s = _sector(result["refinements"][0], 12.0 / 7.0)
    assert s["dim"] == 6 and s["sector"] == "exact"
    w = np.array(s["B_eigenvalues"])
    assert np.ptp(w) < 1e-10
    assert abs(w[0] - 243.0 / 140.0) < 1e-10


def test_coexact_sector_vanishes_n2(result):
    s = _sector(result["refinements"][0], 24.0 / 13.0)
    assert s["dim"] == 15 and s["sector"] == "coexact"
    w = np.array(s["B_eigenvalues"])
    assert np.max(np.abs(w)) < 1e-12
    assert abs(s["B_trace"]) < 1e-10


def test_G_preserves_hodge_splitting(result):
    ref = result["refinements"][0]
    assert ref["G_A1_commutator_norm"] < 1e-8


def test_unsigned_aut_breaks_oriented_complex(result):
    # The oriented incidence breaks unsigned Aut(Q6) covariance --
    # this is EXPECTED, not a bug: M1 is invariant but A1 is not.
    assert ref["G_H1_commutator_norm"] < 1e-8


def test_unsigned_aut_breaks_oriented_complex(result):
    # Pure edge permutations are a negative control: the oriented
    # cochain action requires the incidence-induced signs.
    ref = result["refinements"][0]
    assert ref["unsigned_aut_covariance_max_norm"] > 1.0


def test_signed_covariance_holds(result):
    # G_n is covariant under each constructed signed generator on
    # edges. This test does not certify that the lifts form a true
    # representation of Aut(Q6), or a Bose-Mesner algebra.
    # edges. The exact group presentation is audited separately; no
    # Bose-Mesner algebra is claimed.
    ref = result["refinements"][0]
    assert ref["signed_covariance_max"] < 1e-8
    assert len(ref["signed_covariance_generators"]) == 11
