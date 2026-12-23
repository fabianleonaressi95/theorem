import unittest

from audits.t281_h3_q6_full_commutant import audit


class T281FullCommutantTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_full_commutant_reconstruction(self):
        item = self.result["right_convolution_coefficients"]
        self.assertEqual(item["count"], 120)
        self.assertTrue(item["reconstruction_exact"])

    def test_central_noncentral_decomposition(self):
        item = self.result["conjugacy_center"]
        self.assertGreater(item["class_count"], 0)
        self.assertTrue(item["noncentral_residual_nonzero"])
        self.assertFalse(item["A_is_central"])

    def test_central_projection_rank_test_is_reported(self):
        item = self.result["operator_comparison"]
        self.assertEqual(item["rank_span_I_L_L2"], 3)
        self.assertIn(item["rank_span_I_L_L2_B"], (3, 4))
        self.assertTrue(item["central_projection_commutes_with_L"])


if __name__ == "__main__":
    unittest.main()
