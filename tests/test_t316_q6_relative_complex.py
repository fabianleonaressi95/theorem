import unittest
from scripts.audits.t316_q6_relative_complex import run_audit

class RelativeComplexAuditTests(unittest.TestCase):
    def test_exact_relative_chain_data(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_COMBINATORIAL")
        self.assertEqual(result["ambient_f_vector_boundary_I6"], [64, 192, 240, 160, 60, 12])
        self.assertEqual(result["subcomplex_f_vector_K"], [64, 192, 240, 144, 36, 0])
        self.assertEqual(result["relative_chain_ranks_C0_to_C5"], [0, 0, 0, 16, 24, 12])

    def test_differential_ranks_and_squared_zero(self):
        result = run_audit()
        self.assertEqual(result["relative_boundary_ranks_d4_d5"], [14, 10])
        self.assertTrue(result["relative_boundary_squared_zero"])

    def test_relative_homology_and_euler_characteristic(self):
        result = run_audit()
        self.assertEqual(result["relative_betti_numbers_b0_to_b5"], [0, 0, 0, 2, 0, 2])
        self.assertEqual(result["euler_characteristic_relative"], -4)

if __name__ == "__main__":
    unittest.main()
