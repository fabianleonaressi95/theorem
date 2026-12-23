import unittest

from scripts.audits.t316_q6_wreath_c2_module import run_audit


class Q6WreathC2ModuleTests(unittest.TestCase):
    def test_semidirect_product_normalizing_relation(self):
        result = run_audit()
        extension = result["factor_exchange_extension"]
        self.assertEqual(extension["order"], 56448)
        self.assertEqual(extension["relation"], "S(g,h)S = (h,g)")
        self.assertTrue(extension["faithful_on_64_states"])

    def test_exact_c2_module_structure_of_q(self):
        q = run_audit()["permutation_quotient"]
        self.assertEqual(q["Q_dimension"], 60)
        self.assertEqual(q["rank_N_on_Q"], 27)
        self.assertEqual(q["fixed_dimension_on_Q"], 33)
        self.assertEqual(q["jordan_blocks_on_Q"], {"size_2": 27, "size_1": 6})

    def test_t316_regular_module_occurs_as_abstract_summand_type(self):
        result = run_audit()
        self.assertTrue(result["T316_comparison"]["H3_reduction_mod_2"]["isomorphic_to_regular_F2_C2"])
        self.assertTrue(result["T316_comparison"]["H5_reduction_mod_2"]["isomorphic_to_regular_F2_C2"])
        self.assertIn("27 times", result["T316_comparison"]["conclusion"])
        self.assertIn("No canonical embedding", result["T316_comparison"]["not_claimed"])


if __name__ == "__main__":
    unittest.main()
