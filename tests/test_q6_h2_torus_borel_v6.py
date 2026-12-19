"""Exact regression tests for T6 Borel cohomology with V6 coefficients."""
import importlib.util
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits"
          / "audit_q6_h2_torus_borel_v6.py")
SPEC = importlib.util.spec_from_file_location("audit_q6_h2_torus_borel_v6", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


def test_exact_v6_character_and_self_duality():
    result = AUDIT.compute_certificate()
    assert result["V6_character_norm_numerator"] == 4608
    assert result["V6_character_norm_denominator"] == 4608
    assert result["V6_self_dual_character_checked"] is True


def test_all_torus_degrees_vanish_for_both_action_conventions():
    result = AUDIT.compute_certificate()
    for convention in result["action_convention_audit"].values():
        assert convention["V6_multiplicities_in_Hk_T6"] == [0] * 7
        assert convention["invariant_character_inner_product_numerators"] == [0] * 7


def test_borel_spectral_sequence_is_zero():
    result = AUDIT.compute_certificate()
    assert result["rational_borel_cohomology"]["H_G^k(T6;V6)"] == [0] * 7
    assert result["rational_borel_cohomology"]["spectral_sequence"] == "E2 is zero in every bidegree; E-infinity is zero"


def test_action_convention_discrepancy_is_recorded():
    result = AUDIT.compute_certificate()
    assert "convention mismatch" in result["scope_warning"]
