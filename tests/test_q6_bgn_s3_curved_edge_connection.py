import unittest

from scripts.audits.q6_bgn_s3_curved_edge_connection import audit


class TestBGNS3CurvedEdgeConnection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_s3_generators_and_quotient_descent(self):
        r = self.result
        self.assertEqual(r["quotient_dimension"], 21)
        self.assertEqual(r["R_order"], 3)
        self.assertEqual(r["S_order"], 2)
        self.assertTrue(r["SRS_equals_R_inverse"])
        self.assertEqual(
            r["quotient_invariance_intertwining"],
            "O T_p = M_p O (EXACT)",
        )

    def test_nonzero_square_curvature(self):
        r = self.result
        self.assertEqual(r["plaquette_holonomy_order"], 3)
        self.assertGreater(r["curvature_defect_rank"], 0)
        self.assertGreater(r["noncommuting_transport_defect_rank"], 0)
        self.assertEqual(r["status"], "EXACT_NONFLAT_DISCRETE_EDGE_CONNECTION")

    def test_scope_is_not_a_face_poset_local_system(self):
        r = self.result
        self.assertIn("1-skeleton connection only", r["scope"])
        self.assertIn("not a physically derived connection", r["scope"])


if __name__ == "__main__":
    unittest.main()
