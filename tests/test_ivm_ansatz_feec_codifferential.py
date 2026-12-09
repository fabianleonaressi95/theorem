import numpy as np
import pytest
from scripts.audit_ivm_ansatz_feec_codifferential import coefficient_intertwining_feasibility, q6_refinement_codifferential_baseline

def test_nonzero_cochain_solution_is_not_confused_with_zero_mapping_kernel():
    # C maps coefficients to cochains; B1 denotes the Hodge energy operator.
    R=np.array([[1.,0.]])
    B=np.array([[0.,0.],[1.,0.]])
    out=coefficient_intertwining_feasibility(R,B,rtol=1e-12)
    assert out["coefficient_nullity_satisfying_RC_zero"] == 2
    assert out["coefficient_nullity_mapping_to_zero_cochain"] == 1
    assert out["nonzero_cochain_solution_dimension"] == 1
    assert out["nonzero_cochain_solution_exists"]

def test_incompatible_coefficient_subspace_has_no_nonzero_solution():
    out=coefficient_intertwining_feasibility(np.array([[1.,0.]]),np.array([[1.],[0.]]),rtol=1e-12)
    assert not out["nonzero_cochain_solution_exists"]
    assert out["nonzero_cochain_solution_dimension"] == 0

def test_invalid_shapes_and_nonfinite_data_are_rejected():
    with pytest.raises(ValueError): coefficient_intertwining_feasibility(np.zeros((2,3)),np.zeros((2,1)))
    with pytest.raises(ValueError): coefficient_intertwining_feasibility(np.array([[np.nan]]),np.ones((1,1)))

def test_existing_q6_refinement_strong_and_projected_baselines():
    out=q6_refinement_codifferential_baseline()
    assert out["strong_R_relative_defect"] > 1.0
    assert out["projected_R_relative_defect"] < 1e-8
    assert out["exact_energy_excess_frobenius"] > 0.0