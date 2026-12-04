"""Regression tests for the exact/interval Case-3 obstruction certificate."""
import unittest

from scripts.certify_vesica_jitterbug_case3_second_order_interval import certify


class Case3SecondOrderIntervalCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = certify()

    def test_exact_configuration_and_internal_tangent(self):
        self.assertEqual(self.report["status"], "PASS")
        self.assertTrue(all(self.report["exact_checks"].values()))
        self.assertTrue(self.report["interval_certificates"]["Jv_interval_components_contain_zero"])

    def test_interval_minors_certify_rank_gap(self):
        cert = self.report["interval_certificates"]
        self.assertEqual(cert["jacobian_minor_shape"], [113, 113])
        self.assertEqual(cert["augmented_minor_shape"], [114, 114])
        self.assertTrue(cert["jacobian_minor_excludes_zero"])
        self.assertTrue(cert["augmented_minor_excludes_zero"])
        self.assertGreater(cert["jacobian_minimum_pivot_abs_lower_bound"], 0)
        self.assertGreater(cert["augmented_minimum_pivot_abs_lower_bound"], 0)

    def test_second_order_acceleration_is_incompatible(self):
        conclusion = self.report["rank_conclusion"]
        self.assertEqual(conclusion["rank_J"], 113)
        self.assertGreaterEqual(conclusion["rank_augmented_J_H_at_least"], 114)
        self.assertTrue(conclusion["H_not_in_column_space_J"])
        self.assertFalse(conclusion["second_order_acceleration_exists"])


if __name__ == "__main__":
    unittest.main()
