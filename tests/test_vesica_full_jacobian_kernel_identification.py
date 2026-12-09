import unittest

from scripts.audit_vesica_full_jacobian_kernel_identification import audit, audit_sample


class FullJacobianKernelIdentificationTests(unittest.TestCase):
    def test_kernel_is_exactly_se3_plus_stachel_at_samples(self):
        for t in (0.25, 0.3819660112501051, 0.5, 0.6180339887498949, 0.75):
            result = audit_sample(t)
            self.assertEqual(result["rank"], 113, msg=str(result))
            self.assertEqual(result["nullity"], 7, msg=str(result))
            self.assertEqual(result["expected_generator_rank"], 7, msg=str(result))
            self.assertEqual(result["numerical_kernel_rank"], 7, msg=str(result))
            self.assertGreater(result["minimum_principal_cosine"], 1.0 - 2e-5)
            self.assertLess(result["normalized_projector_frobenius_defect"], 2e-5)
            self.assertTrue(result["identifies_kernel_as_SE3_plus_Stachel"])

    def test_aggregate_audit(self):
        self.assertEqual(audit()["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
