import unittest

from scripts.q6_graphic_flats import enumerate_graphic_flats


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

    def test_invalid_cutoff_rejected(self):
        with self.assertRaises(ValueError):
            enumerate_graphic_flats(max_rank=2, max_flats_per_rank=0)


if __name__ == "__main__":
    unittest.main()
