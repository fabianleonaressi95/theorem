import numpy as np

from scripts.audit_q6_feec_excess_symmetry import excess_symmetry_audit


def test_q6_feec_excess_is_equivariant_under_cube_generators():
    result = excess_symmetry_audit(n_values=(2,))
    assert result["restricted_representation_commutant_dimension"] >= 2
    assert len(result["generator_checks"]) == 11
    for item in result["generator_checks"]:
        assert item["orthogonality_defect"] < 1e-7
        assert item["cluster_leakage"] < 1e-7
    row = result["rows"][0]
    assert np.isfinite(row["max_generator_equivariance_defect"])
    assert row["max_generator_equivariance_defect"] < 1e-7
    assert row["inter_cluster_coupling_relative"] < 1e-7
    for block in row["triplet_blocks"]:
        assert block["scalar_block_defect_relative"] < 1e-7
