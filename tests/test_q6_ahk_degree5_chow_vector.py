import unittest

from scripts.q6_ahk_degree5_chow_vector import compute_certificate


class ExactDegreeFiveChowVectorTests(unittest.TestCase):
    def test_exact_degree_five_chow_vector(self):
        result = compute_certificate()
        vector = result["degree_vector"]
        self.assertEqual(result["basis_dimension"], 126)
        self.assertEqual(len(vector), 126)
        self.assertEqual(vector[:5], [6, 60, 120, 60, 6])
        self.assertEqual(vector[-1], 720)
        self.assertEqual(result["linear_relation_checks"], 122430)
        self.assertEqual(result["linear_relation_failures"], 0)
        self.assertEqual(sum(vector), -48)

    def test_basis_labels_are_unique_and_complete(self):
        result = compute_certificate(run_relation_audit=False)
        labels = [
            (tuple(row["exponents"]), tuple(row["block_sizes"]))
            for row in result["basis"]
        ]
        self.assertEqual(len(labels), 126)
        self.assertEqual(len(set(labels)), 126)
        for exponents, block_sizes in labels:
            self.assertEqual(sum(exponents), 5)
            self.assertEqual(sum(block_sizes), 6)
            self.assertTrue(all(size > 0 for size in block_sizes))


if __name__ == "__main__":
    unittest.main()
