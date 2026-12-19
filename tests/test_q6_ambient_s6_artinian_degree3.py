import unittest

from scripts.audits.q6_ambient_s6_artinian_degree3 import audit


class Q6AmbientS6ArtinianDegree3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_degree_three_hilbert_dimension(self):
        report = self.report
        self.assertEqual(report["status"], "EXACT_THEOREM_CONSEQUENCE")
        self.assertEqual(report["face_ring_monomial_counts"]["cubes"], 538)
        self.assertEqual(report["face_ring_monomial_counts"]["repeated_edge_monomials"], 18576)
        self.assertEqual(report["face_ring_monomial_counts"]["squarefree_triangle_monomials"], 54832)
        self.assertEqual(report["face_ring_monomial_counts"]["total"], 73946)
        self.assertEqual(report["artinian_quotient_dimension"], 16427)
        self.assertEqual(report["degree_three_parameter_relation_rank_over_Q"], 57519)
        self.assertEqual(report["degree_three_parameter_relation_columns"], 68782)
        self.assertEqual(report["degree_three_parameter_generator_syzygy_dimension"], 11263)

    def test_does_not_claim_an_explicit_basis_or_matrix_rank_witness(self):
        report = audit()
        self.assertEqual(report["basis_status"], "OPEN_NOT_MATERIALIZED")
        self.assertEqual(
            report["rank_witness_status"],
            "THEOREM_DERIVED_FROM_COHEN_MACAULAYNESS_AND_CERTIFIED_LSOP",
        )


if __name__ == "__main__":
    unittest.main()
