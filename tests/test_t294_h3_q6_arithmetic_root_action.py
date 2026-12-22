import unittest

from audits.t294_h3_q6_arithmetic_root_action import audit


class T294Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_conjugation_checks_for_both_sign_sectors(self):
        self.assertEqual(set(self.result["paired_primitive_generator_isomorphisms"]), {"+", "-"})
        for checks in self.result["paired_primitive_generator_isomorphisms"].values():
            self.assertEqual(len(checks), 5)
            self.assertTrue(all(checks.values()))

    def test_root_action_is_the_simultaneous_double_swap(self):
        action = self.result["transported_root_labels"]
        self.assertEqual(action["degree"], 12)
        self.assertEqual(action["one_based_image_tuple"],
                         [4, 5, 6, 1, 2, 3, 10, 11, 12, 7, 8, 9])
        self.assertTrue(action["square_is_identity"])
        self.assertTrue(all(
            item["matches_target_labels"]
            for item in action["block_action"].values()
        ))

    def test_group_orders_match_arithmetic_compositum(self):
        self.assertEqual(self.result["group_orders"]["relative_kernel"], 1296)
        self.assertEqual(self.result["group_orders"]["absolute_group"], 2592)

    def test_scope_does_not_overclaim_root_expressions(self):
        scope = self.result["scope"]
        self.assertEqual(scope["explicit_radical_or_numerical_root_expressions"], "OPEN")
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
