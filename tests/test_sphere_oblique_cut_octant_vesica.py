import unittest
from scripts.sphere_oblique_cut_octant_vesica import solve

class TestObliqueCutOctants(unittest.TestCase):
    def test_both_rims_cross_at_least_four_octants(self):
        result = solve()
        self.assertGreaterEqual(len(result["fixed_rim_octants"]), 4)
        self.assertGreaterEqual(len(result["moved_rim_octants"]), 4)
        self.assertTrue(result["octant_coverage_pass"])

    def test_generic_oblique_great_circle_visits_six_octants(self):
        result = solve(hinge_angle=0.0)
        self.assertEqual(len(result["fixed_rim_octants"]), 6)
        self.assertEqual(len(result["moved_rim_octants"]), 6)
        self.assertTrue(all(len(label) == 3 for label in result["fixed_rim_octants"]))

    def test_hinge_preserves_two_true_three_dimensional_contacts(self):
        result = solve()
        self.assertEqual(len(result["exact_3d_hinge_contacts"]), 2)
        for contact in result["exact_3d_hinge_contacts"]:
            self.assertLess(contact["spatial_gap"], 1e-10)

    def test_projected_and_spatial_residuals_are_both_reported(self):
        result = solve()
        for hit in result["hits"]:
            self.assertIn("projected_residual", hit)
            self.assertIn("spatial_rim_gap", hit)

if __name__ == "__main__":
    unittest.main()
