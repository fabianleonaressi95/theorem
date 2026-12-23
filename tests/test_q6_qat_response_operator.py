import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import q6_qat_response_operator as model

def test_response_operator_is_hermitian_and_antipodally_even():
    k = model.response_operator()
    s = model.antipode_matrix()
    assert np.allclose(k, k.conj().T, atol=1e-12)
    assert np.allclose(s @ k, k @ s, atol=1e-10)

def test_response_operator_has_positive_negative_and_kernel_sectors():
    vals = np.linalg.eigvalsh(model.response_operator())
    assert np.sum(vals > model.TOL) == 14
    assert np.sum(vals < -model.TOL) == 14
    assert np.sum(np.abs(vals) <= model.TOL) == 36

def test_operator_expectation_matches_independent_finite_difference():
    result = model.audit()
    rows = {x["state"]: x for x in result["preparations"]}
    for name, fd in result["finite_difference_crosscheck"].items():
        assert abs(rows[name]["susceptibility_from_operator"] - fd) < 1e-8

def test_sign_is_preparation_dependent_in_this_model():
    result = model.audit()
    values = {x["state"]: x["susceptibility_from_operator"] for x in result["preparations"]}
    assert values["cap_uniform"] > 0
    assert values["random_symmetric"] < 0

def test_spectral_contributions_explain_the_sign():
    result = model.audit()
    for row in result["preparations"]:
        expected = row["positive_spectral_contribution"] + row["negative_spectral_contribution"]
        assert abs(expected - row["susceptibility_from_operator"]) < 1e-10
