"""Regression checks for the 2+2 / Palatini sector comparison."""
import math
import unittest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_2_2_pullback_comparison as cmp


class Cubical22PullbackComparisonTests(unittest.TestCase):
    def test_comparison_reports_both_sectors_without_assuming_identity(self):
        result = cmp.compare_2_2_to_curvature_sector(
            varied_link=(0, 1),
            X=q.lorentz_sl2_basis()[0],
            cells=(((0, 1, 2, 3), 0),),
        )
        self.assertEqual(result["cells_compared"], 1)
        for key in (
            "pairing_2_2_holonomy_only",
            "palatini_curvature_sector",
            "curvature_sector_gap",
            "palatini_coframe_transport_sector",
            "palatini_total_link_derivative",
        ):
            self.assertTrue(math.isfinite(result[key]), key)
        self.assertAlmostEqual(
            result["palatini_curvature_sector"]
            + result["palatini_coframe_transport_sector"],
            result["palatini_total_link_derivative"],
            places=10,
        )

    def test_face_log_variation_has_all_240_oriented_faces(self):
        deltaF = cmp.face_log_variation_cochain(
            varied_link=(0, 1), X=q.lorentz_sl2_basis()[0]
        )
        self.assertEqual(len(deltaF), 240)
        self.assertIn((0, 0, 1), deltaF)


if __name__ == "__main__":
    unittest.main(verbosity=2)
