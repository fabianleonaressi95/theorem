import unittest

from audits.t287_h3_q6_sturm_galois_audit import audit


class T287Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_all_eight_polynomials_squarefree(self):
        self.assertEqual(len(self.result["blocks"]), 8)
        for block in self.result["blocks"]:
            self.assertTrue(block.get("squarefree", block.get("squarefree_over_base_field")))
            self.assertTrue(block.get("norm_squarefree", True))

    def test_exact_real_root_isolation_present(self):
        for block in self.result["blocks"]:
            key = "real_root_isolating_intervals" if block["coefficient_field"] == "Q" else "norm_real_root_isolating_intervals"
            self.assertIsInstance(block[key], list)
            self.assertEqual(
                block["real_root_count"] if block["coefficient_field"] == "Q" else block["norm_real_root_count"],
                len(block[key]),
            )

    def test_simple_zero_eigenvalues_in_both_degree_five_blocks(self):
        self.assertEqual(
            self.result["simple_zero_eigenvalues_in_degree5"],
            {"5_+": True, "5_-": True},
        )

    def test_no_false_assignment_of_galois_norm_roots(self):
        for block in self.result["blocks"]:
            if block["coefficient_field"] == "Q(sqrt(5))":
                self.assertEqual(block["root_assignment_between_galois_conjugates"], "OPEN")
        self.assertEqual(self.result["scope"]["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
