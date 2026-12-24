import unittest
from scripts.audit_durer_q4_q6_magic_flats import (
    DURER, audit, count_four_subsets_sum_34, durer_label,
    even_dim_label, good_directions, affine_magic_flat_sums,
)


class DurerQ4Q6AffineMagicFlatsTests(unittest.TestCase):
    def test_durer_square_is_the_documented_array(self):
        reconstructed = tuple(
            tuple(
                durer_label(i, j, k, ell)
                for k in range(2) for ell in range(2)
            )
            for i in range(2) for j in range(2)
        )
        self.assertEqual(reconstructed, DURER)
        self.assertEqual(tuple(sum(row) for row in DURER), (34,) * 4)
        self.assertEqual(
            tuple(sum(DURER[r][c] for r in range(4)) for c in range(4)),
            (34,) * 4,
        )

    def test_sudbery_q4_binary_labelling_is_bijective(self):
        labels = {
            durer_label(i, j, k, ell)
            for i in range(2) for j in range(2)
            for k in range(2) for ell in range(2)
        }
        self.assertEqual(labels, set(range(1, 17)))

    def test_q4_affine_flat_certificate(self):
        sums = affine_magic_flat_sums(4)
        self.assertEqual(len(good_directions(4)), 13)
        self.assertEqual(len(sums), 52)
        self.assertEqual(set(sums), {34})

    def test_sudbery_total_of_four_element_subsets(self):
        self.assertEqual(count_four_subsets_sum_34(), 86)

    def test_q6_affine_flat_extension(self):
        sums = affine_magic_flat_sums(6)
        self.assertEqual(len(good_directions(6)), 121)
        self.assertEqual(len(sums), 1936)
        self.assertEqual(set(sums), {130})

    def test_q6_labels_and_antipodes(self):
        labels = {even_dim_label(x, 6) for x in range(64)}
        self.assertEqual(labels, set(range(1, 65)))
        for x in range(64):
            self.assertEqual(
                even_dim_label(x, 6) + even_dim_label(x ^ 63, 6), 65
            )

    def test_full_audit_summary(self):
        result = audit()
        self.assertTrue(result["q4_all_affine_flat_sums_34"])
        self.assertTrue(result["q6_all_affine_flat_sums_130"])
        self.assertTrue(result["q6_antipodal_pairs_sum_65"])


if __name__ == "__main__":
    unittest.main()
