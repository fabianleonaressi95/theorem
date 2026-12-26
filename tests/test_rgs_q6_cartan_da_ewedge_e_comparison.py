"""Degree-aware tests for the Q6 D_A(E wedge E) / Palatini comparison."""
import pytest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cartan_da_ewedge_e_comparison as audit


def test_covariant_coboundary_has_160_three_cell_values():
    result = c.all_covariant_three_cell_residuals()
    assert len(c.q6_three_cells()) == 160
    assert len(result) == 160
    assert len(c.all_face_wedge_coframes()) == 240


def test_covariant_coboundary_is_gauge_covariant():
    gauge = {
        v: q.mm(q.boost(v % 3, 0.001 * ((v % 5) + 1)),
                q.rotation((v + 1) % 3, 0.001 * ((v % 7) + 1)))
        for v in range(64)
    }
    assert c.gauge_covariance_error(gauge) < 2e-7


def test_analytic_link_derivative_matches_central_difference():
    key, X = (0, 1), q.lorentz_sl2_basis()[0]
    cells = (((0, 1, 2, 3), 0),)
    exact = av.action_directional_derivative_split(
        q.LINKS, q.EDGE_COFRAMES, varied_link=key, X=X, cells=cells)["total"]
    errors = []
    for h in (1e-4, 5e-5, 2.5e-5):
        errors.append(abs(audit.finite_difference_link_derivative(
            q.LINKS, q.EDGE_COFRAMES, key, X, cells, h) - exact))
    assert max(errors) < 2e-6
    assert errors[-1] <= errors[0] * 1.2


def test_comparison_refuses_undefined_cross_degree_residual():
    result = audit.run_comparison()
    assert result["cochain_domain"]["q6_three_cells"] == 160
    assert result["cochain_domain"]["link_covector_components"] == 1152
    assert result["comparison_status"].startswith("NOT_IDENTIFIED")
    assert result["action_link_variation"]["max_abs_fd_error"] < 2e-6
