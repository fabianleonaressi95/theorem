"""Regression tests for the rational Case-3 spherical parameterization."""
import numpy as np
import pytest

from scripts.audit_vesica_jitterbug_case3_rational_spherical import (
    audit, four_bar_nodes, rational_configuration,
)
from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    configuration, GRAPH_EDGES, COS_BAR,
)


@pytest.mark.parametrize("theta", [0.35, 0.7, 1.2446686345053117, 2.0943951023931953, 2.2])
def test_rational_four_bar_matches_existing_branch(theta):
    t = np.tan(theta / 2.0)
    rational = np.asarray(four_bar_nodes(t))
    trigonometric = configuration(theta, theta)
    assert np.allclose(rational, trigonometric, atol=2e-14, rtol=2e-14)


@pytest.mark.parametrize("t", [0.1, 0.3, 0.7, 1.0, 1.8, 3.0])
def test_rational_four_bar_is_exactly_unit_and_equal_bar(t):
    a, b, c, d = four_bar_nodes(t)
    for point in (a, b, c, d):
        assert np.isclose(point @ point, 1.0, atol=2e-14)
    for left, right in ((a, b), (a, c), (c, d), (d, b)):
        assert np.isclose(left @ right, COS_BAR, atol=2e-14)


def test_independent_rational_quadrilaterals_satisfy_all_graph_bars():
    for tc, td in ((0.2, 0.4), (0.7, 1.3), (1.0, 1.0), (1.8, 0.6)):
        points = rational_configuration(tc, td)
        for i, j in GRAPH_EDGES:
            assert np.isclose(points[i] @ points[j], COS_BAR, atol=2e-14)


def test_rational_audit_passes():
    assert audit(samples=9)["status"] == "PASS"


@pytest.mark.parametrize("bad_t", [0.0, -0.1, np.inf, np.nan])
def test_invalid_stereographic_parameters_are_rejected(bad_t):
    with pytest.raises(ValueError):
        four_bar_nodes(bad_t)
