import json
import unittest

from scripts.audit_t261_kristall_arithmetic import OUT, main


class T261KristallArithmeticTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.report = json.loads(OUT.read_text())

    def test_audit_passes(self):
        self.assertEqual(self.report["verification"]["result"], "PASS")

    def test_eisenstein_norms_and_factorization(self):
        checks = self.report["eisenstein_sector"]["checks"]
        self.assertTrue(checks["norm_1_minus_omega_is_3"])
        self.assertTrue(checks["norm_2_minus_omega_is_7"])
        self.assertTrue(checks["seven_factorization_in_eisenstein"])

    def test_dirichlet_mod5_character(self):
        checks = self.report["pentagonal_sector"]["checks"]
        self.assertTrue(checks["chi_is_multiplicative_mod5"])
        self.assertTrue(checks["chi4_trivial_on_units"])
        self.assertEqual(checks["functional_equation_and_zeros"], "OPEN_NOT_REPRODUCED_HERE")

    def test_q6_partition_and_zeckendorf_warning(self):
        q6 = self.report["q6_partition_and_zeckendorf"]["checks"]
        self.assertEqual(q6["block_sizes_1_7_7_49"], [1, 7, 7, 49])
        self.assertTrue(q6["edge_counts_match"])
        self.assertTrue(q6["total_edges"] == 192)
        self.assertTrue(q6["candidateZ_is_binary_encoding_warning"])

    def test_dependencies_registered_not_overclaimed(self):
        self.assertTrue(self.report["checks"]["registered_inputs_present"])
        self.assertEqual(self.report["zeta_hodge_kirchhoff_dependencies"]["status"], "CONSUMED_REGISTERED")
        self.assertIn("OPEN", self.report["epistemic_labels"])


if __name__ == "__main__":
    unittest.main()
