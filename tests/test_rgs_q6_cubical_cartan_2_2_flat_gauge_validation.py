"""Regression tests for flat-background and finite-gauge matched assembly."""
import pytest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_2_2_flat_gauge_validation as fg


def test_matched_identity_on_flat_identity_link_background():
    key = (0, 1)
    cells = (((0, 1, 2, 3), 0),)
    result = fg._matched(
        fg.flat_links(), q.EDGE_COFRAMES, key,
        q.lorentz_sl2_basis()[0], cells)
    assert result["absolute_residual"] <= 1e-10


def test_matched_scalar_is_finite_gauge_invariant_on_one_cell():
    gauge = fg.finite_gauge()
    links = q.gauge_transform_links(q.LINKS, gauge)
    edges = q.gauge_transform_coframe(q.EDGE_COFRAMES, gauge)
    key = (0, 1)
    X = q.lorentz_sl2_basis()[0]
    Xp = q.mm(q.mm(gauge[key[0]], X), q.inv(gauge[key[0]]))
    cells = (((0, 1, 2, 3), 0),)
    before = fg._matched(q.LINKS, q.EDGE_COFRAMES, key, X, cells)
    after = fg._matched(links, edges, key, Xp, cells)
    assert after["pairing"] == pytest.approx(before["pairing"], abs=1e-9)
    assert after["palatini_curvature_sector"] == pytest.approx(
        before["palatini_curvature_sector"], abs=1e-9)
    assert after["absolute_residual"] <= 1e-9
