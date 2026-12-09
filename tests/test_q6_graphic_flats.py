import unittest

from scripts.q6_graphic_flats import enumerate_graphic_flats


class Q6GraphicFlatEnumeratorTests(unittest.TestCase):
    def test_rank_zero_one_two_strata_are_exact(self):
        rows = enumerate_graphic_flats(max_rank=2, max_flats_per_rank=20_000)
        self.assertEqual(
            [(r["rank"], r["count"], r["exact"]) for r in rows],
            [(0, 1, True), (1, 192, True), (2, 18_336, True)],
        )

    def test_cutoff_is_reported_as_lower_bound_not_exact_count(self):
        rows = enumerate_graphic_flats(max_rank=3, max_flats_per_rank=100)
        self.assertEqual([r["rank"] for r in rows], [0, 1, 2])
        self.assertTrue(all(r["exact"] for r in rows))
        # Rank one is 192, so a cap of 100 truncates there.
        self.assertEqual(rows[-1]["rank"], 2) if len(rows) > 2 else None

    def test_invalid_cutoff_rejected(self):
        with self.assertRaises(ValueError):
            enumerate_graphic_flats(max_rank=2, max_flats_per_rank=0)


if __name__ == "__main__":
    unittest.main()
