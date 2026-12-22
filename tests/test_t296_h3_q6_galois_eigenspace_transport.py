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

    def test_degree_three_pair_has_no_base_field_eigenvectors_to_transport(self):
        # The 3 and 3' blocks have no certified linear factors over Q(sqrt(5)).
        # T295's exact eigenvectors therefore do not provide vectors in these
        # two blocks; T296 certifies matrix conjugacy, not splitting-field roots.
        self.assertEqual(self.result["transported_eigenspace_count"], 0)
        self.assertEqual(self.result["transported_vector_count"], 0)
        self.assertEqual(self.result["transported_eigenspaces"], [])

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
