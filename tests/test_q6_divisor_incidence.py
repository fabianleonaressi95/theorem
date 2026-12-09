from fractions import Fraction

from audits.q6_divisor_incidence import audit_divisor_incidence_inversion, mobius_sieve, weighted_divisor_convolution

def test_mobius_values_exact():
    assert mobius_sieve(15) == [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1]

def test_weighted_divisor_convolution_is_delta_exactly():
    assert weighted_divisor_convolution(1) == Fraction(1, 1)
    for n in range(2, 257):
        assert weighted_divisor_convolution(n) == Fraction(0, 1)

def test_audit_reports_exact_operator_kernel_identity():
    result = audit_divisor_incidence_inversion(512)
    assert result["coefficient_identity_exact"] is True
    assert result["nonzero_coefficients"] == {"1": "1"}
    assert "H_d H_e = H_(de)" in result["kernel_definitions"]["representation"]
