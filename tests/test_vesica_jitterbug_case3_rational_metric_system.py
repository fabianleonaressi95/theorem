"""Exact polynomial-system regression tests (requires the symbolic extra)."""
import numpy as np
import pytest

sp = pytest.importorskip("sympy")

from scripts.derive_vesica_jitterbug_case3_rational_metric_system import (
    build_polynomial_system,
)
from scripts.audit_vesica_jitterbug_case3_rational_spherical import rational_panel_data
from scripts.audit_vesica_jitterbug_case3_line_coordinates import (
    line_coordinate_map, quadratic_metric_matrices,
)


@pytest.fixture(scope="module")
def exact_system():
    return build_polynomial_system()


def test_exact_incidence_chart_and_polynomial_system(exact_system):
    report, equations, symbols = exact_system
    s_c, s_d, y, common_denominator = symbols
    certificate = report["exact_incidence_certificate"]
    assert certificate["A_shape"] == [24, 44]
    assert certificate["B_shape"] == [44, 20]
    assert certificate["A_rank_over_Qsqrt2(s_C,s_D)"] == 24
    assert certificate["B_rank_over_Qsqrt2(s_C,s_D)"] == 20
    assert certificate["A_times_B_identically_zero"] is True
    assert len(equations) == 24
    assert report["coefficient_field"] == "Q"
    assert report["polynomial_system"]["unknown_count"] == 22
    assert report["polynomial_system"]["max_parameter_degree"] == 16
    for equation in equations:
        assert sp.denom(sp.together(equation)) == 1
        assert sp.Poly(equation, s_c, s_d, *y, extension=sp.sqrt(2))


def test_cleared_polynomials_match_numeric_metric_forms(exact_system):
    _report, equations, symbols = exact_system
    s_c, s_d, y, common_denominator = symbols
    sc_value, sd_value = 0.7, 1.3
    y_value = np.linspace(-0.4, 0.7, 20)
    substitutions = {
        s_c: sp.Rational(7, 10),
        s_d: sp.Rational(13, 10),
    }
    substitutions.update({
        y[i]: sp.Rational(str(float(y_value[i]))) for i in range(20)
    })

    data = rational_panel_data(sc_value, sd_value)
    B, _ = line_coordinate_map(data)
    H, _ = quadratic_metric_matrices(data, B)
    denominator_value = float(common_denominator.subs({
        s_c: sc_value, s_d: sd_value
    }))
    scale = denominator_value**2
    scale = 72.0 * denominator_value**2

    for index, equation in enumerate(equations):
        exact_value = float(equation.subs(substitutions).evalf())
        expected = (
            float(y_value @ H[index] @ y_value) - 1.0
        ) * scale
        assert np.isclose(exact_value, expected, rtol=2e-11, atol=2e-8)
