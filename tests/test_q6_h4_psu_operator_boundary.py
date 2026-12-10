"""Regression tests for the H4 finite model and original-array transport audit."""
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


def test_original_repository_arrays_are_loaded_and_cross_checked():
    result = AUDIT.compute_certificate()["original_data"]
    assert result["status"] == "EXACT_NUMERICAL_CERTIFICATE_WITH_ORIGINAL_REPOSITORY_ARRAYS"
    assert result["shapes"]["X_Oh_reconstructed"] == [64, 3]
    assert result["shapes"]["Q_tangent"] == [192, 188]
    assert result["shapes"]["K0"] == [188, 188]
    assert result["array_identity_checks"]["K0_npy_matches_canonical_npz_exactly"]
    assert result["array_identity_checks"]["P_G_npy_matches_canonical_npz_exactly"]
    assert result["array_identity_checks"]["X_csv_matches_canonical_npz"]


def test_geometric_intertwiner_and_transported_operator_replay():
    original = AUDIT.compute_certificate()["original_data"]
    r = original["residuals"]
    assert r["geometric_intertwiner_R_A_minus_A_Pi_fro"] < 1e-8
    assert r["W_orthogonality_fro"] < 1e-8
    assert r["K_geo_archive_vs_WtK0W_fro"] < 1e-8
    assert r["P_G_transport_vs_AAt_fro"] < 1e-8
    assert r["transported_K_geo_commutator_fro"] < 1e-8
    assert r["transported_kernel_Kgeo_A_fro"] < 1e-8
    assert r["K_geo_spectrum_max_abs_difference"] < 1e-8
    assert r["K_geo_AntiTwin_parity_changing_block_fro"] < 1e-8


def test_raw_commutator_is_not_mislabelled_as_basis_independent():
    original = AUDIT.compute_certificate()["original_data"]
    assert original["raw_coordinate_diagnostic"]["status"].startswith("CONDITIONAL_ONLY")
    assert original["basis_transport"]["status"].startswith("CONSTRUCTED_ORTHOGONAL_BASIS_TRANSPORT")


def test_continuum_operator_is_not_fabricated():
    result = AUDIT.compute_certificate()
    continuum = result["continuum_psu_operator"]
    assert continuum["status"] == "OPEN"
    assert continuum["metric"] is None
    assert continuum["operator_formula"] is None
    assert continuum["G_representation_on_domain_codomain"] is None


def test_h4_is_not_a_hypothesis_of_adiprasito_9_2():
    result = AUDIT.compute_certificate()
    assert result["relationship_to_adiprasito_9_2"]["required_hypothesis"] is False
    assert result["status_table"]["contribution_to_Adiprasito_9_2"] == "NONE"


def test_reproducibility_summary_preserves_structured_radial_spin_transport():
    result = AUDIT.compute_certificate()
    summary = AUDIT.reproducibility_summary(result)
    radial = summary["radial_spin_transport"]
    assert isinstance(radial, dict)
    assert radial["status"] == "NUMERICALLY_VERIFIED_FOR_DECLARED_KERRLIKE_METRIC_AND_RADIAL_PATH"
    assert radial["source"] == "research/PSU_KERRLIKE_RADIAL_SPIN_CONNECTION_2026-12-07.md"
    assert radial["operator"].startswith("nabla_ell^spin")
    assert "Hermitian hopping block" in radial["interface_block"] and "not unitary" in radial["interface_block"]


def test_repository_kerrlike_radial_spin_transporter_and_interface_block():
    result = AUDIT.compute_radial_spin_transport()
    assert result["status"].startswith("NUMERICALLY_VERIFIED")
    assert result["Clifford_and_path_checks"]["Clifford_relation_max_fro"] < 1e-12
    assert result["Clifford_and_path_checks"]["commutator_gamma03_gamma12_fro"] < 1e-12
    assert result["spin_transporter"]["inverse_residual_fro"] < 1e-12
    assert abs(result["spin_transporter"]["determinant"]["real"] - 1.0) < 1e-10
    assert result["two_sheet_interface_block"]["hermiticity_residual_fro"] < 1e-12
    assert result["two_sheet_interface_block"]["anticommutator_with_sheet_grading_residual_fro"] < 1e-12
    assert result["two_sheet_interface_block"]["scalar_coupling_matrix_element"].startswith("OPEN")
