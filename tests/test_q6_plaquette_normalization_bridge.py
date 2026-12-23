import unittest
from fractions import Fraction

from audits.q6_plaquette_normalization_bridge import (
    q6_plaquette_audit, h3_quadratic_trace_audit, audit,
)


class Q6PlaquetteNormalizationBridgeTests(unittest.TestCase):
    def test_exact_q6_cell_and_incidence_counts(self):
        result = q6_plaquette_audit()
        self.assertEqual(result["cell_counts"], {
            "vertices": 64, "edges": 192, "squares": 240
        })
        self.assertTrue(result["boundary"]["partial1_partial2_zero"])
        self.assertEqual(result["boundary"]["rank_partial2_over_Q"], 129)
        self.assertTrue(result["boundary"]["each_edge_in_five_squares"])

    def test_exact_plaquette_frame_normalization(self):
        frame = q6_plaquette_audit()["plaquette_frame"]
        self.assertEqual(frame["trace_D2_D2T"], 960)
        self.assertEqual(frame["trace_P_Q6"], "4")
        self.assertEqual(frame["diagonal_P_Q6"], "1/48")
        self.assertEqual(frame["rank"], 129)
        self.assertTrue(frame["positive_semidefinite"])

    def test_exact_plaquette_spectrum(self):
        frame = q6_plaquette_audit()["plaquette_frame"]
        self.assertEqual(frame["nonzero_spectrum_D2_D2T"], {
            "4": 15, "6": 40, "8": 45, "10": 24, "12": 5
        })

    def test_h3_trace_contributions(self):
        result = h3_quadratic_trace_audit()
        self.assertEqual(result["h3_flag_count"], 120)
        self.assertEqual(result["trace_L"], 360)
        self.assertEqual(result["trace_L_squared"], 1440)
        self.assertEqual(result["trace_contributions"], {
            "constant": "60", "linear": "3", "quadratic": "6"
        })
        self.assertEqual(result["trace_qL"], "69")

    def test_count_normalization_is_exact_but_not_derived_coupling(self):
        result = audit()
        self.assertTrue(result["normalization_counts"]["Q6_squares_equals_twice_H3_flags"])
        self.assertEqual(result["status"]["cross_complex_physical_or_representation_coupling"], "OPEN")

    def test_naive_isometric_compression_no_go(self):
        result = audit()["direct_isometric_compression"]
        self.assertEqual(result["source_trace"], "4")
        self.assertEqual(result["target_trace"], "6")
        self.assertEqual(result["status"], "REFUTED")


if __name__ == "__main__":
    unittest.main()
