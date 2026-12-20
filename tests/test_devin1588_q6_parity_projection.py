import unittest

from scripts.audit_devin1588_q6_parity_projection import audit


class Q6ParityProjectionCriterionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_certificate_status(self):
        self.assertEqual(self.result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(self.result["state_count"], 64)

    def test_only_complement_channel_is_parity_preserving(self):
        channels = self.result["channels"]
        self.assertTrue(channels["complement_C"]["commutes_with_complement"])
        self.assertFalse(channels["fibonacci_D_F"]["commutes_with_complement"])
        self.assertFalse(channels["fano_L"]["commutes_with_complement"])
        self.assertGreater(channels["fibonacci_D_F"]["commutator_nonzero_entries"], 0)
        self.assertGreater(channels["fano_L"]["commutator_nonzero_entries"], 0)
        self.assertEqual(channels["complement_C"]["commutator_nonzero_entries"], 0)

    def test_known_odd_parts_are_linearly_independent(self):
        self.assertTrue(self.result["linear_independence"]["fibonacci_odd_vs_fano_odd"])
        self.assertFalse(self.result["linear_independence"]["scalar_multiple_detected"])
        self.assertEqual(
            self.result["parity_parts"]["fibonacci_D_F"]["odd_part_nonzero_entries"], 60
        )
        self.assertGreater(self.result["parity_parts"]["fano_L"]["odd_part_nonzero_entries"], 0)
        self.assertEqual(self.result["parity_parts"]["complement_C"]["odd_part_nonzero_entries"], 0)

    def test_coefficient_criterion_forbids_generic_parity_reduction(self):
        criterion = self.result["coefficient_criterion"]
        self.assertEqual(
            criterion["known_channels_only"]["parity_preserving_coefficients_for_alpha_beta"],
            [0, 0],
        )
        self.assertIn("OPEN_INPUT_REQUIRED", criterion["with_unknown_kristall"])
        self.assertIn("FAILS", criterion["generic_four_channel_parity_reduction"])

    def test_explicit_controls(self):
        controls = self.result["explicit_controls"]
        self.assertTrue(controls["10I_plus_complement_is_parity_preserving"])
        self.assertFalse(controls["fibonacci_D_F_alone_commutes"])
        self.assertFalse(controls["fano_L_alone_commutes"])
        self.assertEqual(self.result["kristall_channel"]["status"], "OPEN_INPUT_REQUIRED")
        self.assertEqual(self.result["full_four_channel_spectrum"], "OPEN")


if __name__ == "__main__":
    unittest.main()
