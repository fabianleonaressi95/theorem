import unittest

from scripts.audit_binocular_fano_zeckendorf import audit, fano_lines, zeckendorf


class TestBinocularFanoZeckendorf(unittest.TestCase):
    def test_zeckendorf_distinction(self):
        self.assertEqual(zeckendorf(7), (5, 2))
        self.assertEqual(zeckendorf(3), (3,))
        self.assertEqual(zeckendorf(4), (3, 1))
        self.assertIn(3, (1, 2, 3, 5, 8, 13))
        self.assertNotIn(4, (1, 2, 3, 5, 8, 13))

    def test_fano_plane_and_binocular_pair(self):
        result = audit()["fano_binocular_pair"]
        self.assertEqual(len(fano_lines()), 7)
        self.assertEqual(result["unordered_distinct_line_pairs"], 21)
        self.assertTrue(result["all_pairs_intersect_in_exactly_one_point"])
        self.assertTrue(result["all_pair_unions_have_five_points"])
        self.assertTrue(result["all_pair_complements_have_two_points"])

    def test_q6_product_partition(self):
        sizes = audit()["q6_binocular_product"]["stratum_sizes"]
        self.assertEqual(sizes, {
            "reference": 1,
            "left_only": 7,
            "right_only": 7,
            "mixed": 49,
        })
        self.assertEqual(sum(sizes.values()), 64)

    def test_no_canonical_identification_claim(self):
        warning = audit()["q6_binocular_product"]["warning"]
        self.assertIn("points and lines are different", warning)


if __name__ == "__main__":
    unittest.main()
