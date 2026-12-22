import unittest

from audits.t293_h3_q6_explicit_permutation_galois_group import audit


class T293Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_four_local_factors_are_s3(self):
        self.assertEqual(set(self.result["factor_orders"].values()), {6})
        for checks in self.result["local_S3_relations"].values():
            self.assertTrue(all(checks.values()))

    def test_four_factors_commute_pairwise(self):
        self.assertEqual(len(self.result["pairwise_factor_commutation"]), 24)
        self.assertTrue(all(self.result["pairwise_factor_commutation"].values()))

    def test_tau_is_the_simultaneous_double_swap(self):
        self.assertTrue(self.result["tau_squared_is_identity"])
        self.assertEqual(len(self.result["tau_factor_action"]), 8)
        self.assertTrue(all(self.result["tau_factor_action"].values()))

    def test_exact_group_orders(self):
        self.assertEqual(self.result["kernel_order"], 1296)
        self.assertEqual(self.result["full_permutation_group_order"], 2592)
        self.assertEqual(self.result["index_of_kernel"], 2)

    def test_arithmetic_identification_remains_open(self):
        scope = self.result["scope"]
        self.assertEqual(
            scope["canonical_identification_with_arithmetic_root_embeddings"], "OPEN"
        )
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
