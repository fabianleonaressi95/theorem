import unittest
from scripts.sphere_oblique_cut_octant_vesica import solve

class TestObliqueCutOctants(unittest.TestCase):
    def test_both_rims_cross_at_least_four_octants(self):
        result = solve()
        self.assertGreaterEqual(len(result["fixed_rim_octants"]), 4)
        self.assertGreaterEqual(len(result["moved_rim_octants"]), 4)
        self.assertTrue(result["octant_coverage_pass"])

    def test_oblique_cut_is_not_equatorial_boundary_case(self):
        result = solve(cut_normal=(1,1,1))
        self.assertNotIn("z=0 boundary-only", result["fixed_rim_octants"])

    def test_projection_and_spatial_gap_are_both_reported(self):
        result = solve()
        for hit in result["hits"]:
            self.assertIn("projected_residual", hit)
            self.assertIn("spatial_rim_gap", hit)

if __name__ == "__main__":
    unittest.main()
