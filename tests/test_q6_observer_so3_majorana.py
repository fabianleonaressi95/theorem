import unittest

from scripts.audit_q6_observer_so3_majorana import so3_data, css_transport


class Q6ObserverSO3MajoranaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = so3_data()
        cls.css = css_transport()

    def test_exact_so3_lie_algebra(self):
        self.assertLess(self.source["max_lie_relation_error"], 1e-12)
        self.assertLess(self.source["max_antihermiticity_error"], 1e-12)

    def test_commutes_with_majorana_complex_structure(self):
        self.assertLess(self.source["max_JM_commutator_error"], 1e-12)
        self.assertLess(self.source["max_same_rotation_on_both_triplets_error"], 1e-12)
        self.assertLess(self.source["max_number_conserving_mode_action_error"], 1e-12)

    def test_relative_frame_transports_complex_structure(self):
        data = self.source["binocular_independent_rotation_test"]
        self.assertLess(data["JQ_squared_plus_identity_max_error"], 1e-12)
        self.assertLess(data["JQ_orthogonality_max_error"], 1e-12)
        self.assertLess(data["JQ_conjugation_max_error"], 1e-12)
        self.assertLess(data["twisted_diagonal_commutator_max_error"], 1e-12)
        self.assertGreater(data["untwisted_diagonal_commutator_max_error"], 1e-8)
        self.assertGreater(data["left_only_rotation_commutator_min_error"], 1e-8)

    def test_each_fixed_parity_sector_is_singlet_plus_triplet(self):
        self.assertLess(self.source["max_casimir_idempotence_error"], 1e-12)
        self.assertLess(self.source["max_cubic_generator_polynomial_error"], 1e-12)
        for sector in self.source["fixed_parity_so3_decomposition"]:
            self.assertEqual(sector["parity_sector_dimension"], 4)
            self.assertEqual(sector["triplet_projector_rank"], 3)
            self.assertEqual(sector["singlet_projector_rank"], 1)
            self.assertLess(sector["triplet_projector_idempotence_error"], 1e-12)
            self.assertLess(sector["singlet_projector_idempotence_error"], 1e-12)

    def test_parity_preserved_but_fibers_and_code_space_not_preserved(self):
        self.assertTrue(all(x["commutes_with_total_parity"]
                            for x in self.source["parity_and_sector_audit"]))
        self.assertTrue(any(not x["commutes_with_Z4"]
                            for x in self.source["parity_and_sector_audit"]))
        self.assertTrue(any(not x["commutes_with_Z5"]
                            for x in self.source["parity_and_sector_audit"]))
        self.assertGreater(max(self.source["code_space_leakage_norms"]), 1e-8)

    def test_exact_192_qubit_pauli_lift_and_lie_brackets(self):
        self.assertEqual(self.css["physical_qubits"], 192)
        self.assertEqual(self.css["full_192_qubit_pauli_algebra_lie_brackets"], "PASS")
        self.assertEqual(self.css["max_nonzero_terms_in_lie_residual"], 0)
        self.assertTrue(all(self.css["each_generator_commutes_with_total_parity"]))
        self.assertTrue(self.css["preserves_64D_Q6_to_CSS_isometry_image"])
        self.assertFalse(self.css["preserves_zero_syndrome_CSS_code_space"])


if __name__ == "__main__":
    unittest.main()
