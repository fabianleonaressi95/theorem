import unittest

from scripts.audit_t007_q6_real_matrices import audit


class T007Q6RealMatrixAuditTests(unittest.TestCase):
    def test_exact_matrix_certificate(self):
        result = audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["q6"]["D0_cochain_shape"], [192, 64])
        self.assertEqual(result["q6"]["D0_boundary_shape"], [64, 192])
        self.assertEqual(result["q6"]["rank_D0"], 63)
        self.assertTrue(result["q6"]["boundary_annihilates_cycle_basis_exact"])
        self.assertEqual(result["q6"]["rank_D1"], 129)
        self.assertTrue(result["q6"]["D1_D0_zero_exact"])
        self.assertEqual(result["cycle_lattice"]["rank"], 129)
        self.assertTrue(result["cycle_lattice"]["Z1_saturated_in_Z192"])
        self.assertTrue(result["cycle_lattice"]["fundamental_chord_block_identity"])
        self.assertEqual(result["d5_mode_map"]["eigenspace_dimension_exact"], 5)
        self.assertEqual(result["d5_mode_map"]["cycle_to_mode_rank_Q"], 5)
        self.assertEqual(result["d5_mode_map"]["integer_kernel_rank"], 124)
        self.assertTrue(result["d5_mode_map"]["kernel_saturated"])
        self.assertTrue(result["d5_mode_map"]["L_saturated_in_Z192"])
        self.assertEqual(result["d5_mode_map"]["quotient_rank"], 5)


if __name__ == "__main__":
    unittest.main()
