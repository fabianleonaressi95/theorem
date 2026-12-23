import unittest
from scripts.audits.t316_cube_octa_signed_boundary_duality import run_audit


class SignedCubeOctaDualityTests(unittest.TestCase):
    def test_signed_dual_boundary_matrices(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["cube_boundary_chain_dimensions"], [8, 12, 6])
        self.assertEqual(result["dual_octahedral_chain_dimensions"], [6, 12, 8])
        self.assertEqual(result["entrywise_signed_checks"], 2)
        self.assertTrue(result["dual_boundary_composition_zero"])


if __name__ == "__main__":
    unittest.main()
