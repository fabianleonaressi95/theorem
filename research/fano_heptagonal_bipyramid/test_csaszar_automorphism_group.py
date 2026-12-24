import unittest

from csaszar_automorphism_group import (
    A, B, C, affine_permutation, audit_automorphism_group,
    image_family, permutation_order, audit_singer_cycles,
)


class CsaszarAutomorphismGroupTests(unittest.TestCase):
    def test_exact_exhaustive_group_orders(self):
        result = audit_automorphism_group()
        self.assertEqual(result["aut_A_order"], 168)
        self.assertEqual(result["aut_B_order"], 168)
        self.assertEqual(result["aut_union_order"], 42)
        self.assertEqual(result["preserve_pair_order"], 21)
        self.assertEqual(result["exchange_pair_order"], 21)

    def test_full_group_is_affine_group_of_the_seven_cycle(self):
        result = audit_automorphism_group()
        self.assertTrue(result["affine_group_matches"])
        self.assertTrue(
            result["every_union_automorphism_preserves_or_exchanges_pair"]
        )

    def test_preserving_subgroup_and_exchange_coset(self):
        result = audit_automorphism_group()
        self.assertTrue(
            result["preserving_subgroup_matches_square_multipliers"]
        )
        self.assertTrue(
            result["exchange_coset_matches_nonsquare_multipliers"]
        )
        h = affine_permutation(3, 0)
        self.assertEqual(image_family(A, h), B)
        self.assertEqual(image_family(B, h), A)

    def test_semidirect_product_generators(self):
        result = audit_automorphism_group()
        self.assertEqual(result["rotation_order"], 7)
        self.assertEqual(result["multiplier_two_order"], 3)
        self.assertEqual(result["multiplier_three_order"], 6)
        self.assertTrue(
            result["semidirect_relation_h_r_h_inverse_equals_r_cubed"]
        )

    def test_element_order_distribution(self):
        result = audit_automorphism_group()
        self.assertEqual(
            result["element_order_distribution"],
            ((1, 1), (2, 7), (3, 14), (6, 14), (7, 6)),
        )


if __name__ == "__main__":
    unittest.main()

    def test_singer_cycles_realize_both_fano_systems(self):
        result = audit_singer_cycles()
        self.assertTrue(all(result.values()), result)
