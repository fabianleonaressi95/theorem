import unittest
from scripts.audits.t316_cube_octa_boundary_operator_duality import run_audit


class CubeOctaBoundaryOperatorDualityTests(unittest.TestCase):
    def test_exact_dual_incidence_certificate(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["cube_f_vector_boundary"], [8, 12, 6])
        self.assertEqual(result["octahedron_f_vector_boundary"], [6, 12, 8])
        self.assertEqual(result["dual_incidence_identities"], 2)
        self.assertFalse(result["signed_orientation_claim"])


if __name__ == "__main__":
    unittest.main()
