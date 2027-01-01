import unittest
from scripts.audit_q6_binocular_discrete_fano_transport import audit, bianchi_certificate


class TestQ6BinocularDiscreteFanoTransport(unittest.TestCase):
    def test_exact_gauge_covariance_certificate(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["square_bundle_transport"]["exact_edge_covariance_checks"], 96)
        self.assertEqual(result["square_bundle_transport"]["exact_plaquette_conjugation_checks"], 48)
        self.assertEqual(result["square_bundle_transport"]["exact_obstruction_checks"], 24)

    def test_differential_bianchi_regression(self):
        self.assertTrue(bianchi_certificate())


if __name__ == "__main__":
    unittest.main()
