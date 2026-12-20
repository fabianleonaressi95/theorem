import unittest
from audits.t281_h3_q6_full_commutant_center import audit

class T281Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = audit()
    def test_commutant_coordinates(self):
        c = self.r["commutant"]
        self.assertEqual(c["dimension"], 120)
        self.assertTrue(c["exact_reconstruction"])
    def test_center_dimension(self):
        z = self.r["center"]
        self.assertEqual(z["dimension"], 10)
        self.assertEqual(sorted(z["class_sizes"]), [1, 1, 12, 12, 12, 12, 15, 15, 20, 20])
    def test_central_projection_and_residual(self):
        z = self.r["center"]
        self.assertGreater(z["central_nonzero_coefficients"], 0)
        self.assertGreater(z["noncentral_residual_nonzero_coefficients"], 0)
        self.assertFalse(z["A_is_central"])

if __name__ == "__main__":
    unittest.main()
