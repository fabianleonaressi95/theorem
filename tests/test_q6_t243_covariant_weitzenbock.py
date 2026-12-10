import unittest

from audits.q6_t243_covariant_weitzenbock import audit


class T243CovariantWeitzenboeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_covariance_support_geometry_is_exact(self):
        self.assertEqual(self.result["surface_f_vector"], [20, 90, 60])
        self.assertEqual(self.result["link_landmarks_per_vertex"], 9)
        self.assertEqual(self.result["local_covariance_ranks"], [4] * 20)
        self.assertEqual(self.result["local_covariance_kernel_dimensions"], [2] * 20)
        self.assertEqual(
            self.result["adjacent_support_join_ranks"], {5: 90}
        )
        self.assertEqual(
            self.result["adjacent_support_intersection_dimensions"], {3: 90}
        )

    def test_exact_hodge_baseline(self):
        self.assertTrue(self.result["D1D0_zero"])
        self.assertEqual(self.result["rank_D0"], 19)
        self.assertEqual(self.result["rank_D1"], 60)
        self.assertEqual(self.result["hodge_1_laplacian_shape"], [90, 90])
        self.assertEqual(self.result["hodge_1_laplacian_rank"], 79)
        self.assertEqual(self.result["hodge_1_harmonic_dimension"], 11)

    def test_no_false_weitzenboeck_claim(self):
        self.assertTrue(self.result["connection_status"].startswith("OPEN"))
        self.assertTrue(self.result["weitzenboeck_status"].startswith("OPEN"))


if __name__ == "__main__":
    unittest.main()
