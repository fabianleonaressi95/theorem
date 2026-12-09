"""Regression tests for the M_O one-dimensional holonomy boundary."""
import unittest

from scripts.audit_vesica_1d_branch_holonomy_no_go import audit


class VesicaOneDimensionalHolonomyNoGoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_sampled_jacobian_has_one_internal_degree_of_freedom(self):
        self.assertEqual(self.result["status"], "PASS")
        self.assertGreaterEqual(len(self.result["sample_parameters"]), 3)
        self.assertEqual(self.result["global_SE3_modes"], 6)
        self.assertEqual(self.result["internal_mobility_after_SE3_quotient"], 1)
        self.assertTrue(all(x == 113 for x in self.result["sampled_jacobian_ranks"]))
        self.assertTrue(all(x == 7 for x in self.result["sampled_total_nullities"]))

    def test_curvature_and_holonomy_claim_is_explicitly_bounded(self):
        self.assertIn("vanishes", self.result["geometric_consequence"])
        self.assertIn("identity holonomy", self.result["geometric_consequence"])
        self.assertIn("not such a degree", self.result["holonomy_boundary"])

    def test_scope_does_not_claim_global_rank_proof(self):
        self.assertIn("not proved globally", self.result["scope_caveat"])
        self.assertIn("NONTRIVIAL_HOLONOMY_REQUIRES_ADDITIONAL_CONFIGURATION_STRUCTURE",
                      self.result["epistemic_status"])


if __name__ == "__main__":
    unittest.main()
