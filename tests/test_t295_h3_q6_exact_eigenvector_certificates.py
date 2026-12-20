import unittest

from audits.t295_h3_q6_exact_eigenvector_certificates import audit


class T295Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_all_eight_fourier_blocks_are_covered(self):
        self.assertEqual(len(self.result["blocks"]), 8)
        self.assertEqual(
            sorted(block["dimension"] for block in self.result["blocks"]),
            [3, 3, 3, 3, 4, 4, 5, 5],
        )

    def test_every_recorded_residual_is_exactly_zero(self):
        for block in self.result["blocks"]:
            for eigenspace in block["certified_base_field_eigenspaces"]:
                self.assertTrue(eigenspace["exact_residuals_zero"])
                self.assertTrue(eigenspace["basis_linearly_independent"])

    def test_geometric_multiplicity_is_consistent(self):
        for block in self.result["blocks"]:
            for eigenspace in block["certified_base_field_eigenspaces"]:
                self.assertEqual(
                    eigenspace["geometric_multiplicity"],
                    len(eigenspace["basis_vectors"]),
                )
                self.assertLessEqual(
                    eigenspace["geometric_multiplicity"],
                    eigenspace["algebraic_multiplicity"],
                )

    def test_higher_degree_splitting_fields_remain_open(self):
        self.assertEqual(
            self.result["scope"]["eigenvectors_for_higher_degree_factors_over_splitting_fields"],
            "OPEN",
        )
        self.assertEqual(self.result["scope"]["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
