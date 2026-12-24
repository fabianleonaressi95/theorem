import unittest

from audits.q6_spin4_left_right_audit import run_audit


class Spin4LeftRightAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_exact_q8_product_spin4_image(self):
        self.assertEqual(self.result["q8_order"], 8)
        self.assertEqual(self.result["product_order"], 64)
        self.assertEqual(self.result["diagonal_kernel_order"], 2)
        self.assertEqual(self.result["spin4_image_order"], 32)

    def test_left_right_actions_commute_and_intersect_centrally(self):
        self.assertTrue(self.result["left_right_commute"])
        self.assertEqual(self.result["left_right_intersection_order"], 2)
        self.assertTrue(self.result["all_image_determinants_plus_one"])
        self.assertTrue(self.result["closure"])


if __name__ == "__main__":
    unittest.main()
