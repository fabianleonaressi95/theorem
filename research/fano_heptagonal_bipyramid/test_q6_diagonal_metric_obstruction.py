import unittest

from q6_diagonal_metric_obstruction import audit_diagonal_metric_obstruction


class Q6DiagonalMetricObstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_diagonal_metric_obstruction()

    def test_exact_diagonal_obstruction_in_each_degree(self):
        for degree, result in self.result["degrees"].items():
            with self.subTest(degree=degree):
                self.assertGreater(result["diagonal_metric_obstruction_witnesses"], 0)
                self.assertFalse(
                    result["positive_diagonal_metric_with_fixed_adjoint_exists"]
                )
                self.assertIsNotNone(result["first_witness"])

    def test_no_positive_diagonal_metric_for_fixed_split_adjoint(self):
        self.assertTrue(self.result["no_positive_diagonal_metric_in_any_degree"])

    def test_witness_is_an_exact_matrix_entry_contradiction(self):
        for result in self.result["degrees"].values():
            witness = result["first_witness"]
            self.assertNotEqual(witness["pullback_entry"], 0)
            self.assertEqual(witness["retraction_transpose_entry"], 0)


if __name__ == "__main__":
    unittest.main()
