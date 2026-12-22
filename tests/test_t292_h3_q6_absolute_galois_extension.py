import unittest

from audits.t292_h3_q6_absolute_galois_extension import audit


class T292Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_two_conjugate_pairs_are_certified(self):
        pairs = self.result["conjugate_splitting_field_pairs"]
        self.assertEqual(set(pairs), {"+", "-"})
        for pair in pairs.values():
            self.assertTrue(all(pair["checks"].values()))
            self.assertTrue(pair["lift_squares_to_identity_on_primitive_generator"])

    def test_factor_permutation_is_the_required_double_swap(self):
        self.assertEqual(
            self.result["induced_factor_permutation"],
            {
                "3_+": "3'_+",
                "3'_+": "3_+",
                "3_-": "3'_-",
                "3'_-": "3_-",
            },
        )

    def test_absolute_group_and_order(self):
        group = self.result["absolute_galois_group"]
        self.assertEqual(
            group["structure"], "(S3 x S3 x S3 x S3) semidirect C2"
        )
        self.assertEqual(group["order"], 2592)
        self.assertEqual(group["degree_of_absolute_normal_closure_over_Q"], 2592)
        self.assertTrue(group["extension_splits"])

    def test_remaining_spectral_tasks_are_open(self):
        scope = self.result["scope"]
        self.assertEqual(scope["explicit_generators_and_relations_for_each_S3_factor"], "OPEN")
        self.assertEqual(scope["eigenvectors_over_absolute_normal_closure"], "OPEN")
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
