import unittest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as a


class AnalyticCartanVariationTests(unittest.TestCase):
    cells = (q.q6_four_cells()[0],)
    def test_link_derivative_matches_step_sweep(self):
        key = next(iter(q.LINKS))
        X = q.lorentz_sl2_basis()[0]
        exact = a.action_directional_derivative(
            varied_link=key, X=X, cells=self.cells)
        errors = []
        for h in (2e-4, 1e-4, 5e-5):
            plus = q.perturb_link_values(q.LINKS, key, X, h)
            minus = q.perturb_link_values(q.LINKS, key, X, -h)
            numeric = (a.action_value_on_cells(plus, q.EDGE_COFRAMES, self.cells)
                       - a.action_value_on_cells(minus, q.EDGE_COFRAMES, self.cells)) / (2*h)
            errors.append(abs(exact - numeric))
        self.assertLess(errors[-1], 2e-5)
        self.assertLess(errors[-1], errors[0] + 1e-10)

    def test_coframe_derivative_matches_step_sweep(self):
        key = next(iter(q.EDGE_COFRAMES))
        direction = q.hermitian_vector((1.0, 0.0, 0.0, 0.0))
        exact = a.action_directional_derivative(
            varied_coframe=(key, direction), cells=self.cells)
        errors = []
        for h in (1e-4, 5e-5):
            plus = dict(q.EDGE_COFRAMES)
            minus = dict(q.EDGE_COFRAMES)
            plus[key] = q.madd(plus[key], q.mscale(h, direction))
            minus[key] = q.msub(minus[key], q.mscale(h, direction))
            numeric = (a.action_value_on_cells(q.LINKS, plus, self.cells)
                       - a.action_value_on_cells(q.LINKS, minus, self.cells)) / (2*h)
            errors.append(abs(exact - numeric))
        self.assertLess(errors[-1], 2e-7)

    def test_link_gradient_gauge_covariance(self):
        residual, before, after = a.gauge_covariance_residual(cells=self.cells)
        self.assertTrue(abs(before) > 1e-12)
        self.assertLess(residual, 2e-6)

    def test_vertex_noether_identity(self):
        # Local infinitesimal gauge orbit: six incident links and their
        # source-based coframes, differentiated analytically.
        residual = a.infinitesimal_gauge_orbit_derivative(vertex=1, cells=self.cells)
        self.assertLess(abs(residual), 2e-6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
