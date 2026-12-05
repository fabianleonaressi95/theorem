import unittest

from scripts.audit_vesica_jitterbug_mt_endpoint_rank import audit


class MTEndpointRankTests(unittest.TestCase):
    def test_labelled_one_sided_endpoint_is_assembled_and_ranked(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["endpoint"], "M_T, lambda=1/2")
        self.assertEqual(report["panel_count_labelled"], 8)
        self.assertEqual(report["distinct_panel_geometries"], 4)
        self.assertEqual(report["joint_count_labelled"], 12)
        self.assertEqual(report["distinct_joint_points"], 6)
        self.assertEqual(report["joints_per_coincident_point"], [2])
        self.assertEqual(report["jacobian_shape"], [120, 120])
        self.assertEqual(report["global_SE3_rank"], 6)
        self.assertEqual(report["quotient_dimension"], 114)
        self.assertEqual(report["quotient_jacobian_rank"] + report["internal_nullity_labelled_limit"], 114)
        self.assertEqual(report["full_jacobian_rank"] + report["full_nullity"], 120)


if __name__ == "__main__":
    unittest.main()
