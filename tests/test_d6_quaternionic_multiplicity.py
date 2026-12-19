import numpy as np
import pytest
from audits.d6_quaternionic_multiplicity import commutant_dimension,common_d6_fixed_vector,d6_lifted_generators,multiplicity_complex_structure,run_audit,sigma_matrix

def test_real_complex_structure_requires_even_multiplicity():
    j=multiplicity_complex_structure(2)
    assert np.allclose(j@j,-np.eye(2))
    with pytest.raises(ValueError): multiplicity_complex_structure(1)

def test_antiunitary_square_minus_identity():
    a=sigma_matrix(2)
    assert np.allclose(a@np.conjugate(a),-np.eye(12))

def test_full_lifted_d6_commutes():
    a=sigma_matrix(2); r,s=d6_lifted_generators(2)
    assert np.allclose(a@np.conjugate(r),r@a)
    assert np.allclose(a@np.conjugate(s),s@a)

def test_trivial_d6_line():
    v=common_d6_fixed_vector(); r,s=d6_lifted_generators(1)
    assert np.allclose(r@v,v) and np.allclose(s@v,v)

def test_commutant_dimension_is_sixteen():
    assert commutant_dimension(2)==16

def test_full_audit():
    result=run_audit(samples=24)
    assert result["status"]=="PASS"
    assert result["epistemic_status"]["old_tau_sheet_exchange_intertwiner"]=="STILL_PROVED_IMPOSSIBLE"
