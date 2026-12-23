import unittest

from scripts.audits.q6_fano_octonion_exact_audit import audit


class TestQ6FanoOctonionExactAudit(unittest.TestCase):
    def test_exact_audit(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_Q6_FANO_OCTONION_EXACT")
        self.assertEqual(len(result["octonions"]["fano_lines"]), 7)
        self.assertTrue(result["octonions"]["fano_steiner_axioms"])
        self.assertTrue(result["octonions"]["pairwise_anticommuting"])
        self.assertGreater(len(result["octonions"]["nonzero_associator_examples"]), 0)
        self.assertEqual(result["octonions"]["norm_composition_checks"], 250)

    def test_q6_and_e7_are_not_identified(self):
        result = audit()
        self.assertEqual(result["q6"]["sector_partition"], [1, 7, 7, 49])
        self.assertEqual(result["q6"]["total_states"], 64)
        self.assertEqual(result["e7"]["fundamental_dimension"], 56)
        self.assertEqual(result["e7"]["representation_realization_on_q6"], "OPEN")
        self.assertEqual(result["e7"]["black_hole_charge_identification"], "NOT_CLAIMED")


if __name__ == "__main__":
    unittest.main()
