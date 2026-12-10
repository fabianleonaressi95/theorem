"""Exact regression tests for the H4 PSU operator boundary audit."""
import importlib.util
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits"
          / "audit_q6_h4_psu_operator_boundary.py")
SPEC = importlib.util.spec_from_file_location("audit_q6_h4_psu_operator_boundary", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


def test_existing_finite_operator_is_exact_and_equivariant():
    result = AUDIT.compute_certificate()
    assert result["status"] == "EXACT_CERTIFICATE_WITHIN_FINITE_CONSTITUTIVE_MODEL"
    assert result["commutator"]["all_exactly_zero"] is True
    assert result["commutator"]["D4_R"] == [["0", "0", "0"]] * 3
    assert result["commutator"]["D4_S"] == [["0", "0", "0"]] * 3
    assert result["commutator"]["AntiTwin"] == [["0", "0", "0"]] * 3


def test_parity_changing_coupling_is_exactly_zero_in_this_model():
    result = AUDIT.compute_certificate()
    coupling = result["coupling"]
    assert coupling["exact_value"] == 0
    assert coupling["matrix"] == [["0", "0", "0"]] * 3
    assert "not a V6-to-throat" in coupling["scope"]


def test_continuum_operator_is_not_fabricated():
    result = AUDIT.compute_certificate()
    continuum = result["continuum_psu_operator"]
    assert continuum["status"] == "OPEN"
    assert continuum["metric"] is None
    assert continuum["operator_formula"] is None
    assert continuum["G_representation_on_domain_codomain"] is None


def test_geometric_intertwiner_requires_original_arrays_and_basis_alignment():
    result = AUDIT.compute_certificate()
    candidate = result["geometric_intertwiner_candidate"]
    assert candidate["result"].startswith("NOT_RECOMPUTED")
    assert "X_Oh_reconstructed.npy" in candidate["required_inputs"]
    assert "same 188D tangent coordinates" in candidate["direct_commutator_warning"]


def test_h4_is_not_a_hypothesis_of_adiprasito_9_2():
    result = AUDIT.compute_certificate()
    assert result["relationship_to_adiprasito_9_2"]["required_hypothesis"] is False
    assert result["status_table"]["contribution_to_Adiprasito_9_2"] == "NONE"
