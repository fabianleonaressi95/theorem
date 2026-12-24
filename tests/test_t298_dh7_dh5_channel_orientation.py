import unittest

from audits.t298_dh7_dh5_channel_orientation import audit


class T298DH7DH5ChannelOrientationTests(unittest.TestCase):
    def test_exact_reduced_minor_and_source_line(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_T298_EXACT_SOURCE_LINE")
        self.assertEqual(result["coefficient_sum"], "0")
        self.assertEqual(
            result["six_by_six_minor_mod_minimal_polynomial"],
            "49*a*(2*a + 1)",
        )
        self.assertEqual(result["C7_rank"], 6)
        self.assertEqual(
            result["U7_phase_one_kernel"],
            "ker(C7) = span(1,1,1,1,1,1,1)",
        )

    def test_target_dimensions_remain_inherited_numeric_data(self):
        result = audit()
        self.assertEqual(result["T278_target_nullities"], {"q1": 72, "q2": 174})
        self.assertIn("NUMERICALLY_REPORTED", result["T278_target_nullities_status"])


if __name__ == "__main__":
    unittest.main()
