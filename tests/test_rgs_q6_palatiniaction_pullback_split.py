"""Regression tests for the sector-resolved Q6 Palatini link derivative."""
import unittest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av


class PalatiniPullbackSplitTests(unittest.TestCase):
    def setUp(self):
        self.cells = (((0, 1, 2, 3), 0),)

    def test_link_variation_splits_into_coframe_and_curvature_sectors(self):
        key = (0, 1)
        for X in q.lorentz_sl2_basis():
            split = av.action_directional_derivative_split(
                varied_link=key, X=X, cells=self.cells)
            direct = av.action_directional_derivative(
                varied_link=key, X=X, cells=self.cells)
            self.assertAlmostEqual(
                split["coframe_sector"] + split["curvature_sector"],
                direct, places=11)
            self.assertAlmostEqual(split["total"], direct, places=11)

    def test_independent_coframe_variation_is_in_coframe_sector(self):
        key = (0, 1)
        direction = q.hermitian_vector((1.0, 0.0, 0.0, 0.0))
        split = av.action_directional_derivative_split(
            varied_coframe=(key, direction), cells=self.cells)
        direct = av.action_directional_derivative(
            varied_coframe=(key, direction), cells=self.cells)
        self.assertAlmostEqual(split["coframe_sector"], direct, places=11)
        self.assertAlmostEqual(split["curvature_sector"], 0.0, places=11)

    def test_full_cell_sum_split_equals_direct_derivative_for_one_link(self):
        key = (0, 1)
        X = q.lorentz_sl2_basis()[0]
        split = av.action_directional_derivative_split(
            varied_link=key, X=X)
        direct = av.action_directional_derivative(
            varied_link=key, X=X)
        self.assertAlmostEqual(split["total"], direct, places=10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
