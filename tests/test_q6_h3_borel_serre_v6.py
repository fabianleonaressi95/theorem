"""Regression tests for the H3 canonical Borel fibration."""
import importlib.util
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits"
          / "audit_q6_h3_borel_serre_v6.py")
SPEC = importlib.util.spec_from_file_location("audit_q6_h3_borel_serre_v6", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


def test_fibration_data_are_explicit():
    result = AUDIT.compute_certificate()
    fibration = result["fibration"]
    assert fibration["fiber"] == "F=T6=(S1)^6"
    assert fibration["base"] == "B=BG, the classifying space of the finite group G"
    assert fibration["total_space"] == "E=EG x_G T6"
    assert fibration["is_fibration"] is True
    assert fibration["structure_group"].endswith("order 4608")


def test_both_action_conventions_have_zero_e2_page():
    result = AUDIT.compute_certificate()
    assert set(result["action_conventions"]) == {
        "signed_reflections", "flip_translations_trivial_on_H1"
    }
    for data in result["action_conventions"].values():
        assert data["E2_p0_dimensions_q0_to_q6"] == [0] * 7
        assert data["E2_positive_p_columns"] == "0 for every p>0 and q"
        assert data["E_infinity"] == "zero in every bidegree"


def test_no_differentials_transgressions_or_extensions():
    result = AUDIT.compute_certificate()
    ss = result["spectral_sequence"]
    assert ss["differentials"].startswith("d_r:")
    assert ss["extensions"] == "none; every associated-graded term is zero"
    assert ss["abutment"] == "H_G^n(T6;V6)=0 for all n"


def test_serre_construction_does_not_close_adiprasito_metro():
    result = AUDIT.compute_certificate()
    relation = result["relation_to_adiprasito_9_2"]
    assert relation["theorem_9_2_requires_this_fibration"] is False
    assert "cannot certify metro conditions" in relation["conclusion"]


def test_source_action_convention_remains_flagged():
    result = AUDIT.compute_certificate()
    assert "T212's source convention must still be resolved" in result["scope_warning"]
