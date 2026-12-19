import math

import pytest

from scripts.audits.psu_antitwin_throat_source_requirements import (
    audit,
    canonical_scalar_null_contraction,
    phantom_scalar_null_contraction,
    required_source,
)


def test_ellis_source_requires_negative_radial_null_energy():
    source = required_source(0.0, 2.0)
    assert source["radial_null_contraction"] < 0.0
    assert math.isclose(source["radial_null_contraction"], -1.0 / (16.0 * math.pi))
    assert math.isclose(source["tangential_null_contraction"], 0.0)


def test_canonical_scalar_cannot_supply_required_sign():
    for value in (0.0, 0.1, 1.0, 10.0):
        assert canonical_scalar_null_contraction(value) >= 0.0
        assert phantom_scalar_null_contraction(value) <= 0.0
    assert canonical_scalar_null_contraction(1.0) != phantom_scalar_null_contraction(1.0)


def test_phantom_scalar_reproduces_ellis_radial_null_source():
    for l in (-5.0, -1.0, 0.0, 1.0, 5.0):
        b = 1.7
        derivative = b / (l * l + b * b)
        source = required_source(l, b)
        assert math.isclose(
            phantom_scalar_null_contraction(derivative),
            source["radial_null_contraction"],
            rel_tol=1e-13,
            abs_tol=1e-14,
        )


def test_source_audit_keeps_psu_realization_open():
    result = audit()
    assert result["epistemic_status"]["psu_antitwin_source_realization"] == "OPEN_NO_ACTION_OR_FIELD_EQUATIONS_SPECIFIED"
    assert result["numerical_checks"]["all_checks_pass"] is True
    assert result["throat_values_b_equals_1_G_equals_1"]["radial_null_contraction"] < 0.0


def test_invalid_geometric_scales_rejected():
    with pytest.raises(ValueError):
        required_source(0.0, 0.0)
