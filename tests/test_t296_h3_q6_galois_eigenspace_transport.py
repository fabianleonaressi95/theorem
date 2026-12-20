import unittest

from audits.t296_h3_q6_galois_eigenspace_transport import audit


class T296Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_fourier_matrices_are_entrywise_galois_conjugate(self):
        self.assertEqual(
            self.result["matrix_level"],
            {
                "+": {"entrywise_galois_conjugacy": True, "dimension": 3},
                "-": {"entrywise_galois_conjugacy": True, "dimension": 3},
            },
        )

    def test_all_recorded_eigenspaces_are_transported(self):
        self.assertGreater(self.result["transported_eigenspace_count"], 0)
        self.assertEqual(
            self.result["transported_eigenspace_count"],
            len(self.result["transported_eigenspaces"]),
        )
        for item in self.result["transported_eigenspaces"]:
            self.assertTrue(item["transported_residuals_zero"])
            self.assertTrue(item["transported_vectors_independent"])
            self.assertTrue(item["transported_span_equals_target_eigenspace"])

    def test_geometric_multiplicities_match_under_conjugation(self):
        for item in self.result["transported_eigenspaces"]:
            self.assertEqual(
                item["source_geometric_multiplicity"],
                item["target_geometric_multiplicity"],
            )

    def test_no_claim_for_higher_degree_splitting_fields_or_physics(self):
        self.assertEqual(
            self.result["scope"]["transport_of_higher_degree_roots_and_eigenspaces"],
            "OPEN",
        )
        self.assertEqual(self.result["scope"]["PSU_Anti_Twin_selection_rule"], "OPEN")


if __name__ == "__main__":
    unittest.main()
