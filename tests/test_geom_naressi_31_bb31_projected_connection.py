import unittest

from scripts.audit_geom_naressi_31_bb31_projected_connection import audit


class GeomNaressi31ProjectedConnectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_projected_connection_is_identically_trivial(self):
        self.assertEqual(
            self.result["projected_connection"], "A_C = (u dot du) I_2"
        )
        self.assertEqual(
            self.result["unit_baseline_projected_connection"], "0"
        )
        self.assertEqual(self.result["closed_loop_holonomy"], "I_2")

    def test_normal_coupling_is_not_silently_discarded(self):
        self.assertTrue(self.result["normal_coupling_is_nonzero"])
        self.assertEqual(self.result["normal_coupling_witness_rank"], 1)

    def test_majorana_candidate_is_exact_on_logical_fibre(self):
        self.assertEqual(self.result["logical_restriction"], "i Z_M")
        self.assertEqual(
            self.result["logical_reflection_relation"],
            "X_M U X_M^{-1} = U^{-1}",
        )

    def test_channel_mixing_is_explicitly_missing_input(self):
        self.assertEqual(
            self.result["channel_mixing_coefficient"], "-u^T K M u"
        )


if __name__ == "__main__":
    unittest.main()
