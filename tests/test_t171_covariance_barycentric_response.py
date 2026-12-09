import unittest
import numpy as np

from scripts.audit_t171_covariance_barycentric_response import audit


class TestT171CovarianceBarycentricResponse(unittest.TestCase):
    def test_all_finite_difference_identities(self):
        result = audit()
        self.assertLess(result["gradient_log_partition_error"], 2e-8)
        self.assertLess(result["hessian_log_partition_error"], 2e-4)
        self.assertLess(result["affine_response_error"], 2e-8)
        self.assertLess(result["moving_configuration_error"], 2e-8)

    def test_covariance_positive_semidefinite_and_bounded(self):
        result = audit()
        self.assertGreater(result["minimum_covariance_eigenvalue"], -1e-12)
        self.assertTrue(result["diameter_bound_holds"])


if __name__ == "__main__":
    unittest.main()
