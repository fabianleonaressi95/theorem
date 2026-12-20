import unittest
from audits.t297_dh5_kernel_complementarity import audit

class T297DH5KernelComplementarityTests(unittest.TestCase):
    def test_exact_complementarity(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_T297_EXACT_COMPLEMENTARITY")
        self.assertEqual(result["kernel_dimensions"], {"+": 2, "-": 3})
        self.assertEqual(result["concatenated_basis_rank"], 5)
        self.assertEqual(result["intersection_dimension"], 0)
        self.assertEqual(
            result["concatenated_basis_determinant"],
            "250073579070217319/43701795238370850",
        )
        self.assertEqual(result["central_C2_action"]["plus_sector"], "+I_5")
        self.assertEqual(result["central_C2_action"]["minus_sector"], "-I_5")

if __name__ == "__main__":
    unittest.main()
