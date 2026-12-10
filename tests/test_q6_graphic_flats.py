import unittest

from scripts.generate_matrices import build_incidence_data, multiply_is_zero, rank_over_q
from scripts.q6_graphic_flats import (
    count_rank3_graphic_flats,
    count_rank4_graphic_flats,
    count_rank5_graphic_flats,
    _count_three_matchings,
    _cube_adjacency_masks,
    enumerate_graphic_flats,
    graphic_degree_one_dimension_lower_bound,
)


class Q6GraphicFlatEnumeratorTests(unittest.TestCase):
    def test_rank_zero_one_two_strata_are_exact(self):
        rows = enumerate_graphic_flats(max_rank=2, max_flats_per_rank=20_000)
        self.assertEqual(
            [(r["rank"], r["count"], r["exact"]) for r in rows],
            [(0, 1, True), (1, 192, True), (2, 18_336, True)],
        )

    def test_cutoff_is_reported_as_strict_lower_bound(self):
        rows = enumerate_graphic_flats(max_rank=3, max_flats_per_rank=100)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0], {"rank": 0, "count": 1, "exact": True})
        self.assertEqual(rows[1]["rank"], 1)
        self.assertEqual(rows[1]["count"], 101)
        self.assertFalse(rows[1]["exact"])
        self.assertTrue(rows[1]["lower_bound"])

    def test_rank_three_exact_block_classification(self):
        result = count_rank3_graphic_flats()
        self.assertEqual(
            result["by_block_type"],
            {"4": 5_360, "3+2": 168_960, "2+2+2": 986_240},
        )
        self.assertEqual(result["count"], 1_160_560)
        self.assertTrue(result["exact"])

    def test_rank_four_exact_block_classification(self):
        result = count_rank4_graphic_flats()
        self.assertEqual(
            result["by_block_type"],
            {
                "5": 31_680,
                "4+2": 916_800,
                "3+3": 406_080,
                "3+2+2": 13_971_840,
                "2+2+2+2": 39_408_480,
            },
        )
        self.assertEqual(result["count"], 54_734_880)
        self.assertTrue(result["exact"])

    def test_rank_five_exact_block_classification(self):
        result = count_rank5_graphic_flats()
        self.assertEqual(
            result["by_block_type"],
            {
                "6": 191_104,
                "5+2": 5_262_720,
                "4+3": 4_355_520,
                "4+2+2": 73_593_120,
                "3+3+2": 65_191_680,
                "3+2+2+2": 722_142_720,
                "2+2+2+2+2": 1_179_696_384,
            },
        )
        self.assertEqual(result["count"], 2_050_433_248)
        self.assertTrue(result["exact"])

    def test_three_matching_formula_against_direct_recursion(self):
        adjacency = _cube_adjacency_masks()

        def direct(mask, k):
            if k == 0:
                return 1
            if mask.bit_count() < 2 * k:
                return 0
            bit = mask & -mask
            vertex = bit.bit_length() - 1
            rest = mask ^ bit
            total = direct(rest, k)
            neighbors = adjacency[vertex] & rest
            while neighbors:
                other = neighbors & -neighbors
                neighbors -= other
                total += direct(rest ^ other, k - 1)
            return total

        for vertices in (
            tuple(range(8)),
            tuple(range(2, 12)),
            (0, 1, 2, 3, 8, 9, 10, 11, 16, 17, 24, 25),
        ):
            mask = sum(1 << vertex for vertex in vertices)
            self.assertEqual(_count_three_matchings(mask, adjacency), direct(mask, 3))

    def test_graphic_chow_degree_one_lower_bound_uses_exact_rank_five_strata(self):
        result = graphic_degree_one_dimension_lower_bound()
        self.assertEqual(result["known_nonempty_proper_flats"], 2_106_347_216)
        self.assertEqual(result["linear_relation_rank"], 191)
        self.assertEqual(result["dimension_lower_bound"], 2_106_347_025)
        self.assertEqual(result["included_ranks"], [1, 2, 3, 4, 5])
        self.assertFalse(result["exact"])

    def test_square_boundary_matroid_is_cographic_by_exact_rowspace(self):
        data = build_incidence_data()
        self.assertTrue(multiply_is_zero(data["D1"], data["D0"]))
        self.assertEqual(rank_over_q(data["D0"]), 63)
        self.assertEqual(rank_over_q(data["D1"]), 129)
        self.assertEqual(len(data["D1"]), 240)
        self.assertEqual(len(data["D1"][0]), 192)

    def test_invalid_cutoff_rejected(self):
        with self.assertRaises(ValueError):
            enumerate_graphic_flats(max_rank=2, max_flats_per_rank=0)


if __name__ == "__main__":
    unittest.main()
