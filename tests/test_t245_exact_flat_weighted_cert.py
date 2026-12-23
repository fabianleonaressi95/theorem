"""Test exact symbolic certificate D1_fw @ D0_fw == 0."""
from scripts.audits.t245_exact_flat_weighted_cert import exact_flat_weighted_certificate


def test_exact_flat_weighted_certificate():
    res = exact_flat_weighted_certificate()
    assert res["epistemic_status"] == "EXACT_CERTIFICATE"
    assert res["is_zero_exact"] is True
    assert res["matrix_shape"] == [240, 64]
